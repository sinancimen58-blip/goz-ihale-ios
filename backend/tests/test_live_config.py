from pathlib import Path
from app.collector import live_config

def test_configure_env_file_adds_seven_reviewed_sources_and_preserves_token(tmp_path):
    env=tmp_path/".env"
    env.write_text("CUSTOM=value\nGOZ_IHALE_API_WRITE_TOKEN=existing-token\nGOZ_IHALE_PORT=9000\n",encoding="utf-8")
    generated=live_config.configure_env_file(env)
    lines=env.read_text(encoding="utf-8").splitlines()
    values=dict(line.split("=",1) for line in lines if "=" in line and not line.startswith("#"))
    expected="khgm_central_notices,dmo,pau_hospital_purchase,kizilay,bezmialem_ihale,yeniyuzyil_eihale,sivas_cumhuriyet_bap_purchase"
    assert generated is False
    assert values["CUSTOM"]=="value"
    assert values["GOZ_IHALE_API_WRITE_TOKEN"]=="existing-token"
    assert values["GOZ_IHALE_PORT"]=="9000"
    assert values["GOZ_IHALE_ENABLED_SOURCE_KEYS"]==expected
    assert values["GOZ_IHALE_HTML_SOURCE_KEYS"]==expected
    assert values["GOZ_IHALE_HTML_PAGE_PAU_HOSPITAL_PURCHASE"]=="https://www.pau.edu.tr/ihale/tr"
    assert values["GOZ_IHALE_HTML_PAGE_KIZILAY"]=="https://www.kizilay.org.tr/IhaleIlanlari"
    assert values["GOZ_IHALE_HTML_PAGE_BEZMIALEM_IHALE"]=="https://bezmialem.edu.tr/tr/Sayfalar/idari/satinalma-direktorlugu/ihaleler.aspx"
    assert values["GOZ_IHALE_HTML_PAGE_YENIYUZYIL_EIHALE"]=="https://ihale.yeniyuzyil.edu.tr/"
    assert values["GOZ_IHALE_HTML_PAGE_SIVAS_CUMHURIYET_BAP_PURCHASE"]=="https://cubap.cumhuriyet.edu.tr/satinalma"

def test_configure_env_file_generates_token_when_missing(tmp_path):
    env=tmp_path/".env"
    generated=live_config.configure_env_file(env)
    values=dict(line.split("=",1) for line in env.read_text(encoding="utf-8").splitlines() if "=" in line)
    assert generated is True
    assert len(values["GOZ_IHALE_API_WRITE_TOKEN"])==64
