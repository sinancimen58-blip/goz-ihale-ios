from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = (ROOT / ".github" / "workflows" / "scheduled-collection.yml").read_text()


def test_api_collection_workflow_is_manual_only_to_avoid_vps_cron_overlap():
    assert "workflow_dispatch:" in WORKFLOW
    assert "\n  schedule:" not in WORKFLOW
    assert 'cron: "0 6,14 * * 1-5"' not in WORKFLOW


def test_manual_api_collection_fails_closed_when_secrets_are_missing():
    marker = 'if [ -z "${API_URL}" ] || [ -z "${API_TOKEN}" ]; then'
    assert marker in WORKFLOW
    missing_secrets_block = WORKFLOW.split(marker, 1)[1].split("\n          fi", 1)[0]
    assert "::error::" in missing_secrets_block
    assert "exit 1" in missing_secrets_block
    assert "exit 0" not in missing_secrets_block
