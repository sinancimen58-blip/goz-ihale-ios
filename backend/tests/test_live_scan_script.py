import json
from urllib.error import HTTPError
from scripts import run_live_scan


class _Response:
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def read(self):
        return json.dumps({"status":"ok"}).encode("utf-8")


def test_request_json_retries_connection_reset(monkeypatch):
    calls={"count":0}
    def fake_urlopen(request,timeout):
        calls["count"]+=1
        if calls["count"]==1:
            raise ConnectionResetError("transient reset")
        return _Response()
    monkeypatch.setattr(run_live_scan,"urlopen",fake_urlopen)
    monkeypatch.setattr(run_live_scan.time,"sleep",lambda delay: None)
    assert run_live_scan.request_json("http://127.0.0.1:8000/api/health")=={"status":"ok"}
    assert calls["count"]==2


def test_request_json_retries_transient_http_error(monkeypatch):
    calls={"count":0}
    def fake_urlopen(request,timeout):
        calls["count"]+=1
        if calls["count"]==1:
            raise HTTPError(request.full_url,503,"Unavailable",None,None)
        return _Response()
    monkeypatch.setattr(run_live_scan,"urlopen",fake_urlopen)
    monkeypatch.setattr(run_live_scan.time,"sleep",lambda delay: None)
    assert run_live_scan.request_json("http://127.0.0.1:8000/api/health")=={"status":"ok"}
    assert calls["count"]==2


def test_request_json_does_not_retry_nontransient_http_error(monkeypatch):
    calls={"count":0}
    def fake_urlopen(request,timeout):
        calls["count"]+=1
        raise HTTPError(request.full_url,401,"Unauthorized",None,None)
    monkeypatch.setattr(run_live_scan,"urlopen",fake_urlopen)
    monkeypatch.setattr(run_live_scan.time,"sleep",lambda delay: None)
    try:
        run_live_scan.request_json("http://127.0.0.1:8000/api/health")
    except HTTPError as exc:
        assert exc.code==401
    else:
        raise AssertionError("Expected HTTP 401")
    assert calls["count"]==1


def test_request_json_long_timeout_without_retry(monkeypatch):
    calls={"count":0}
    def fake_urlopen(request,timeout):
        calls["count"]+=1
        assert timeout==120
        raise TimeoutError("scan still running")
    monkeypatch.setattr(run_live_scan,"urlopen",fake_urlopen)
    monkeypatch.setattr(run_live_scan.time,"sleep",lambda delay: None)
    try:
        run_live_scan.request_json("http://127.0.0.1:8000/api/run-source/khgm_central_notices",
                                  method="POST",timeout=120,retries=0)
    except TimeoutError:
        pass
    else:
        raise AssertionError("Expected timeout")
    assert calls["count"]==1


def test_configured_source_keys_reads_allowlist_and_deduplicates():
    configured = "khgm_central_notices,dmo,pau_hospital_purchase,kizilay,bezmialem_ihale,yeniyuzyil_eihale,sivas_cumhuriyet_bap_purchase"
    assert run_live_scan.configured_source_keys({"GOZ_IHALE_ENABLED_SOURCE_KEYS": configured}) == tuple(configured.split(","))
    assert run_live_scan.configured_source_keys({"GOZ_IHALE_ENABLED_SOURCE_KEYS": configured + ",dmo"}) == tuple(configured.split(","))


def test_configured_source_keys_uses_legacy_fallback_when_missing():
    assert run_live_scan.configured_source_keys({}) == run_live_scan.DEFAULT_SOURCE_KEYS


def test_main_continues_after_one_source_failure(monkeypatch, tmp_path):
    calls=[]
    def fake_request_json(url, token=None, method="GET", timeout=30, retries=3):
        if url.endswith("/api/health"):
            return {"status":"ok"}
        if "/api/run-source/" in url:
            key=url.rsplit("/",1)[-1]
            calls.append(key)
            if key=="bezmialem_ihale":
                raise TimeoutError("source timeout")
            return {"source_key":key,"status":"success","fetched_count":1,"relevant_count":0,"new_count":0,"updated_count":0}
        if url.endswith("/api/scan-summary"):
            return {"sources_with_runs":4,"latest_status_counts":{"success":4}}
        if "/api/priority-notices" in url:
            return []
        if url.endswith("/api/notification-status"):
            return {"telegram_configured":False,"outbox":{"pending":0}}
        raise AssertionError(f"Unexpected URL: {url}")
    monkeypatch.setattr(run_live_scan,"request_json",fake_request_json)
    configured = "khgm_central_notices,dmo,pau_hospital_purchase,kizilay,bezmialem_ihale,yeniyuzyil_eihale,sivas_cumhuriyet_bap_purchase"
    monkeypatch.setattr(run_live_scan,"read_env",lambda path:{"GOZ_IHALE_API_WRITE_TOKEN":"test-token","GOZ_IHALE_PORT":"8000","GOZ_IHALE_ENABLED_SOURCE_KEYS":configured})
    monkeypatch.setattr(run_live_scan,"BACKEND_DIR",tmp_path)
    assert run_live_scan.main()==1
    assert calls==list(run_live_scan.configured_source_keys({"GOZ_IHALE_ENABLED_SOURCE_KEYS":configured}))
    assert "sivas_cumhuriyet_bap_purchase" in calls
