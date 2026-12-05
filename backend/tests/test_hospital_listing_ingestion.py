from app.collector import notifications, official_html_adapter, scan_ledger, sqlite_repository
from app.collector.hospital_listing_adapter import HospitalListingAdapter
from app.collector.runner import run_source

GAZI_HTML = """
<section>
  <button>İlan Dosyası</button><button>Şartname Dosyası</button>
  <h4>OTOREFRAKTOMETRE CİHAZI TAMİRİ - 3316 (ÇAYYOLU POLK.)</h4>
  <span>Doğrudan Temin</span><span>İlana Çıkıldı</span>
  <p>İhale/İlan No: 2026/16563</p><p>Yayınlanma Tarihi: 02.12.2026</p>
  <p>Son Teklif Tarihi: 04.12.2026</p>
</section>
"""
YUREGIR_PDF = "https://dosyahastane.saglik.gov.tr/Eklenti/511279/0/torik-goz-ici-lensi-alimipdf.pdf"
YUREGIR_HTML = f"""
<a href="/kurumsal.html">Hastanemiz ve Göz Polikliniği</a>
<a href="{YUREGIR_PDF}">TORİK GÖZ İÇİ LENSİ ALIMI.pdf</a>
<a href="{YUREGIR_PDF}">TORİK GÖZ İÇİ LENSİ ALIMI.pdf</a>
"""

ERSIN_PDF = "https://dosyahastane.saglik.gov.tr/Eklenti/630551/0/25319-1-kalem-oftalmik-mvr-bicagipdf.pdf"
ERSIN_HTML = f'<a href="{ERSIN_PDF}">25319-1 KALEM OFTALMİK MVR BIÇAĞI:</a>'


def test_hospital_listings_repeat_without_duplicate_records_or_alerts(monkeypatch, tmp_path):
    monkeypatch.setattr(sqlite_repository, "DB_PATH", str(tmp_path / "ingest.db"))
    monkeypatch.setattr(scan_ledger, "DB_PATH", str(tmp_path / "scan.db"))
    monkeypatch.delenv("GOZ_IHALE_TELEGRAM_BOT_TOKEN", raising=False)
    monkeypatch.setattr(official_html_adapter, "_resolve", lambda host, port: [
        (None, None, None, None, ("93.184.216.34", port))
    ])
    pages = {
        "gazi_ihsis_procurement": GAZI_HTML,
        "yuregir_hospital_purchase": YUREGIR_HTML,
        "dr_ersin_arslan_eah_purchase": ERSIN_HTML,
    }
    for name in ("GOZ_IHALE_ENABLED_SOURCE_KEYS", "GOZ_IHALE_HTML_SOURCE_KEYS"):
        monkeypatch.setenv(name, ",".join(pages))
    monkeypatch.setattr(HospitalListingAdapter, "collect", lambda self: self.parse(pages[self.source_key], {}))

    for key in pages:
        first = run_source(key)
        assert first["new_count"] == first["relevant_count"] == 1, first
        second = run_source(key)
        assert second["new_count"] == second["updated_count"] == 0, second
        assert second["unchanged_count"] == 1, second

    records = {record["city"]: record for record in sqlite_repository.list_notices(10)}
    assert records["Ankara"]["notice_id"] == "GAZI-IHSIS:2026/16563"
    assert records["Ankara"]["deadline"] == "2026-12-04"
    assert records["Adana"]["document_url"] == YUREGIR_PDF
    assert records["Gaziantep"]["document_url"] == ERSIN_PDF
    assert sqlite_repository.notification_counts()["pending"] == 3

    deliveries = []
    monkeypatch.setenv("GOZ_IHALE_TELEGRAM_BOT_TOKEN", "test-token")
    monkeypatch.setenv("GOZ_IHALE_TELEGRAM_CHAT_ID", "test-chat")

    def deliver(message):
        deliveries.append(message)
        return {"success": True}

    monkeypatch.setattr(notifications, "send_telegram", deliver)
    assert notifications.dispatch_pending_telegram()["sent"] == 3
    assert notifications.dispatch_pending_telegram()["sent"] == 0
    assert any(YUREGIR_PDF in message for message in deliveries)
    assert sqlite_repository.notification_counts()["sent"] == 3
