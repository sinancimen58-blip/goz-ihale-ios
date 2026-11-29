from app.collector.normalize import fingerprint_notice, material_change, canonicalize_institution, notice_match_keys
from app.collector.pipeline import NoticeStore

def test_notice_id_fingerprint_stable():
    assert fingerprint_notice("x", "h", notice_id="ABC-1") == fingerprint_notice("y", "z", notice_id="abc-1")

def test_fallback_fingerprint():
    assert fingerprint_notice(" OCT Alımı ", "Hastane", "2026-01-01") == fingerprint_notice("oct alımı", "hastane", "2026-01-01")

def test_material_changes_only_tracked_fields():
    assert material_change({"deadline":"1","notes":"a"}, {"deadline":"2","notes":"b"}) == ["deadline"]

def test_ingest_new_then_unchanged_then_update():
    store=NoticeStore()
    item={"title":"OCT alımı", "institution":"Hastane", "notice_id":"123", "deadline":"2026-12-01"}
    assert store.ingest(item).action == "new"
    assert store.ingest(item).action == "unchanged"
    changed=dict(item, deadline="2026-12-05")
    result=store.ingest(changed)
    assert result.action == "updated" and result.changed_fields == ["deadline"]

def test_curated_institution_aliases_share_fallback_identity():
    canonical = "Bezmialem Vakıf Üniversitesi Hastaneleri"
    assert canonicalize_institution("Vakıf Gureba") == canonical
    assert canonicalize_institution("Bezmiâlem Vakıf Üniversitesi") == canonical
    left = fingerprint_notice("OCT alımı", "Vakıf Gureba", "2026-11-29")
    right = fingerprint_notice("OCT alımı", canonical, "2026-11-29")
    assert left == right
    assert notice_match_keys({"title":"OCT alımı", "institution":"Vakıf Gureba", "publication_date":"2026-11-29"}) == notice_match_keys({"title":"OCT alımı", "institution":canonical, "publication_date":"2026-11-29"})


def test_new_foundation_aliases_canonicalize_and_dedupe():
    cases=[
        ("Yeni Yüzyıl Üniversitesi","İstanbul Yeni Yüzyıl Üniversitesi Gaziosmanpaşa Hastanesi"),
        ("Tınaztepe Sağlık Grubu","İzmir Tınaztepe Üniversitesi Hastaneleri"),
        ("Atlas Üniversitesi","İstanbul Atlas Üniversitesi Hastaneleri"),
    ]
    for alias,canonical in cases:
        assert canonicalize_institution(alias) == canonical
        assert fingerprint_notice("OCT alımı",alias,"2026-11-29") == fingerprint_notice("OCT alımı",canonical,"2026-11-29")


def test_private_hospital_group_and_foundation_aliases_dedupe():
    cases = [
        ("Başkent Üniversitesi Hastanesi", "Başkent Üniversitesi Hastaneleri"),
        ("Yeditepe Üniversitesi Hastanesi", "Yeditepe Üniversitesi Hastaneleri"),
        ("Koç Üniversitesi Hastaneleri", "Koç Üniversitesi Hastanesi"),
        ("Biruni Üniversitesi sağlık kuruluşları", "Biruni Üniversitesi Hastanesi"),
        ("İstinye Üniversitesi Hastanesi", "İstinye Üniversitesi Hastaneleri"),
        ("Lokman Hekim Üniversitesi Hastanesi", "Lokman Hekim Üniversitesi Hastaneleri"),
        ("Okan Üniversitesi Hastanesi", "İstanbul Okan Üniversitesi Hastanesi"),
        ("Maltepe Üniversitesi Tıp Fakültesi Hastanesi", "Maltepe Üniversitesi Hastanesi"),
        ("TOBB Ekonomi ve Teknoloji Üniversitesi", "TOBB ETÜ sağlık birimleri"),
        ("Medical Park", "Medical Park Hastaneler Grubu"),
        ("MLP Care", "Medical Park Hastaneler Grubu"),
        ("Florence Nightingale", "Grup Florence Nightingale"),
        ("Hisar Hospital", "Hisar Hospital Intercontinental"),
        ("Veni Vidi Göz Hastaneleri", "Veni Vidi Göz"),
        ("Maya Göz Hastanesi", "Maya Göz"),
        ("Kudret Göz Hastanesi", "Kudret Göz"),
        ("Troya Göz Hastanesi", "Troya Göz"),
        ("Çukurova Göz", "Çukurova Göz Hastanesi"),
    ]
    for alias, canonical in cases:
        assert canonicalize_institution(alias) == canonical
        assert fingerprint_notice("OCT alımı", alias, "2026-11-29") == fingerprint_notice("OCT alımı", canonical, "2026-11-29")
