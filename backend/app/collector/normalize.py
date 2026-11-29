"""Normalize notice records and generate stable deduplication fingerprints."""
from __future__ import annotations
import hashlib
import re
import unicodedata
from dataclasses import asdict
from typing import Any


def normalize_text(value: str | None) -> str:
    value = value or ""
    value = unicodedata.normalize("NFKC", value).replace("I", "ı").replace("İ", "i").casefold()
    value = re.sub(r"\s+", " ", value).strip()
    return value


# Curated, high-confidence institution-name aliases used only for identity matching.
# Display names and source observations remain unchanged.
INSTITUTION_ALIASES = {
    "Vakıf Gureba": "Bezmialem Vakıf Üniversitesi Hastaneleri",
    "Vakıf Gureba Hastanesi": "Bezmialem Vakıf Üniversitesi Hastaneleri",
    "Bezmiâlem": "Bezmialem Vakıf Üniversitesi Hastaneleri",
    "Bezmi Alem": "Bezmialem Vakıf Üniversitesi Hastaneleri",
    "Bezmialem Vakıf Üniversitesi": "Bezmialem Vakıf Üniversitesi Hastaneleri",
    "Bezmiâlem Vakıf Üniversitesi": "Bezmialem Vakıf Üniversitesi Hastaneleri",
    "Bezmiâlem Vakıf Üniversitesi Hastaneleri": "Bezmialem Vakıf Üniversitesi Hastaneleri",
    "Başkent Üniversitesi": "Başkent Üniversitesi Hastaneleri",
    "Acıbadem Üniversitesi": "Acıbadem Üniversitesi Hastaneleri",
    "Acıbadem Mehmet Ali Aydınlar Üniversitesi": "Acıbadem Üniversitesi Hastaneleri",
    "Yeditepe Üniversitesi": "Yeditepe Üniversitesi Hastaneleri",
    "Yeditepe Üniversitesi Hastanesi": "Yeditepe Üniversitesi Hastaneleri",
    "Koç Üniversitesi": "Koç Üniversitesi Hastanesi",
    "Koç University Hospital": "Koç Üniversitesi Hastanesi",
    "İstanbul Medipol": "İstanbul Medipol Üniversitesi Hastaneleri",
    "İstanbul Medipol Üniversitesi": "İstanbul Medipol Üniversitesi Hastaneleri",
    "Medipol Üniversitesi": "İstanbul Medipol Üniversitesi Hastaneleri",
    "Dünya Göz": "Dünyagöz Hastaneler Grubu",
    "Dünyagöz": "Dünyagöz Hastaneler Grubu",
    "Dünyagöz Göz Hastaneleri": "Dünyagöz Hastaneler Grubu",
    "İstanbul Yeni Yüzyıl Üniversitesi": "İstanbul Yeni Yüzyıl Üniversitesi Gaziosmanpaşa Hastanesi",
    "Yeni Yüzyıl Üniversitesi": "İstanbul Yeni Yüzyıl Üniversitesi Gaziosmanpaşa Hastanesi",
    "Gaziosmanpaşa Hastanesi": "İstanbul Yeni Yüzyıl Üniversitesi Gaziosmanpaşa Hastanesi",
    "İzmir Tınaztepe Üniversitesi": "İzmir Tınaztepe Üniversitesi Hastaneleri",
    "Tınaztepe Üniversitesi Hastanesi": "İzmir Tınaztepe Üniversitesi Hastaneleri",
    "Tınaztepe Sağlık Grubu": "İzmir Tınaztepe Üniversitesi Hastaneleri",
    "İstanbul Atlas Üniversitesi": "İstanbul Atlas Üniversitesi Hastaneleri",
    "Atlas Üniversitesi": "İstanbul Atlas Üniversitesi Hastaneleri",
    "Atlas Üniversitesi Hastanesi": "İstanbul Atlas Üniversitesi Hastaneleri",

    # Additional foundation-university and private hospital aliases. Only exact,
    # curated identity strings are mapped; display data is preserved.
    "Başkent Üniversitesi Hastanesi": "Başkent Üniversitesi Hastaneleri",
    "Başkent Üniversitesi sağlık kuruluşları": "Başkent Üniversitesi Hastaneleri",
    "Yeditepe Üniversitesi Hastanesi": "Yeditepe Üniversitesi Hastaneleri",
    "Yeditepe Üniversitesi sağlık kuruluşları": "Yeditepe Üniversitesi Hastaneleri",
    "Koç Üniversitesi Hastaneleri": "Koç Üniversitesi Hastanesi",
    "Koç Üniversitesi sağlık kuruluşları": "Koç Üniversitesi Hastanesi",
    "Acıbadem Üniversitesi Hastaneleri": "Acıbadem Üniversitesi Hastaneleri",
    "Acıbadem Sağlık Grubu": "Acıbadem Sağlık Grubu",
    "Medipol sağlık kuruluşları": "İstanbul Medipol Üniversitesi Hastaneleri",
    "Biruni Üniversitesi sağlık kuruluşları": "Biruni Üniversitesi Hastanesi",
    "Biruni Üniversitesi Hastaneleri": "Biruni Üniversitesi Hastanesi",
    "İstinye Üniversitesi sağlık kuruluşları": "İstinye Üniversitesi Hastaneleri",
    "İstinye Üniversitesi Hastanesi": "İstinye Üniversitesi Hastaneleri",
    "Lokman Hekim Üniversitesi sağlık kuruluşları": "Lokman Hekim Üniversitesi Hastaneleri",
    "Lokman Hekim Üniversitesi Hastanesi": "Lokman Hekim Üniversitesi Hastaneleri",
    "İstanbul Aydın Üniversitesi": "İstanbul Aydın Üniversitesi sağlık kuruluşları",
    "Okan Üniversitesi Hastanesi": "İstanbul Okan Üniversitesi Hastanesi",
    "Okan Üniversitesi sağlık uygulama ve araştırma merkezi": "İstanbul Okan Üniversitesi Hastanesi",
    "Maltepe Üniversitesi Tıp Fakültesi Hastanesi": "Maltepe Üniversitesi Hastanesi",
    "Nuh Naci Yazgan Üniversitesi": "Nuh Naci Yazgan Üniversitesi sağlık birimleri",
    "TOBB Ekonomi ve Teknoloji Üniversitesi": "TOBB ETÜ sağlık birimleri",
    "Ufuk Üniversitesi Hastanesi": "Ufuk Üniversitesi Dr. Rıdvan Ege Hastanesi",
    "KTO Karatay Üniversitesi": "KTO Karatay Üniversitesi sağlık birimleri",
    "Demiroğlu Bilim Üniversitesi": "Demiroğlu Bilim Üniversitesi sağlık birimleri",
    "Memorial Sağlık Grubu": "Memorial Sağlık Grubu",
    "Medicana Sağlık Grubu": "Medicana Sağlık Grubu",
    "Medical Park Hastaneler Grubu": "Medical Park Hastaneler Grubu",
    "Medical Park": "Medical Park Hastaneler Grubu",
    "MLP Care": "Medical Park Hastaneler Grubu",
    "Liv Hospital": "Liv Hospital",
    "Liv Sağlık Grubu": "Liv Hospital",
    "Florence Nightingale": "Grup Florence Nightingale",
    "Grup Florence Nightingale": "Grup Florence Nightingale",
    "Anadolu Sağlık": "Anadolu Sağlık Merkezi",
    "Anadolu Sağlık Merkezi": "Anadolu Sağlık Merkezi",
    "Güven Hastanesi": "Güven Hastanesi",
    "Hisar Hospital": "Hisar Hospital Intercontinental",
    "Hisar Hospital Intercontinental": "Hisar Hospital Intercontinental",
    "Bayındır Sağlık Grubu": "Bayındır Sağlık Grubu",
    "Bayındır Hastaneleri": "Bayındır Sağlık Grubu",
    "Koru Sağlık Grubu": "Koru Sağlık Grubu",
    "Dünyagöz Hastaneler Grubu": "Dünyagöz Hastaneler Grubu",
    "Veni Vidi Göz": "Veni Vidi Göz",
    "Veni Vidi Göz Hastaneleri": "Veni Vidi Göz",
    "Maya Göz": "Maya Göz",
    "Maya Göz Hastanesi": "Maya Göz",
    "Kudret Göz": "Kudret Göz",
    "Kudret Göz Hastanesi": "Kudret Göz",
    "Troya Göz": "Troya Göz",
    "Troya Göz Hastanesi": "Troya Göz",
    "Retina Göz Hastanesi": "Retina Göz Hastanesi (Bursa)",
    "Retina Göz Hastanesi (Bursa)": "Retina Göz Hastanesi (Bursa)",
    "Çukurova Göz": "Çukurova Göz Hastanesi",
    "Çukurova Göz Hastanesi": "Çukurova Göz Hastanesi",
}
_ALIAS_LOOKUP = {normalize_text(alias): canonical for alias, canonical in INSTITUTION_ALIASES.items()}

