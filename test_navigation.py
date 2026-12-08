"""
Automated verification tests for the Dental Hospital Smart Indoor Navigation System.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app import app, dijkstra_route, suggest_department, answer_assistant_question
from hospital_data import FLOORS, FLOOR_GRAPHS


def test_graph_integrity():
    for fid, fdata in FLOOR_GRAPHS.items():
        nodes = fdata["nodes"]
        for a, b in fdata["edges"]:
            assert a in nodes, f"Floor {fid} edge node missing: {a}"
            assert b in nodes, f"Floor {fid} edge node missing: {b}"
        for item in fdata["selectable"]:
            assert item["id"] in nodes, f"Floor {fid} selectable node missing: {item['id']}"


def test_all_verified_locations_reachable_from_ground_entrance():
    for fid, fdata in FLOOR_GRAPHS.items():
        unconnected = set(fdata.get("unconnected_nodes", []))
        for item in fdata["selectable"]:
            nid = item["id"]
            if fid == "0" and nid == "entrance":
                continue
            route = dijkstra_route("0", "entrance", fid, nid, mode="any")
            if nid in unconnected:
                assert route is None, f"Expected {fid}:{nid} to have no route"
            else:
                assert route is not None, f"Expected valid route from 0:entrance to {fid}:{nid}"
                assert len(route["legs"]) >= 1


def test_floor4_respects_confirmed_lifts_and_stairs():
    # Lift mode to Floor 4 must use lower_lift (lift2 -> liftInside), never upper_lift
    route_lift = dijkstra_route("0", "entrance", "4", "ugDoor", mode="lift")
    assert route_lift is not None
    transfers = [l for l in route_lift["legs"] if l["type"] == "transfer"]
    assert len(transfers) == 1
    assert transfers[0]["shaft_id"] == "lower_lift"
    assert transfers[0]["to_floor"] == "4"

    # Staircase mode to Floor 4 must use lower_stair (staircase3 -> stairInside)
    route_stair = dijkstra_route("0", "entrance", "4", "pgDoor", mode="staircase")
    assert route_stair is not None
    transfers_s = [l for l in route_stair["legs"] if l["type"] == "transfer"]
    assert len(transfers_s) == 1
    assert transfers_s[0]["shaft_id"] == "lower_stair"


def test_first_floor_board_room_fixed():
    route = dijkstra_route("1", "topLift", "1", "board", mode="any")
    assert route is not None
    last_pts = route["legs"][-1]["points"]
    assert last_pts[-1]["id"] == "board"


def test_symptom_suggestions():
    cases = [
        ("Tooth pain", "2", "conservative"),
        ("Tooth alignment concern", "2", "orthoDept"),
        ("Gum-related concern", "3", "doorPerioUG"),
        ("Oral examination", "0", "oralUG"),
        ("Dental consultation", "0", "oralUG"),
    ]
    for query, exp_floor, exp_node in cases:
        res = suggest_department(query)
        assert res["matched"] is True, f"Failed to match: {query}"
        assert res["floor"] == exp_floor
        assert res["node_id"] == exp_node

    unclear = suggest_department("xyzzy unknown unrelated problem")
    assert unclear["matched"] is False
    assert "hospital staff" in unclear["message_en"].lower()


def test_assistant_responses():
    ans1 = answer_assistant_question("Where is the Orthodontics Department?")
    assert "Second Floor" in ans1["answer_en"]
    ans2 = answer_assistant_question("Which floor has Community Dentistry?")
    assert "Fourth Floor" in ans2["answer_en"]
    ans3 = answer_assistant_question("Where is the lift?")
    assert "Lift 1" in ans3["answer_en"] and "Lift 2" in ans3["answer_en"]


def test_flask_endpoints():
    client = app.test_client()

    r_home = client.get("/")
    assert r_home.status_code == 200
    assert b"Healthy Smiles Start Here" in r_home.data

    r_nav = client.get("/navigate?destFloor=2&dest=orthoDept")
    assert r_nav.status_code == 200
    assert b"svg-floor-0" in r_nav.data
    assert b"svg-floor-4" in r_nav.data

    r_sug = client.post("/api/suggest", json={"query": "Tooth alignment concern"})
    assert r_sug.status_code == 200
    d_sug = r_sug.get_json()
    assert d_sug["matched"] is True and d_sug["floor"] == "2"

    r_route = client.post(
        "/api/route",
        json={
            "startFloor": "0",
            "startNode": "entrance",
            "endFloor": "2",
            "endNode": "orthoDept",
            "mode": "lift",
        },
    )
    assert r_route.status_code == 200
    d_route = r_route.get_json()
    assert d_route["ok"] is True
    assert d_route["is_multifloor"] is True

    # Unconnected Floor 4 Oral Pathology Left returns ok: False with clear message
    r_unconn = client.post(
        "/api/route",
        json={
            "startFloor": "4",
            "startNode": "ugDoor",
            "endFloor": "4",
            "endNode": "oralLeftInside",
            "mode": "any",
        },
    )
    assert r_unconn.status_code == 200
    d_unconn = r_unconn.get_json()
    assert d_unconn["ok"] is False

    # Check static assets
    for static_path in [
        "/static/css/style.css",
        "/static/js/i18n.js",
        "/static/js/assistant.js",
        "/static/js/compass.js",
        "/static/js/navigation.js",
    ]:
        r_st = client.get(static_path)
        assert r_st.status_code == 200, f"Static asset failed: {static_path}"

    # Check no duplicate HTML/SVG id attributes on /navigate
    import re
    html = r_nav.data.decode("utf-8")
    ids = re.findall(r'\bid="([^"]+)"', html)
    duplicates = {i for i in ids if ids.count(i) > 1}
    assert not duplicates, f"Duplicate IDs in /navigate HTML: {duplicates}"


def test_kannada_labels_present():
    for fid, fmeta in FLOORS.items():
        assert fmeta["name_kn"].strip()
        assert fmeta["subtitle_kn"].strip()
    for fid, fdata in FLOOR_GRAPHS.items():
        for nid, ndata in fdata["nodes"].items():
            assert ndata["kn"].strip(), f"Missing Kannada label for {fid}:{nid}"


if __name__ == "__main__":
    test_graph_integrity()
    test_all_verified_locations_reachable_from_ground_entrance()
    test_floor4_respects_confirmed_lifts_and_stairs()
    test_first_floor_board_room_fixed()
    test_symptom_suggestions()
    test_assistant_responses()
    test_flask_endpoints()
    test_kannada_labels_present()
    print("ALL TESTS PASSED SUCCESSFULLY!")
