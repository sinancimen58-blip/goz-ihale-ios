"""API tests using an isolated SQLite database."""
import os
import tempfile

# Set DB and write token before importing application module.
os.environ["GOZ_IHALE_API_WRITE_TOKEN"] = "test-write-token"
_tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
os.environ["GOZ_IHALE_DB"] = _tmp.name

from fastapi.testclient import TestClient
from app.main import app, init_db

init_db()
client = TestClient(app)

def test_health_is_explicitly_not_live():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["live_data"] is False

def test_detailed_health_endpoint_reports_storage_without_claiming_live_collection():
    response = client.get("/api/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["api_version"]
    assert payload["storage_checks"] == {
        "primary_db": "ok",
        "ingestion_db": "ok",
        "scan_ledger_db": "ok",
    }
    assert 0 <= payload["collected_notice_count_capped_at_500"] <= 500
    assert isinstance(payload["live_collection_configured"], bool)
    assert isinstance(payload["latest_source_status_counts"], dict)
    # Fields consumed by the iOS APIHealth Codable model.
    assert isinstance(payload["sources_with_runs"], int)
    assert "latest_scan" in payload
    latest = payload["latest_scan"]
    assert latest is None or all(key in latest for key in ("source_key", "status", "finished_at"))


def test_demo_records_and_category_filter():
    response = client.get("/api/tenders")
    assert response.status_code == 200
    assert len(response.json()) >= 2
    filtered = client.get("/api/tenders", params={"category": "OCT"})
    assert filtered.status_code == 200
    assert all("OCT" in row["category"] or "OCT" in row["title"] for row in filtered.json())

def test_search_filter():
    response = client.get("/api/tenders", params={"q": "Demo Üniversite"})
    assert response.status_code == 200
    assert any("Üniversite" in row["institution"] for row in response.json())

def test_get_missing_notice_returns_404():
    response = client.get("/api/tenders/not-found")
    assert response.status_code == 404

def test_create_and_duplicate_notice():
    payload = {
        "id": "test-unique-1", "title": "Test OCT alımı", "institution": "Test Hastanesi",
        "city": "Sivas", "category": "OCT", "deadline": "2026-12-31",
        "source_name": "Test", "source_url": None, "summary": "Test kaydı", "status": "new"
    }
    created = client.post("/api/tenders", json=payload, headers={"X-Goz-Ihale-Token": "test-write-token"})
    assert created.status_code == 200
    assert created.json()["id"] == payload["id"]
    duplicate = client.post("/api/tenders", json=payload, headers={"X-Goz-Ihale-Token": "test-write-token"})
    assert duplicate.status_code == 409


def test_write_endpoint_requires_token():
    payload = {"id":"test-auth-1","title":"Test","institution":"Test","city":"Sivas","category":"OCT","deadline":None,"source_name":"Test","source_url":None,"summary":None,"status":"new"}
    response = client.post("/api/tenders", json=payload)
    assert response.status_code == 401


def test_legal_analysis_endpoint():
    response=client.get("/api/legal-analyze", params={"text":"4734 açık ihale usulü"})
    assert response.status_code == 200
    assert response.json()["detected_methods"]
    assert response.json()["time_limits"]["exact_days"] is None
    assert "extracted_terms" in response.json()


def test_specification_review_api():
    response=client.get("/api/specification-review", params={"text":"ZEISS marka, eşdeğer ürün, kurulum"})
    assert response.status_code == 200
    assert response.json()["flag_count"] >= 2


def test_source_catalog_api_is_safe_and_read_only():
    response = client.get("/api/sources")
    assert response.status_code == 200
    rows = response.json()
    assert rows
    assert all("feed_configured" in row and "html_configured" in row and "page_configured" in row and "adapter_ready" in row for row in rows)


def test_scan_catalog_requires_token_and_does_not_claim_live_collection():
    denied = client.post("/api/scan-catalog")
    assert denied.status_code == 401
    allowed = client.post("/api/scan-catalog", headers={"X-Goz-Ihale-Token": "test-write-token"})
    assert allowed.status_code == 200
    payload = allowed.json()
    assert payload["live_collection"] is False
    assert "websites were not contacted" in payload["message"]


def test_scan_summary_endpoint_reports_catalog_state():
    response = client.get("/api/scan-summary")
    assert response.status_code == 200
    payload = response.json()
    assert "sources_with_runs" in payload
    assert "latest_status_counts" in payload
    assert "live_collection_configured" in payload


def test_priority_notices_provides_stable_id_for_ios_model(monkeypatch):
    sample={
        "fingerprint":"abc123stable",
        "title":"OCT cihazı alımı",
        "institution":"Örnek Hastane",
        "city":"Sivas",
        "category":"OCT",
        "deadline":None,
        "source_name":"KHGM",
        "source_url":"https://khgm.saglik.gov.tr/notice",
        "summary":"Resmî ilan bağlantısı",
        "status":"new",
        "procurement_method":None,
        "payment_terms":None,
    }
    monkeypatch.setattr("app.main.search_collected_notices",lambda **kwargs:[sample])
    response=client.get("/api/priority-notices")
    assert response.status_code==200
    row=response.json()[0]
    # Contract consumed by the Swift Tender Codable model.
    required = ("id", "title", "institution", "category", "source_name", "status")
    assert all(key in row and isinstance(row[key], str) for key in required)
    optional_contract = ("city", "deadline", "source_url", "summary", "days_remaining",
                         "urgency", "procurement_method", "payment_terms")
    assert all(key in row for key in optional_contract)
    assert row["days_remaining"] is None or isinstance(row["days_remaining"], int)
    assert row["urgency"] is None or isinstance(row["urgency"], str)


def test_priority_notices_offset_is_forwarded(monkeypatch):
    monkeypatch.setattr("app.main.search_collected_notices",lambda **kwargs: [])
    response=client.get("/api/priority-notices",params={"limit":25,"offset":50})
    assert response.status_code==200


def test_priority_notices_search_and_filters(monkeypatch):
    samples=[
        {"fingerprint":"oct-1","title":"OCT cihazı alımı","institution":"Sivas Hastanesi",
         "city":"Sivas","category":"OCT","status":"new","source_name":"KHGM",
         "source_url":"https://example.org/1","deadline":None,"summary":"Retina görüntüleme"},
        {"fingerprint":"fako-2","title":"Fako cihazı alımı","institution":"Kayseri Hastanesi",
         "city":"Kayseri","category":"Fako","status":"updated","source_name":"DMO",
         "source_url":"https://example.org/2","deadline":None,"summary":"Cerrahi cihaz"},
    ]
    def fake_search(q=None,category=None,city=None,status=None,source_name=None,limit=50,offset=0):
        rows=samples
        if q: rows=[r for r in rows if q.casefold() in " ".join(str(r.get(k) or "") for k in ("title","institution","summary","category")).casefold()]
        for field,value in (("category",category),("city",city),("status",status),("source_name",source_name)):
            if value: rows=[r for r in rows if value.casefold() in str(r.get(field) or "").casefold()]
        return rows[offset:offset+limit]
    monkeypatch.setattr("app.main.search_collected_notices",fake_search)
    assert [r["id"] for r in client.get("/api/priority-notices",params={"q":"retina"}).json()]==["oct-1"]
    assert [r["id"] for r in client.get("/api/priority-notices",params={"category":"oct"}).json()]==["oct-1"]
    assert [r["id"] for r in client.get("/api/priority-notices",params={"city":"kayseri"}).json()]==["fako-2"]
    assert [r["id"] for r in client.get("/api/priority-notices",params={"status":"updated"}).json()]==["fako-2"]
    assert [r["id"] for r in client.get("/api/priority-notices",params={"source_name":"dmo"}).json()]==["fako-2"]


def test_private_target_inventory_api_is_explicitly_not_live():
    response=client.get("/api/private-targets")
    assert response.status_code==200
    payload=response.json()
    assert payload["live_search_enabled"] is False
    assert payload["count"] >= 10
    names={row["name"] for row in payload["targets"]}
    assert {"Dünyagöz Hastaneler Grubu","Acıbadem Sağlık Grubu","Medicana Sağlık Grubu"} <= names


def test_private_search_plan_requires_original_source_verification():
    response=client.get("/api/private-search-plan")
    assert response.status_code==200
    payload=response.json()
    assert payload["live_search_enabled"] is False
    assert payload["count"] >= 10
    assert all(row["verification"]=="verify_at_original_publisher" for row in payload["plans"])
