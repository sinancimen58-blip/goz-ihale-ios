"""Idempotent server .env setup for seven reviewed official HTML sources."""
from pathlib import Path
import secrets
import subprocess

VALUES = {
    "GOZ_IHALE_PORT": "8000",
    "GOZ_IHALE_DEPLOYED_SHA": "unknown",
    "GOZ_IHALE_ENABLED_SOURCE_KEYS": "khgm_central_notices,dmo,pau_hospital_purchase,kizilay,bezmialem_ihale,yeniyuzyil_eihale,sivas_cumhuriyet_bap_purchase",
    "GOZ_IHALE_HTML_SOURCE_KEYS": "khgm_central_notices,dmo,pau_hospital_purchase,kizilay,bezmialem_ihale,yeniyuzyil_eihale,sivas_cumhuriyet_bap_purchase",
    "GOZ_IHALE_HTML_PAGE_KHGM_CENTRAL_NOTICES": "https://khgm.saglik.gov.tr/TR-119527/ihale-duyurulari.html",
    "GOZ_IHALE_HTML_PAGE_DMO": "https://www.dmo.gov.tr/Ihale/Liste?type=1",
    "GOZ_IHALE_HTML_PAGE_PAU_HOSPITAL_PURCHASE": "https://www.pau.edu.tr/ihale/tr",
    "GOZ_IHALE_HTML_PAGE_KIZILAY": "https://www.kizilay.org.tr/IhaleIlanlari",
    "GOZ_IHALE_HTML_PAGE_BEZMIALEM_IHALE": "https://bezmialem.edu.tr/tr/Sayfalar/idari/satinalma-direktorlugu/ihaleler.aspx",
    "GOZ_IHALE_HTML_PAGE_YENIYUZYIL_EIHALE": "https://ihale.yeniyuzyil.edu.tr/",
    "GOZ_IHALE_HTML_PAGE_SIVAS_CUMHURIYET_BAP_PURCHASE": "https://cubap.cumhuriyet.edu.tr/satinalma",
}

PHASE1_OPT_IN_KEYS = (
    "gazi_ihsis_procurement",
    "yuregir_hospital_purchase",
    "dr_ersin_arslan_eah_purchase",
)
SOURCE_LIST_KEYS = ("GOZ_IHALE_ENABLED_SOURCE_KEYS", "GOZ_IHALE_HTML_SOURCE_KEYS")

TOKEN_KEY = "GOZ_IHALE_API_WRITE_TOKEN"
PLACEHOLDER = "replace-with-a-strong-random-secret"

def configure_env_file(path: str | Path, deployment_sha: str | None = None) -> bool:
    """Write reviewed source settings, preserving other entries and any real token.

    Returns True if a new write token was generated.
    """
    path = Path(path)
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    existing_token = None
    for line in lines:
        if line.startswith(TOKEN_KEY + "="):
            existing_token = line.split("=", 1)[1].strip()
    generated = not existing_token or existing_token == PLACEHOLDER
    token = secrets.token_hex(32) if generated else existing_token

    values = dict(VALUES)
    values["GOZ_IHALE_DEPLOYED_SHA"] = deployment_sha or VALUES["GOZ_IHALE_DEPLOYED_SHA"]
    for line in lines:
        if line.startswith("GOZ_IHALE_PORT="):
            values["GOZ_IHALE_PORT"] = line.split("=", 1)[1].strip() or VALUES["GOZ_IHALE_PORT"]
            break
    # Keep the managed baseline and retain explicit Phase 1 opt-ins.
    for setting in SOURCE_LIST_KEYS:
        prefix = setting + "="
        current = next((line[len(prefix):] for line in lines if line.startswith(prefix)), "")
        opted_in = {key.strip() for key in current.split(",")}
        values[setting] = ",".join([
            values[setting],
            *(key for key in PHASE1_OPT_IN_KEYS if key in opted_in),
        ])
    values[TOKEN_KEY] = token
    output = []
    written = set()
    for line in lines:
        key = line.split("=", 1)[0] if "=" in line and not line.lstrip().startswith("#") else None
        if key in values:
            if key not in written:
                output.append(f"{key}={values[key]}")
                written.add(key)
        else:
            output.append(line)
    for key, value in values.items():
        if key not in written:
            output.append(f"{key}={value}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(output).rstrip() + "\n", encoding="utf-8")
    try:
        path.chmod(0o600)
    except OSError:
        pass
    return generated

def main():
    path = Path(__file__).resolve().parents[2] / ".env"
    try:
        deployment_sha = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=path.parent.parent,
            check=True, capture_output=True, text=True
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        deployment_sha = "unknown"
    generated = configure_env_file(path, deployment_sha=deployment_sha)
    print("Configured seven reviewed official sources, including Sivas Cumhuriyet CÜBAP.")
    print("Write token generated." if generated else "Existing write token preserved.")

if __name__ == "__main__":
    main()
