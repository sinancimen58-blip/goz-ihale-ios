from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from .schemas import Tender
from .collector.scoring import relevance_score
from .collector.deadlines import days_remaining, urgency_label
from .collector.sqlite_repository import list_notices as list_collected_notices, search_notices as search_collected_notices, list_events as list_ingestion_events, ingest as ingest_collected_notice, list_source_observations as list_observations, source_disagreements as compare_sources, notification_counts
import sqlite3, os
from pathlib import Path

app = FastAPI(title="GozIhale API", version="0.2.0", description="Ophthalmology procurement intelligence API")
CORS_ORIGINS=[origin.strip() for origin in os.getenv("GOZ_IHALE_CORS_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000").split(",") if origin.strip()]
app.add_middleware(CORSMiddleware, allow_origins=CORS_ORIGINS, allow_methods=["GET","POST"], allow_headers=["Content-Type","X-Goz-Ihale-Token"])
DB_PATH=os.getenv("GOZ_IHALE_DB", str(Path(__file__).resolve().parent.parent / "gozihale.db"))

WRITE_TOKEN=os.getenv("GOZ_IHALE_API_WRITE_TOKEN")
def require_write_token(provided: str|None):
    if not WRITE_TOKEN:
        raise HTTPException(503, "Write endpoints disabled: configure GOZ_IHALE_API_WRITE_TOKEN.")
    if not provided or provided != WRITE_TOKEN:
        raise HTTPException(401, "Invalid or missing write token.")

SAMPLE_TENDERS = [
    {"id":"demo-001","title":"OCT cihazı alımı (örnek)","institution":"Demo Üniversite Hastanesi","city":"Ankara","category":"OCT","deadline":None,"source_name":"Demo","source_url":None,"summary":"Demo kayıt; gerçek ilan değildir.","status":"demo"},
    {"id":"demo-002","title":"Fako cihazı ve sarf (örnek)","institution":"Demo Şehir Hastanesi","city":"İstanbul","category":"Fako","deadline":None,"source_name":"Demo","source_url":None,"summary":"Demo kayıt; gerçek ilan değildir.","status":"demo"},
]

def connect():
    conn=sqlite3.connect(DB_PATH); conn.row_factory=sqlite3.Row; return conn

