"""Collectors for Gazi IHSIS and public hospital PDF listings."""
from datetime import date
import hashlib
from html.parser import HTMLParser
import re
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, build_opener

from .models import NoticeCandidate
from .official_html_adapter import OfficialHTMLAdapter, _NoRedirect, _validate

MAX_LISTING_BYTES = 8 * 1024 * 1024
PDF_HOSPITALS = {
    "yuregir_hospital_purchase": ("Yüreğir Devlet Hastanesi", "Adana", "YUREGIR-PDF"),
    "dr_ersin_arslan_eah_purchase": ("Dr. Ersin Arslan Eğitim ve Araştırma Hastanesi", "Gaziantep", "ERSIN-ARSLAN-PDF"),
}
HOSPITAL_LISTING_KEYS = {"gazi_ihsis_procurement", *PDF_HOSPITALS}
DATE_PATTERN = r"\d{2}\.\d{2}\.\d{4}"
GAZI_NOTICE = re.compile(
    r"İlan Dosyası\s+Şartname Dosyası\s+"
    r"(?P<title>.{1,600}?)\s+"
    r"(?P<method>Doğrudan Temin|[^:]{1,60}? İhale Usulü)\s+"
    r"(?P<status>[^:]{1,60}?)\s+"
    r"İhale/İlan No\s*:\s*(?P<number>\d{4}/\d+)\s+"
    rf"Yayınlanma Tarihi\s*:\s*(?P<published>{DATE_PATTERN})\s+"
    rf"Son Teklif Tarihi\s*:\s*(?P<deadline>{DATE_PATTERN})",
    re.IGNORECASE,
)


def parse_date(value):
    day, month, year = map(int, value.split("."))
    try:
        return date(year, month, day)
    except ValueError:
        return None


class ListingHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.anchors = []
        self.href = None
        self.label = []
        self.hidden = None

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.hidden = tag
        if tag == "a":
            self.href = dict(attrs).get("href")
            self.label = []

    def handle_data(self, data):
        if self.hidden:
            return
        self.text.append(data)
        if self.href:
            self.label.append(data)

    def handle_endtag(self, tag):
        if tag == self.hidden:
            self.hidden = None
        if tag == "a" and self.href:
            self.anchors.append((self.href, " ".join(" ".join(self.label).split())))
            self.href = None


class HospitalListingAdapter(OfficialHTMLAdapter):
    def __init__(self, source_name, source_url, source_domain, source_key):
        super().__init__(source_name, source_url, source_domain)
        self.source_key = source_key

    def collect(self):
        dns_cache = {}
        _validate(self.source_url, self.source_domain, dns_cache)
        request = Request(self.source_url, headers={"User-Agent": "GozIhale/0.1 (public notice listing reader)"})
        with build_opener(_NoRedirect()).open(request, timeout=15) as response:
            body = response.read(MAX_LISTING_BYTES + 1)
            charset = response.headers.get_content_charset() or "utf-8"
        if len(body) > MAX_LISTING_BYTES:
            raise ValueError("Hospital listing exceeds size limit.")
        return self.parse(body.decode(charset, "replace"), dns_cache)

    def parse(self, html, dns_cache):
        listing = ListingHTML()
        listing.feed(html)
        listing.close()
        if self.source_key == "gazi_ihsis_procurement":
            candidates = self._gazi(" ".join(" ".join(listing.text).split()))
        else:
            candidates = self._pdf_notices(listing.anchors, dns_cache)
        if not candidates:
            raise ValueError("Expected hospital listing entries were not found.")
        return list(candidates.values())

    def _gazi(self, text):
        candidates = {}
        for match in GAZI_NOTICE.finditer(text):
            row = match.groupdict()
            # The portal's reference is local to Gazi, not an EKAP registration number.
            notice_id = f"GAZI-IHSIS:{row['number']}"
            published = parse_date(row["published"])
            if published is None:
                continue
            candidates[notice_id] = NoticeCandidate(
                title=row["title"], institution="Gazi Üniversitesi Hastanesi",
                source_name=self.source_name, source_url=self.source_url, city="Ankara",
                publication_date=published.isoformat(),
                deadline=parse_date(row["deadline"]), notice_id=notice_id,
                description=f"{row['method']} · {row['status']} · {row['number']}",
            )
        return candidates

    def _pdf_notices(self, anchors, dns_cache):
        institution, city, id_prefix = PDF_HOSPITALS[self.source_key]
        host = "dosyahastane.saglik.gov.tr"
        candidates = {}
        for href, label in anchors:
            url = urljoin(self.source_url, href)
            parsed = urlsplit(url)
            if parsed.hostname != host or not parsed.path.lower().endswith(".pdf") or len(label) < 12:
                continue
            try:
                _validate(url, host, dns_cache)
            except ValueError:
                continue
            published = re.search(rf"\(({DATE_PATTERN})\)", label)
            publication_date = parse_date(published[1]) if published else None
            identity = hashlib.sha256(parsed.path.encode()).hexdigest()
            candidates[identity] = NoticeCandidate(
                title=re.sub(r"\.pdf$", "", label, flags=re.IGNORECASE),
                institution=institution, source_name=self.source_name,
                source_url=url, city=city,
                publication_date=publication_date.isoformat() if publication_date else None,
                notice_id=f"{id_prefix}:{identity}", document_url=url,
            )
        return candidates
