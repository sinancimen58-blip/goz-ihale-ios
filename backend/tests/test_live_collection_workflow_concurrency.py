from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
FIVE_MINUTE_WORKFLOW = REPO_ROOT.parent / ".github" / "workflows" / "five-minute-collection.yml"
DEPLOY_WORKFLOW = REPO_ROOT.parent / ".github" / "workflows" / "deploy-vps.yml"


def test_live_scan_workflows_share_one_concurrency_group_and_no_push_duplicate():
    five = FIVE_MINUTE_WORKFLOW.read_text(encoding="utf-8")
    deploy = DEPLOY_WORKFLOW.read_text(encoding="utf-8")

    trigger_section = five.split("concurrency:", 1)[0]
    assert "\n  push:\n" not in trigger_section
    assert 'cron: "*/5 * * * *"' in five
    assert "group: gozihale-live-scan" in five
    assert "group: gozihale-live-scan" in deploy
    assert "cancel-in-progress: false" in five
    assert "cancel-in-progress: false" in deploy
