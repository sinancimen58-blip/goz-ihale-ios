#!/usr/bin/env python3
"""Run configured source scans against the local, loopback-only API."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import fcntl
import json, sys, time

BACKEND_DIR=Path(__file__).resolve().parents[1]
DEFAULT_SOURCE_KEYS=(
    "khgm_central_notices",
    "dmo",
    "pau_hospital_purchase",
    "kizilay",
    "bezmialem_ihale",
    "yeniyuzyil_eihale",
)

BACKLOG_SOURCES = {"ekap", "sivas_cumhuriyet_bap_purchase"}


def configured_source_keys(env):
    """Read the server allowlist; preserve order and remove duplicate keys."""
    raw=env.get("GOZ_IHALE_ENABLED_SOURCE_KEYS")
    if raw is None:
        return DEFAULT_SOURCE_KEYS
    keys=[]
    for key in raw.split(","):
        key=key.strip()
        if key and key not in keys:
            keys.append(key)
    return tuple(keys)

def read_env(path):
    values={}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line=line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key,value=line.split("=",1)
        values[key.strip()]=value.strip()
    return values

RETRY_DELAYS_SECONDS=(0.5,1.0,2.0)
RETRYABLE_HTTP_CODES={408,429,500,502,503,504}

def request_json(url,token=None,method="GET",timeout=30,retries=3):
    headers={"Accept":"application/json"}
    if token:
        headers["X-Goz-Ihale-Token"]=token
    request=Request(url,headers=headers,method=method)
    for attempt in range(retries+1):
        try:
            with urlopen(request,timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            if exc.code not in RETRYABLE_HTTP_CODES or attempt>=retries:
                raise
        except (URLError,TimeoutError,OSError):
            if attempt>=retries:
                raise
        time.sleep(RETRY_DELAYS_SECONDS[min(attempt,len(RETRY_DELAYS_SECONDS)-1)])



def dispatch_if_configured(base,token,status):
    """Drain the durable Telegram outbox only when server-side credentials exist."""
    if not status.get("telegram_configured"):
        outbox=status.get("outbox",{})
        return {"configured":False,"sent":0,"failed":0,"pending":outbox.get("pending",0),
                "message":"Telegram credentials are absent; pending alerts are retained."}
    return request_json(base+"/api/dispatch-alerts",token=token,method="POST")
def run_scan():
    env=read_env(BACKEND_DIR/".env")
    token=env.get("GOZ_IHALE_API_WRITE_TOKEN")
    if not token:
        print("Missing GOZ_IHALE_API_WRITE_TOKEN in backend/.env",file=sys.stderr)
        return 2
    port=env.get("GOZ_IHALE_PORT","8000")
    base=f"http://127.0.0.1:{port}"
    health=None
    for attempt in range(30):
        try:
            health=request_json(base+"/api/health")
            if health.get("status")=="ok":
                break
        except (HTTPError,URLError,TimeoutError,OSError,ValueError):
            if attempt==29:
                raise
            time.sleep(2)
    if not health or health.get("status")!="ok":
        print("API health check failed.",file=sys.stderr)
        return 2
    source_keys=configured_source_keys(env)
    if not source_keys:
        print("Missing or empty GOZ_IHALE_ENABLED_SOURCE_KEYS in backend/.env",file=sys.stderr)
        return 2
    failed_sources=[]
    for key in source_keys:
        try:
            result=request_json(base+"/api/run-source/"+key,token=token,method="POST",timeout=120,retries=0)
            status=result.get("status")
            print(f"{key}: {status} | fetched={result.get('fetched_count',0)} | relevant={result.get('relevant_count',0)} | new={result.get('new_count',0)} | updated={result.get('updated_count',0)}")
            if status not in {"success","success_empty"}:
                failed_sources.append(key)
                print(f"Source returned non-success status: {key} ({status})",file=sys.stderr)
        except (HTTPError,URLError,TimeoutError,OSError,ValueError) as exc:
            failed_sources.append(key)
            print(f"{key}: error | {type(exc).__name__}",file=sys.stderr)
            continue
    summary=request_json(base+"/api/scan-summary")
    notices=request_json(base+"/api/priority-notices?limit=200")
    notification_status=request_json(base+"/api/notification-status")
    dispatch_result=dispatch_if_configured(base,token,notification_status)
    if not isinstance(notices,list):
        print("Priority notices endpoint returned an unexpected payload.",file=sys.stderr)
        return 2
    outbox=notification_status.get("outbox",{})
    print(f"Scan ledger: {summary.get('sources_with_runs',0)} sources with runs; {summary.get('latest_status_counts',{})}")
    print(f"Priority notices API: {len(notices)} records returned")
    print(f"Telegram configured: {bool(notification_status.get('telegram_configured'))}; outbox before dispatch: {outbox}")
    print(f"Telegram dispatch: configured={dispatch_result.get('configured')}; sent={dispatch_result.get('sent',0)}; failed={dispatch_result.get('failed',0)}; pending={dispatch_result.get('pending',0)}")
    backlog_failures = [key for key in failed_sources if key in BACKLOG_SOURCES]
    required_failures = [key for key in failed_sources if key not in BACKLOG_SOURCES]
    if backlog_failures:
        print("::warning::Backlog source failures: " + ", ".join(backlog_failures), file=sys.stderr)
    if required_failures:
        print("Failed sources: " + ", ".join(required_failures), file=sys.stderr)
    if dispatch_result.get("failed", 0):
        print("Telegram delivery failed during dispatch.", file=sys.stderr)
    if required_failures or dispatch_result.get("failed", 0):
        return 1
    return 0

def main():
    # Cron and Actions call this same VPS entry point. The OS releases the lock
    # even if a process exits before completing its scan.
    with (BACKEND_DIR / ".live-scan.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("::notice::A live scan is already running on this VPS.")
            return 0
        return run_scan()


if __name__=="__main__":
    try:
        raise SystemExit(main())
    except (HTTPError,URLError,TimeoutError,OSError,ValueError) as exc:
        print(f"API request failed: {type(exc).__name__}",file=sys.stderr)
        raise SystemExit(2)
