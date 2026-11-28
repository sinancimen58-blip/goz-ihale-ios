from app.collector.private_targets import (
    EYE_SPECIALIST_TARGETS, PRIVATE_HOSPITAL_GROUPS,
    all_private_targets, build_private_search_plan,
)

def test_private_inventory_includes_specialist_and_group_targets():
    specialist={target["name"] for target in EYE_SPECIALIST_TARGETS}
    groups={target["name"] for target in PRIVATE_HOSPITAL_GROUPS}
    assert {"Dünyagöz Hastaneler Grubu","Veni Vidi Göz","Maya Göz","Kudret Göz","Troya Göz","Retina Göz Hastanesi (Bursa)","Çukurova Göz Hastanesi"} <= specialist
    assert {"Acıbadem Sağlık Grubu","Memorial Sağlık Grubu","Medicana Sağlık Grubu","Medical Park Hastaneler Grubu","Liv Hospital","Grup Florence Nightingale","Anadolu Sağlık Merkezi"} <= groups
    assert len(all_private_targets()) == len(specialist) + len(groups)

def test_private_search_plan_is_metadata_only_and_requires_verification():
    plan=build_private_search_plan()
    assert plan and all(row["live_search_enabled"] is False for row in plan)
    assert all(row["verification"] == "verify_at_original_publisher" for row in plan)
    assert all(row["channel_status"] == "procurement_channel_unverified" for row in plan)
    assert all(len(row["queries"]) >= 10 for row in plan)
