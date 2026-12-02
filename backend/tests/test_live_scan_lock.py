from pathlib import Path
from unittest.mock import patch

import scripts.run_live_scan as live_scan


def test_scan_lock_is_exclusive_and_released(tmp_path):
    lock_path = tmp_path / "gozihale-live-scan.lock"
    first = live_scan.acquire_scan_lock(lock_path)
    assert first is not None

    second = live_scan.acquire_scan_lock(lock_path)
    assert second is None

    live_scan.release_scan_lock(first)
    third = live_scan.acquire_scan_lock(lock_path)
    assert third is not None
    live_scan.release_scan_lock(third)


def test_main_skips_without_http_requests_when_another_scan_holds_lock():
    with patch("scripts.run_live_scan.acquire_scan_lock", return_value=None):
        with patch("scripts.run_live_scan._run_collection") as run_collection:
            assert live_scan.main() == 0
            run_collection.assert_not_called()


def test_lock_path_can_be_overridden_by_environment(monkeypatch, tmp_path):
    lock_path = tmp_path / "custom.lock"
    monkeypatch.setenv("GOZ_IHALE_SCAN_LOCK_PATH", str(lock_path))
    handle = live_scan.acquire_scan_lock()
    assert handle is not None
    assert lock_path.exists()
    live_scan.release_scan_lock(handle)
