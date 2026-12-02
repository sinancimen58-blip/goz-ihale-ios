#!/usr/bin/env python3
"""Run configured source scans against the local, loopback-only API."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import fcntl, json, os, sys, time

BACKEND_DIR=Path(__file__).resolve().parents[1]
DEFAULT_SOURCE_KEYS=(
    "khgm_central_notices",
    "dmo",
    "pau_hospital_purchase",
    "kizilay",
    "bezmialem_ihale",
    "yeniyuzyil_eihale",
)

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
def _run_collection():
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
    outcomes=[]
    failed_sources=[]
    for key in source_keys:
        try:
            result=request_json(base+"/api/run-source/"+key,token=token,method="POST",timeout=120,retries=0)
            outcomes.append(result)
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
    if failed_sources:
        print("Failed sources: "+", ".join(failed_sources),file=sys.stderr)
        return 1
    return 0


def acquire_scan_lock(lock_path=None):
    """Acquire a non-blocking host-wide lock shared by deploy, cron and Actions."""
    path=Path(lock_path or os.environ.get(
        "GOZ_IHALE_SCAN_LOCK_PATH",
        "/tmp/gozihale-live-scan.lock",
    ))
    path.parent.mkdir(parents=True,exist_ok=True)
    handle=path.open("a+")
    try:
        fcntl.flock(handle.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:
        handle.close()
        return None
    handle.seek(0)
    handle.truncate()
    handle.write(f"pid={os.getpid()}\\n")
    handle.flush()
    return handle


def release_scan_lock(handle):
    try:
        fcntl.flock(handle.fileno(),fcntl.LOCK_UN)
    finally:
        handle.close()


def main():
    lock=acquire_scan_lock()
    if lock is None:
        print(json.dumps({"status":"skipped","reason":"another_live_scan_is_running"}))
        return 0
    try:
        return _run_collection()
    finally:
        release_scan_lock(lock)


if __name__=="__main__":
    try:
        raise SystemExit(main())
    except (HTTPError,URLError,TimeoutError,OSError,ValueError) as exc:
        print(f"API request failed: {type(exc).__name__}",file=sys.stderr)
        raise SystemExit(2)
