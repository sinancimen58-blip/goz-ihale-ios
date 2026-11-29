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


def test_live_scan_includes_all_four_reviewed_sources():
    assert run_live_scan.SOURCE_KEYS == (
        "khgm_central_notices", "dmo", "pau_hospital_purchase", "kizilay"
    )