def canonicalize_institution(value: str | None) -> str:
    """Map a curated alias to a canonical identity name without changing display data."""
    value = value or ""
    return _ALIAS_LOOKUP.get(normalize_text(value), value)


def fingerprint_notice(title: str, institution: str, publication_date: str | None = None, notice_id: str | None = None) -> str:
    """Prefer publisher notice ID; otherwise fingerprint title/canonical institution/date."""
    if notice_id and normalize_text(notice_id):
        seed = "id:" + normalize_text(notice_id)
    else:
        seed = "|".join((normalize_text(title), normalize_text(canonicalize_institution(institution)), normalize_text(publication_date)))
    return hashlib.sha256(seed.encode("utf-8")).hexdigest()


def notice_match_keys(record: dict[str, Any]) -> list[str]:
    """Build conservative fallback identity keys using canonical institution aliases."""
    title = normalize_text(record.get("title"))
    institution = normalize_text(canonicalize_institution(record.get("institution")))
    publication_date = normalize_text(record.get("publication_date"))
    if not title or not institution:
        return []
    base = hashlib.sha256(f"{title}|{institution}".encode("utf-8")).hexdigest()
    dated = hashlib.sha256(f"{title}|{institution}|{publication_date}".encode("utf-8")).hexdigest() if publication_date else None
    return [key for key in (dated, base) if key]


def material_change(old: dict[str, Any], new: dict[str, Any]) -> list[str]:
    """Return fields whose changes should trigger an update alert."""
    tracked = ("title", "deadline", "status", "quantity", "specification", "estimated_price", "document_url", "procurement_method", "payment_terms", "publication_date", "city", "category", "notice_id")
    changed=[]
    for field in tracked:
        a=normalize_text(str(old.get(field) or ""))
        b=normalize_text(str(new.get(field) or ""))
        if a != b:
            changed.append(field)
    return changed