def init_db():
    with connect() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS tenders (
        id TEXT PRIMARY KEY, title TEXT NOT NULL, institution TEXT NOT NULL, city TEXT,
        category TEXT NOT NULL, deadline TEXT, source_name TEXT NOT NULL, source_url TEXT,
        summary TEXT, status TEXT NOT NULL DEFAULT 'new')""")
        for item in SAMPLE_TENDERS:
            c.execute("INSERT OR IGNORE INTO tenders VALUES (?,?,?,?,?,?,?,?,?,?)",tuple(item.values()))

@app.on_event("startup")
def startup(): init_db()

@app.get("/", tags=["health"])
def health(): return {"name":"GozIhale API","status":"development","live_data":False,"storage":"SQLite prototype"}

@app.get("/api/tenders", response_model=list[Tender], tags=["tenders"])
def list_tenders(q: str|None=None, category: str|None=None, city: str|None=None):
    sql="SELECT * FROM tenders WHERE 1=1"; args=[]
    if q: sql += " AND (title LIKE ? OR institution LIKE ? OR category LIKE ? OR summary LIKE ?)"; args += [f"%{q}%"]*4
    if category: sql += " AND category LIKE ?"; args.append(category)
    if city: sql += " AND city LIKE ?"; args.append(city)
    sql += " ORDER BY deadline IS NULL, deadline"
    with connect() as c: rows=c.execute(sql,args).fetchall()
    return [dict(r) for r in rows]

@app.get("/api/tenders/{tender_id}", response_model=Tender, tags=["tenders"])
def get_tender(tender_id: str):
    with connect() as c: row=c.execute("SELECT * FROM tenders WHERE id=?",(tender_id,)).fetchone()
    if not row: raise HTTPException(404,"Tender not found")
    return dict(row)

@app.post("/api/tenders", response_model=Tender, tags=["tenders"])
def add_tender(tender: Tender, x_goz_ihale_token: str|None=Header(default=None)):
    require_write_token(x_goz_ihale_token)
    with connect() as c:
        try: c.execute("INSERT INTO tenders VALUES (?,?,?,?,?,?,?,?,?,?)",tuple(tender.model_dump().values()))
        except sqlite3.IntegrityError: raise HTTPException(409,"Tender ID already exists")
    return tender

@app.get("/api/categories", tags=["tenders"])
def categories(): return ["OCT / OCT-A", "Fako cihazı", "Fako sarf", "Optik biyometri", "Topografi", "YAG / SLT", "Fundus kamera", "Göz mikroskobu", "Tonometre", "Görme alanı", "Refraktometre", "Lensmetre", "Mikroperimetri", "Diğer"]

@app.get("/api/analyze", tags=["intelligence"])
def analyze_notice(text: str): return relevance_score(text)


@app.get("/api/collected-notices", tags=["collection"])
def collected_notices(limit: int = 100):
    """List notices in the separate persistent ingestion prototype."""
    return list_collected_notices(limit)

@app.get("/api/notification-status", tags=["notifications"])
def notification_status():
    """Report Telegram configuration and durable alert-outbox counts without exposing credentials."""
    from .collector.notifications import telegram_configured
    return {"telegram_configured":telegram_configured(),"outbox":notification_counts()}

@app.post("/api/dispatch-alerts", tags=["notifications"])
def dispatch_alerts(x_goz_ihale_token: str|None=Header(default=None)):
    """Retry pending alert-outbox delivery; credentials remain server-side."""
    require_write_token(x_goz_ihale_token)
    from .collector.notifications import dispatch_pending_telegram
    return dispatch_pending_telegram()

@app.get("/api/collection-events", tags=["collection"])
def collection_events(limit: int = 100, fingerprint: str | None = None):
    """List new/updated notice ingestion events."""
    return list_ingestion_events(limit, fingerprint)

@app.get("/api/source-observations", tags=["collection"])
def source_observations(fingerprint: str | None = None, limit: int = 100):
    """List source provenance records, optionally for one consolidated notice."""
    return list_observations(fingerprint, limit)

@app.post("/api/collect/record", tags=["collection"])
def record_collected_notice(payload: dict, x_goz_ihale_token: str|None=Header(default=None)):
    require_write_token(x_goz_ihale_token)
    """Persist an already collected/enriched candidate. This does not fetch websites."""
    if not payload.get("title") or not payload.get("institution") or not payload.get("source_name"):
        raise HTTPException(400, "title, institution and source_name are required")
    return ingest_collected_notice(payload)

from .collector.registry import list_sources
from .collector.scan_ledger import record_run, list_runs as list_scan_runs

@app.get("/api/sources", tags=["collection"])
def sources():
    """Catalog plus safe readiness status; never exposes feed configuration secrets."""
    enabled=enabled_keys()
    configured_keys={s.key for s in list_sources() if os.getenv("GOZ_IHALE_FEED_"+s.key.upper().replace("-","_"))}
    html_keys={key.strip() for key in os.getenv("GOZ_IHALE_HTML_SOURCE_KEYS","").split(",") if key.strip()}
    page_configured={s.key for s in list_sources() if os.getenv("GOZ_IHALE_HTML_PAGE_"+s.key.upper().replace("-","_")) or (s.key in html_keys and s.url)}
    try:
        from .collector.runner import configured_adapters
        ready_keys=set(configured_adapters().keys())
    except Exception:
        ready_keys=set()
    return [{
        "key":s.key,"name":s.name,"group":s.source_group,"url":s.url,
        "official":s.official,"enabled":s.key in enabled,
        "feed_configured":s.key in configured_keys,"html_configured":s.key in html_keys,
        "page_configured":s.key in page_configured,"adapter_ready":s.key in ready_keys,
        "status":("ready" if s.key in ready_keys else "disabled" if s.key not in enabled else "configuration_incomplete"),
        "notes":s.notes
    } for s in list_sources()]

@app.get("/api/scan-runs", tags=["collection"])
def scan_runs(limit: int = 100):
    return list_scan_runs(limit)

@app.get("/api/scan-summary", tags=["collection"])
def scan_summary(limit: int = 500):
    """Summarize the most recent recorded run per source from the scan ledger."""
    runs=list_scan_runs(max(1,min(limit,500)))
    latest={}
    for run in runs:
        key=run.get("source_key")
        if key and key not in latest:
            latest[key]=run
    statuses={}
    for run in latest.values():
        status=run.get("status","unknown")
        statuses[status]=statuses.get(status,0)+1
    return {"sources_with_runs":len(latest),"latest_status_counts":statuses,
            "latest_runs":list(latest.values()),"live_collection_configured":bool(enabled_keys())}

@app.get("/api/health", tags=["health"])
def api_health():
    """Read-only deployment diagnostics; healthy storage does not imply live collection."""
    try:
        with connect() as c:
            c.execute("SELECT 1").fetchone()
        notices = list_collected_notices(500)
        runs = list_scan_runs(500)
    except Exception as exc:
        raise HTTPException(503, "API storage checks failed.") from exc

    latest_by_source = {}
    for run in runs:
        key = run.get("source_key")
        if key and key not in latest_by_source:
            latest_by_source[key] = run

    status_counts = {}
    for run in latest_by_source.values():
        status = run.get("status", "unknown")
        status_counts[status] = status_counts.get(status, 0) + 1

    latest_run = runs[0] if runs else None
    return {
        "status": "ok",
        "api_version": app.version,
        "deployment_sha": os.getenv("GOZ_IHALE_DEPLOYED_SHA", "unknown"),
        "storage_checks": {
            "primary_db": "ok",
            "ingestion_db": "ok",
            "scan_ledger_db": "ok",
        },
        "live_collection_configured": bool(enabled_keys()),
        "collected_notice_count_capped_at_500": len(notices),
        "sources_with_runs": len(latest_by_source),
        "latest_source_status_counts": status_counts,
        "latest_scan": ({
            "source_key": latest_run.get("source_key"),
            "status": latest_run.get("status"),
            "finished_at": latest_run.get("finished_at"),
        } if latest_run else None),
    }


@app.post("/api/scan-catalog", tags=["collection"])
def scan_catalog(x_goz_ihale_token: str|None=Header(default=None)):
    require_write_token(x_goz_ihale_token)
    """Audit catalog entries and record adapter readiness; deliberately does not fetch sites."""
    result=[]
    for source in list_sources():
        status="disabled" if source.key not in enabled_keys() else "configured_check"
        message="Source not enabled; no request made." if source.key not in enabled_keys() else "Enabled source; adapter readiness checked separately."
        result.append(record_run(source,status,message,0))
    return {"live_collection":False,"message":"Catalog audit only; websites were not contacted.","runs":result}

from .collector.runner import run_source, enabled_keys

@app.post("/api/run-source/{source_key}", tags=["collection"])
def run_one_source(source_key: str, x_goz_ihale_token: str|None=Header(default=None)):
    require_write_token(x_goz_ihale_token)
    """Run a registered adapter if enabled and available; otherwise safely log readiness."""
    result=run_source(source_key)
    if result.get("status")=="unknown_source":
        raise HTTPException(404,"Unknown source key")
    return result


from .collector.municipal_targets import TARGETS as MUNICIPAL_TARGETS, MUNICIPAL_HEALTH_SEARCH_TERMS

@app.get("/api/municipal-targets", tags=["collection"])
def municipal_targets():
    """Return all metropolitan municipality targets for health-related procurement discovery."""
    return {"count": len(MUNICIPAL_TARGETS), "search_terms": MUNICIPAL_HEALTH_SEARCH_TERMS, "targets": MUNICIPAL_TARGETS}


from .collector.municipal_search_plan import build_search_plan

@app.get("/api/municipal-search-plan", tags=["collection"])
def municipal_search_plan(municipality: str | None = None):
    """Generate official-source discovery query plans; does not perform live searches."""
    plans = build_search_plan(municipality)
    if municipality and not plans:
        raise HTTPException(404, "Metropolitan municipality not found")
    return {"count": len(plans), "plans": plans}


from .collector.source_search_plan import build_source_query_plan

@app.get('/api/source-search-plan', tags=['collection'])
def source_search_plan():
    """Return source/keyword matrix for manual or future automated searches."""
    plan=build_source_query_plan()
    return {'count':len(plan),'plans':plan,'live_search':False}

@app.get("/api/priority-notices", tags=["collection"])
def priority_notices(limit: int = 50, offset: int = 0, q: str | None = None, category: str | None = None,
                     city: str | None = None, status: str | None = None,
                     source_name: str | None = None):
    """Search persisted notices with bounded page size and offset pagination."""
    rows=search_collected_notices(q=q,category=category,city=city,status=status,
                                  source_name=source_name,limit=limit,offset=offset)
    today_rows=[]
    for row in rows:
        enriched=dict(row)
        # SwiftUI requires a stable string ID; the fingerprint is source-independent.
        enriched["id"]=enriched.get("fingerprint") or enriched.get("notice_id") or enriched.get("title","")
        enriched["days_remaining"]=days_remaining(enriched.get("deadline"))
        enriched["urgency"]=urgency_label(enriched.get("deadline"))
        today_rows.append(enriched)
    return today_rows

from .collector.legal_analysis import analyze_procurement_rules
from .collector.term_extraction import extract_terms

@app.get("/api/legal-analyze", tags=["intelligence"])
def legal_analyze_notice(text: str):
    """Provide a cautious, informational procurement-method and challenge-route analysis."""
    result=analyze_procurement_rules(text)
    result["extracted_terms"]=extract_terms(text)
    return result


from .collector.specification_review import analyze_specification

@app.get("/api/specification-review", tags=["intelligence"])
def specification_review(text: str):
    """Heuristic review flags for human assessment of specification text."""
    return analyze_specification(text)


@app.post("/api/run-enabled-sources", tags=["collection"])
def run_enabled_collection(x_goz_ihale_token: str|None=Header(default=None)):
    """Run all explicitly enabled RSS adapters. Requires server-side feed configuration."""
    require_write_token(x_goz_ihale_token)
    from .collector.runner import run_enabled_sources
    results=run_enabled_sources()
    return {"live_collection":True,"count":len(results),"results":results}


@app.get("/api/source-disagreements/{fingerprint}", tags=["collection"])
def source_disagreements(fingerprint: str):
    """Expose conflicting values observed across sources for a consolidated notice."""
    return compare_sources(fingerprint)

from .collector.institution_targets import build_institution_search_plan, UNIVERSITY_HOSPITAL_TARGETS, CITY_HOSPITAL_TARGETS

@app.get("/api/institution-search-plan", tags=["collection"])
def institution_search_plan(institution: str | None = None):
    """Institution-specific university/city hospital query plan; no live searches are performed."""
    targets=UNIVERSITY_HOSPITAL_TARGETS + CITY_HOSPITAL_TARGETS
    if institution:
        matches=[item for item in targets if institution.casefold() in item.casefold()]
        if not matches:
            raise HTTPException(404, "Institution target not found")
        targets=matches
    plans=build_institution_search_plan(targets)
    return {"count":len(plans),"plans":plans,"live_search":False}


from .collector.private_targets import all_private_targets, build_private_search_plan

@app.get("/api/private-targets", tags=["collection"])
def private_targets():
    """Private eye-center and hospital-group inventory; not proof of live collection."""
    targets=all_private_targets()
    return {"count":len(targets),"targets":targets,"live_search_enabled":False}

@app.get("/api/private-search-plan", tags=["collection"])
def private_search_plan():
    """Metadata-only private-sector discovery queries; original-source verification required."""
    plans=build_private_search_plan()
    return {"count":len(plans),"plans":plans,"live_search_enabled":False}
