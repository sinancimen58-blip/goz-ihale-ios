from app.collector.private_targets import (
    EYE_SPECIALIST_TARGETS, PRIVATE_HOSPITAL_GROUPS, FOUNDATION_HOSPITAL_TARGETS,
    all_private_targets, build_private_search_plan,
)

def test_private_inventory_includes_specialist_group_and_foundation_targets():
    specialist={target["name"] for target in EYE_SPECIALIST_TARGETS}
    groups={target["name"] for target in PRIVATE_HOSPITAL_GROUPS}
    foundations={target["name"] for target in FOUNDATION_HOSPITAL_TARGETS}
    assert {"Dünyagöz Hastaneler Grubu","Veni Vidi Göz","Maya Göz","Kudret Göz","Troya Göz","Retina Göz Hastanesi (Bursa)","Çukurova Göz Hastanesi"} <= specialist
    assert {"Acıbadem Sağlık Grubu","Memorial Sağlık Grubu","Medicana Sağlık Grubu","Medical Park Hastaneler Grubu","Liv Hospital","Grup Florence Nightingale","Anadolu Sağlık Merkezi","Güven Hastanesi","Hisar Hospital Intercontinental","Bayındır Sağlık Grubu","Koru Sağlık Grubu"} <= groups
    assert {"Başkent Üniversitesi Hastaneleri","Bezmialem Vakıf Üniversitesi Hastaneleri","Yeditepe Üniversitesi Hastaneleri","Koç Üniversitesi Hastanesi","Acıbadem Üniversitesi Hastaneleri","Medipol Üniversitesi Hastaneleri","Biruni Üniversitesi Hastanesi","İstinye Üniversitesi Hastaneleri","Lokman Hekim Üniversitesi Hastaneleri","İstanbul Aydın Üniversitesi sağlık kuruluşları","İstanbul Okan Üniversitesi Hastanesi","Maltepe Üniversitesi Hastanesi","Nuh Naci Yazgan Üniversitesi sağlık birimleri","TOBB ETÜ sağlık birimleri","Ufuk Üniversitesi Dr. Rıdvan Ege Hastanesi","KTO Karatay Üniversitesi sağlık birimleri","Demiroğlu Bilim Üniversitesi sağlık birimleri","İstanbul Yeni Yüzyıl Üniversitesi Gaziosmanpaşa Hastanesi","İzmir Tınaztepe Üniversitesi Hastaneleri","İstanbul Atlas Üniversitesi Hastaneleri"} <= foundations
    assert len(all_private_targets()) == len(specialist) + len(groups) + len(foundations)

def test_private_search_plan_is_metadata_only_and_requires_verification():
    plan=build_private_search_plan()
    assert plan and all(row["live_search_enabled"] is False for row in plan)
    assert all(row["verification"] == "verify_at_original_publisher" for row in plan)
    assert all(row["channel_status"] in {"procurement_channel_unverified", "public_page_verified"} for row in plan)
    assert all(len(row["queries"]) >= 10 for row in plan)
    assert any('"Vakıf Gureba" "satın alma"' in row["queries"] for row in plan)

def test_bezmialem_public_tender_page_is_verified_but_not_live_enabled():
    target = next(row for row in FOUNDATION_HOSPITAL_TARGETS if row["key"] == "bezmialem")
    assert target["channel_status"] == "public_page_verified"
    assert target["procurement_url"].endswith("BVU2026037.aspx")
    plan = next(row for row in build_private_search_plan() if row["target"] == target["name"])
    assert plan["live_search_enabled"] is False
    assert plan["verification"] == "verify_at_original_publisher"


def test_new_foundation_purchase_targets_have_distinct_access_statuses():
    by_key={target["key"]:target for target in FOUNDATION_HOSPITAL_TARGETS}
    assert by_key["yeniyuzyil_university"]["channel_status"] == "public_page_verified"
    assert by_key["tinaztepe_university"]["channel_status"] == "public_page_verified"
    assert by_key["atlas_university"]["channel_status"] == "procurement_channel_unverified"
    plan={row["target"]:row for row in build_private_search_plan()}
    assert all(plan[by_key[key]["name"]]["live_search_enabled"] is False for key in ("yeniyuzyil_university","tinaztepe_university","atlas_university"))
