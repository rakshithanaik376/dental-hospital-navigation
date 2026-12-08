"""
Dental Hospital Smart Indoor Navigation System - Flask Backend

Provides:
- Homepage & Navigation page routes
- Predefined non-diagnostic symptom-to-department suggestion API (/api/suggest)
- Multi-floor and single-floor Dijkstra shortest-path routing API (/api/route)
- Hospital data API (/api/hospital-data)
- Smart Hospital Assistant chatbot API (/api/assistant)
"""

import heapq
import math
from flask import Flask, jsonify, render_template, request
from hospital_data import (
    FLOORS,
    FLOOR_GRAPHS,
    SYMPTOM_MAPPINGS,
    VERTICAL_SHAFTS,
)

app = Flask(__name__)


def _node_key(floor_id: str, node_id: str) -> str:
    return f"{floor_id}:{node_id}"


def _split_key(key: str):
    floor_id, node_id = key.split(":", 1)
    return floor_id, node_id


def is_valid_location(floor_id: str, node_id: str) -> bool:
    if floor_id not in FLOOR_GRAPHS:
        return False
    return node_id in FLOOR_GRAPHS[floor_id]["nodes"]


def build_building_graph(mode: str = "any"):
    """
    Build a combined weighted graph across all 5 floors.
    mode: 'any', 'lift', or 'staircase'
    """
    adj = {}

    for floor_id, fdata in FLOOR_GRAPHS.items():
        nodes = fdata["nodes"]
        for nid in nodes:
            adj[_node_key(floor_id, nid)] = []

        for a, b in fdata["edges"]:
            p1 = nodes[a]
            p2 = nodes[b]
            dist = math.hypot(p2["x"] - p1["x"], p2["y"] - p1["y"])
            ka = _node_key(floor_id, a)
            kb = _node_key(floor_id, b)
            adj[ka].append((kb, dist, {"type": "walk", "floor": floor_id}))
            adj[kb].append((ka, dist, {"type": "walk", "floor": floor_id}))

    # Add verified vertical shaft edges between consecutive floors
    for shaft in VERTICAL_SHAFTS:
        if mode == "lift" and shaft["mode"] != "lift":
            continue
        if mode == "staircase" and shaft["mode"] != "staircase":
            continue

        # Prefer lifts slightly over stairs in 'any' mode for elderly/patient comfort
        transfer_cost = 120.0 if shaft["mode"] == "lift" else 180.0
        floor_list = sorted(shaft["floors"].keys(), key=int)

        # Connect all available floors served by this shaft directly (e.g., lift goes 0 -> 2)
        for i in range(len(floor_list)):
            for j in range(i + 1, len(floor_list)):
                f1 = floor_list[i]
                f2 = floor_list[j]
                n1 = shaft["floors"][f1]
                n2 = shaft["floors"][f2]
                k1 = _node_key(f1, n1)
                k2 = _node_key(f2, n2)
                step_cost = transfer_cost + abs(int(f2) - int(f1)) * 40.0
                meta_up = {
                    "type": "transfer",
                    "mode": shaft["mode"],
                    "shaft_id": shaft["id"],
                    "shaft_en": shaft["en"],
                    "shaft_kn": shaft["kn"],
                    "from_floor": f1,
                    "to_floor": f2,
                }
                meta_down = {
                    "type": "transfer",
                    "mode": shaft["mode"],
                    "shaft_id": shaft["id"],
                    "shaft_en": shaft["en"],
                    "shaft_kn": shaft["kn"],
                    "from_floor": f2,
                    "to_floor": f1,
                }
                adj[k1].append((k2, step_cost, meta_up))
                adj[k2].append((k1, step_cost, meta_down))

    return adj


def dijkstra_route(start_floor: str, start_node: str, end_floor: str, end_node: str, mode: str = "any"):
    """Find shortest path using Dijkstra's algorithm across one or multiple floors."""
    if not is_valid_location(start_floor, start_node) or not is_valid_location(end_floor, end_node):
        return None

    adj = build_building_graph(mode=mode)
    start_key = _node_key(start_floor, start_node)
    end_key = _node_key(end_floor, end_node)

    dist = {k: float("inf") for k in adj}
    prev = {}
    prev_meta = {}
    dist[start_key] = 0.0
    pq = [(0.0, start_key)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        if u == end_key:
            break
        for v, weight, meta in adj[u]:
            cand = d + weight
            if cand < dist[v]:
                dist[v] = cand
                prev[v] = u
                prev_meta[v] = meta
                heapq.heappush(pq, (cand, v))

    if dist[end_key] == float("inf"):
        return None

    # Reconstruct node key sequence
    keys = []
    cur = end_key
    while cur is not None:
        keys.append(cur)
        cur = prev.get(cur)
    keys.reverse()

    # Split into per-floor walking legs and vertical transfers
    legs = []
    current_floor, first_node = _split_key(keys[0])
    current_nodes = [first_node]

    for idx in range(1, len(keys)):
        k = keys[idx]
        meta = prev_meta[k]
        f_id, n_id = _split_key(k)
        if meta["type"] == "walk":
            current_nodes.append(n_id)
        else:
            legs.append({
                "type": "walk",
                "floor": current_floor,
                "nodes": current_nodes,
            })
            legs.append({
                "type": "transfer",
                "mode": meta["mode"],
                "shaft_id": meta["shaft_id"],
                "shaft_en": meta["shaft_en"],
                "shaft_kn": meta["shaft_kn"],
                "from_floor": meta["from_floor"],
                "to_floor": meta["to_floor"],
                "from_node": current_nodes[-1],
                "to_node": n_id,
            })
            current_floor = f_id
            current_nodes = [n_id]

    legs.append({
        "type": "walk",
        "floor": current_floor,
        "nodes": current_nodes,
    })

    # Enrich walking legs with coordinates, bearings, and turn-by-turn steps
    enriched_legs = []
    for leg in legs:
        if leg["type"] == "transfer":
            f_from = FLOORS[leg["from_floor"]]
            f_to = FLOORS[leg["to_floor"]]
            action_en = "Select" if leg["mode"] == "lift" else "Take the stairs to"
            action_kn = "ಆಯ್ಕೆಮಾಡಿ" if leg["mode"] == "lift" else "ಮೆಟ್ಟಿಲುಗಳ ಮೂಲಕ ಹೋಗಿ"
            if leg["mode"] == "lift":
                instr_en = f"Go to {leg['shaft_en']} → Select {f_to['name_en']} → Exit the lift → Follow the blue route."
                instr_kn = f"{leg['shaft_kn']} ಬಳಿ ಹೋಗಿ → {f_to['name_kn']} ಆಯ್ಕೆಮಾಡಿ → ಲಿಫ್ಟ್‌ನಿಂದ ಹೊರಬನ್ನಿ → ನೀಲಿ ಮಾರ್ಗವನ್ನು ಅನುಸರಿಸಿ."
            else:
                instr_en = f"Go to {leg['shaft_en']} → Walk to {f_to['name_en']} → Exit onto corridor → Follow the blue route."
                instr_kn = f"{leg['shaft_kn']} ಬಳಿ ಹೋಗಿ → {f_to['name_kn']}ಗೆ ನಡೆಯಿರಿ → ಕಾರಿಡಾರ್‌ಗೆ ಬನ್ನಿ → ನೀಲಿ ಮಾರ್ಗವನ್ನು ಅನುಸರಿಸಿ."

            enriched_legs.append({
                **leg,
                "from_floor_name_en": f_from["name_en"],
                "from_floor_name_kn": f_from["name_kn"],
                "to_floor_name_en": f_to["name_en"],
                "to_floor_name_kn": f_to["name_kn"],
                "instruction_en": instr_en,
                "instruction_kn": instr_kn,
            })
            continue

        floor_id = leg["floor"]
        node_map = FLOOR_GRAPHS[floor_id]["nodes"]
        pts = [
            {
                "id": nid,
                "x": node_map[nid]["x"],
                "y": node_map[nid]["y"],
                "en": node_map[nid]["en"],
                "kn": node_map[nid]["kn"],
            }
            for nid in leg["nodes"]
        ]

        segments = []
        for i in range(len(pts) - 1):
            p1 = pts[i]
            p2 = pts[i + 1]
            dx = p2["x"] - p1["x"]
            dy = p2["y"] - p1["y"]
            length = math.hypot(dx, dy)
            bearing = (math.degrees(math.atan2(dx, -dy)) + 360.0) % 360.0

            turn = "start" if i == 0 else "straight"
            if i > 0:
                prev_p = pts[i - 1]
                pdx = p1["x"] - prev_p["x"]
                pdy = p1["y"] - prev_p["y"]
                cross = pdx * dy - pdy * dx
                dot = pdx * dx + pdy * dy
                turn_angle = math.degrees(math.atan2(cross, dot))
                if turn_angle > 25:
                    turn = "right"
                elif turn_angle < -25:
                    turn = "left"
                else:
                    turn = "straight"

            if turn == "start":
                step_en = f"Start at {p1['en']} and walk towards {p2['en']}."
                step_kn = f"{p1['kn']} ನಿಂದ ಪ್ರಾರಂಭಿಸಿ {p2['kn']} ಕಡೆಗೆ ನಡೆಯಿರಿ."
            elif turn == "right":
                step_en = f"Turn right at {p1['en']} and continue to {p2['en']}."
                step_kn = f"{p1['kn']} ಬಳಿ ಬಲಕ್ಕೆ ತಿರುಗಿ {p2['kn']} ಕಡೆಗೆ ಮುಂದುವರಿಯಿರಿ."
            elif turn == "left":
                step_en = f"Turn left at {p1['en']} and continue to {p2['en']}."
                step_kn = f"{p1['kn']} ಬಳಿ ಎಡಕ್ಕೆ ತಿರುಗಿ {p2['kn']} ಕಡೆಗೆ ಮುಂದುವರಿಯಿರಿ."
            else:
                step_en = f"Continue straight past {p1['en']} to {p2['en']}."
                step_kn = f"{p1['kn']} ದಾಟಿಕೊಂಡು ನೇರವಾಗಿ {p2['kn']} ಕಡೆಗೆ ನಡೆಯಿರಿ."

            segments.append({
                "from": p1,
                "to": p2,
                "bearing": round(bearing, 1),
                "length": round(length, 1),
                "turn": turn,
                "step_en": step_en,
                "step_kn": step_kn,
            })

        enriched_legs.append({
            "type": "walk",
            "floor": floor_id,
            "floor_name_en": FLOORS[floor_id]["name_en"],
            "floor_name_kn": FLOORS[floor_id]["name_kn"],
            "points": pts,
            "segments": segments,
        })

    return {
        "total_cost": round(dist[end_key], 1),
        "is_multifloor": start_floor != end_floor,
        "legs": enriched_legs,
    }


def suggest_department(query_text: str):
    """Match user's concern against reviewed non-diagnostic keyword mappings."""
    cleaned = (query_text or "").strip().lower()
    if not cleaned:
        return {"matched": False, "reason": "empty"}

    best_match = None
    best_score = 0

    for item in SYMPTOM_MAPPINGS:
        score = 0
        for kw in item["keywords"]:
            kw_low = kw.lower()
            if kw_low in cleaned:
                # Longer multi-word matches get higher priority
                score += len(kw_low.split()) * 2 + len(kw_low) * 0.1
        if score > best_score:
            best_score = score
            best_match = item

    if not best_match or best_score <= 0:
        return {
            "matched": False,
            "reason": "unclear",
            "message_en": (
                "Your concern is unclear or not in our predefined department guide. "
                "Please contact hospital staff at New Patient Reception or Old Patient Reception on the Ground Floor for proper guidance."
            ),
            "message_kn": (
                "ನಿಮ್ಮ ಸಮಸ್ಯೆ ಸ್ಪಷ್ಟವಾಗಿಲ್ಲ ಅಥವಾ ನಮ್ಮ ಪೂರ್ವನಿರ್ಧರಿತ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ ಕಂಡುಬಂದಿಲ್ಲ. "
                "ಸರಿಯಾದ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ ದಯವಿಟ್ಟು ನೆಲ ಮಹಡಿಯಲ್ಲಿರುವ ಹೊಸ ಅಥವಾ ಹಳೆಯ ರೋಗಿಗಳ ಸ್ವಾಗತ ಕೇಂದ್ರದ ಸಿಬ್ಬಂದಿಯನ್ನು ಸಂಪರ್ಕಿಸಿ."
            ),
            "fallback_floor": "0",
            "fallback_node": "newReception",
        }

    floor_info = FLOORS[best_match["floor"]]
    return {
        "matched": True,
        "id": best_match["id"],
        "floor": best_match["floor"],
        "floor_name_en": floor_info["name_en"],
        "floor_name_kn": floor_info["name_kn"],
        "node_id": best_match["node_id"],
        "department_en": best_match["department_en"],
        "department_kn": best_match["department_kn"],
        "reason_en": best_match["reason_en"],
        "reason_kn": best_match["reason_kn"],
        "disclaimer_en": "Note: This suggestion only helps you find the right hospital counter/department and is not a medical diagnosis.",
        "disclaimer_kn": "ಗಮನಿಸಿ: ಈ ಸಲಹೆಯು ಆಸ್ಪತ್ರೆಯ ಸರಿಯಾದ ವಿಭಾಗವನ್ನು ಹುಡುಕಲು ಮಾತ್ರ ಸಹಾಯ ಮಾಡುತ್ತದೆ, ಇದು ವೈದ್ಯಕೀಯ ರೋಗನಿರ್ಣಯವಲ್ಲ.",
    }


def answer_assistant_question(question: str):
    """Simple hospital directory & guidance assistant (non-diagnostic)."""
    q = (question or "").strip().lower()
    if not q:
        return {
            "answer_en": "Please ask a question about hospital departments, floors, lifts, or services.",
            "answer_kn": "ದಯವಿಟ್ಟು ಆಸ್ಪತ್ರೆಯ ವಿಭಾಗಗಳು, ಮಹಡಿಗಳು, ಲಿಫ್ಟ್‌ಗಳು ಅಥವಾ ಸೇವೆಗಳ ಬಗ್ಗೆ ಪ್ರಶ್ನೆ ಕೇಳಿ.",
        }

    # Check direct facility/department queries first
    if any(w in q for w in ["lift", "elevator", "ಲಿಫ್ಟ್"]):
        return {
            "answer_en": (
                "There are two lifts in the hospital: "
                "1) Main / Upper Lift (Ground Floor Lift 1 up to Third Floor — does not appear on Fourth Floor). "
                "2) Parking / Lower-Right Lift (Ground Floor Lift 2 up to Fourth Floor)."
            ),
            "answer_kn": (
                "ಆಸ್ಪತ್ರೆಯಲ್ಲಿ ಎರಡು ಲಿಫ್ಟ್‌ಗಳಿವೆ: "
                "1) ಮುಖ್ಯ / ಮೇಲಿನ ಲಿಫ್ಟ್ (ನೆಲ ಮಹಡಿ ಲಿಫ್ಟ್ 1 ರಿಂದ ಮೂರನೇ ಮಹಡಿವರೆಗೆ — ನಾಲ್ಕನೇ ಮಹಡಿಯಲ್ಲಿಲ್ಲ). "
                "2) ಪಾರ್ಕಿಂಗ್ / ಕೆಳ-ಬಲ ಲಿಫ್ಟ್ (ನೆಲ ಮಹಡಿ ಲಿಫ್ಟ್ 2 ರಿಂದ ನಾಲ್ಕನೇ ಮಹಡಿವರೆಗೆ)."
            ),
            "quick_nav": {"floor": "0", "node_id": "lift1", "label_en": "Navigate to Lift 1 (Ground Floor)", "label_kn": "ಲಿಫ್ಟ್ 1 ಗೆ ಮಾರ್ಗ ತೋರಿಸಿ"},
        }

    if any(w in q for w in ["stair", "steps", "ಮೆಟ್ಟಿಲು"]):
        return {
            "answer_en": (
                "Staircases 1 & 2 connect Ground Floor through Third Floor. "
                "The Parking / Lower-Right Staircase (Staircase 3) connects Ground Floor all the way to Fourth Floor."
            ),
            "answer_kn": (
                "ಮೆಟ್ಟಿಲು 1 ಮತ್ತು 2 ನೆಲ ಮಹಡಿಯಿಂದ ಮೂರನೇ ಮಹಡಿಯವರೆಗೆ ಸಂಪರ್ಕಿಸುತ್ತವೆ. "
                "ಪಾರ್ಕಿಂಗ್ / ಕೆಳ-ಬಲ ಮೆಟ್ಟಿಲು (ಮೆಟ್ಟಿಲು 3) ನೆಲ ಮಹಡಿಯಿಂದ ನಾಲ್ಕನೇ ಮಹಡಿಯವರೆಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ."
            ),
            "quick_nav": {"floor": "0", "node_id": "staircase1", "label_en": "Navigate to Staircase 1", "label_kn": "ಮೆಟ್ಟಿಲು 1 ಗೆ ಮಾರ್ಗ ತೋರಿಸಿ"},
        }

    if any(w in q for w in ["orthodontics", "ortho", "braces", "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್"]):
        return {
            "answer_en": "The Department of Orthodontics is on the Second Floor (Lower Section & Upper Section, plus PG Ortho Clinic 2).",
            "answer_kn": "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್ ವಿಭಾಗವು ಎರಡನೇ ಮಹಡಿಯಲ್ಲಿದೆ (ಕೆಳ ಮತ್ತು ಮೇಲ್ಭಾಗದ ವಿಭಾಗಗಳು ಹಾಗೂ ಪಿಜಿ ಆರ್ಥೋ ಕ್ಲಿನಿಕ್ 2).",
            "quick_nav": {"floor": "2", "node_id": "orthoDept", "label_en": "Navigate to Orthodontics (2nd Floor)", "label_kn": "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್‌ಗೆ ಮಾರ್ಗ ತೋರಿಸಿ (2ನೇ ಮಹಡಿ)"},
        }

    if any(w in q for w in ["community", "ಸಮುದಾಯ"]):
        return {
            "answer_en": "Community Dentistry (UG Section and PG Section) is located on the Fourth Floor. You can reach the Fourth Floor using the Lower-Right Lift or Lower-Right Staircase.",
            "answer_kn": "ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ (ಯುಜಿ ಮತ್ತು ಪಿಜಿ ವಿಭಾಗಗಳು) ನಾಲ್ಕನೇ ಮಹಡಿಯಲ್ಲಿದೆ. ಕೆಳ-ಬಲ ಲಿಫ್ಟ್ ಅಥವಾ ಕೆಳ-ಬಲ ಮೆಟ್ಟಿಲಿನ ಮೂಲಕ ನಾಲ್ಕನೇ ಮಹಡಿಗೆ ಹೋಗಬಹುದು.",
            "quick_nav": {"floor": "4", "node_id": "ugDoor", "label_en": "Navigate to Community Dentistry (4th Floor)", "label_kn": "ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆಗೆ ಮಾರ್ಗ ತೋರಿಸಿ (4ನೇ ಮಹಡಿ)"},
        }

    if any(w in q for w in ["oral pathology", "pathology", "ರೋಗಶಾಸ್ತ್ರ"]):
        return {
            "answer_en": (
                "Oral Pathology is on the Fourth Floor. Use the Right Section entrance from the lower/right corridor. "
                "Note: Oral Pathology Left Section has no confirmed doorway in the original drawing."
            ),
            "answer_kn": (
                "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರವು ನಾಲ್ಕನೇ ಮಹಡಿಯಲ್ಲಿದೆ. ಕೆಳ/ಬಲ ಕಾರಿಡಾರ್‌ನಿಂದ ಬಲ ವಿಭಾಗದ ಪ್ರವೇಶವನ್ನು ಬಳಸಿ. "
                "ಗಮನಿಸಿ: ಎಡ ವಿಭಾಗಕ್ಕೆ ಮೂಲ ನಕ್ಷೆಯಲ್ಲಿ ದೃಢೀಕೃತ ಬಾಗಿಲು ಇಲ್ಲ."
            ),
            "quick_nav": {"floor": "4", "node_id": "oralRightInside", "label_en": "Navigate to Oral Pathology (4th Floor)", "label_kn": "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರಕ್ಕೆ ಮಾರ್ಗ ತೋರಿಸಿ (4ನೇ ಮಹಡಿ)"},
        }

    if any(w in q for w in ["conservative", "root canal", "filling", "ಕನ್ಸರ್ವೇಟಿವ್"]):
        return {
            "answer_en": "Department of Conservative Dentistry (UG Section) and PG Clinic are on the Second Floor.",
            "answer_kn": "ಕನ್ಸರ್ವೇಟಿವ್ ದಂತಚಿಕಿತ್ಸೆ ವಿಭಾಗ (ಯುಜಿ) ಮತ್ತು ಪಿಜಿ ಕ್ಲಿನಿಕ್ ಎರಡನೇ ಮಹಡಿಯಲ್ಲಿವೆ.",
            "quick_nav": {"floor": "2", "node_id": "conservative", "label_en": "Navigate to Conservative Dentistry (2nd Floor)", "label_kn": "ಕನ್ಸರ್ವೇಟಿವ್ ದಂತಚಿಕಿತ್ಸೆಗೆ ಮಾರ್ಗ ತೋರಿಸಿ"},
        }

    if any(w in q for w in ["pedodontics", "pedo", "child", "ಪೀಡೋಡಾಂಟಿಕ್ಸ್"]):
        return {
            "answer_en": "Pedodontics (UG Clinic, PG Clinic, and PG Clinic 2) is on the Third Floor.",
            "answer_kn": "ಪೀಡೋಡಾಂಟಿಕ್ಸ್ (ಯುಜಿ, ಪಿಜಿ ಮತ್ತು ಪಿಜಿ ಕ್ಲಿನಿಕ್ 2) ಮೂರನೇ ಮಹಡಿಯಲ್ಲಿದೆ.",
            "quick_nav": {"floor": "3", "node_id": "doorPedUG", "label_en": "Navigate to Pedodontics (3rd Floor)", "label_kn": "ಪೀಡೋಡಾಂಟಿಕ್ಸ್‌ಗೆ ಮಾರ್ಗ ತೋರಿಸಿ (3ನೇ ಮಹಡಿ)"},
        }

    if any(w in q for w in ["periodontics", "perio", "gum", "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್"]):
        return {
            "answer_en": "Periodontics (UG Clinic and PG Clinic) is on the Third Floor.",
            "answer_kn": "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ (ಯುಜಿ ಮತ್ತು ಪಿಜಿ ಚಿಕಿತ್ಸಾಲಯಗಳು) ಮೂರನೇ ಮಹಡಿಯಲ್ಲಿದೆ.",
            "quick_nav": {"floor": "3", "node_id": "doorPerioUG", "label_en": "Navigate to Periodontics (3rd Floor)", "label_kn": "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್‌ಗೆ ಮಾರ್ಗ ತೋರಿಸಿ (3ನೇ ಮಹಡಿ)"},
        }

    if any(w in q for w in ["prosthodontics", "prostho", "denture", "crown", "ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್"]):
        return {
            "answer_en": "Prosthodontics (Pre-Clinical Lab, UG Prosthodontics, PG Prosthodontics) is on the First Floor.",
            "answer_kn": "ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ (ಪ್ರಿ-ಕ್ಲಿನಿಕಲ್ ಲ್ಯಾಬ್, ಯುಜಿ ಮತ್ತು ಪಿಜಿ) ಮೊದಲ ಮಹಡಿಯಲ್ಲಿದೆ.",
            "quick_nav": {"floor": "1", "node_id": "ugRight", "label_en": "Navigate to Prosthodontics (1st Floor)", "label_kn": "ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್‌ಗೆ ಮಾರ್ಗ ತೋರಿಸಿ (1ನೇ ಮಹಡಿ)"},
        }

    if any(w in q for w in ["oral surgery", "surgery", "extraction", "ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ"]):
        return {
            "answer_en": "Oral Surgery (UG and PG) is on the Ground Floor on the right side of the Central Corridor.",
            "answer_kn": "ಬಾಯಿ ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ (ಯುಜಿ ಮತ್ತು ಪಿಜಿ) ನೆಲ ಮಹಡಿಯಲ್ಲಿ ಕೇಂದ್ರ ಕಾರಿಡಾರ್‌ನ ಬಲಭಾಗದಲ್ಲಿದೆ.",
            "quick_nav": {"floor": "0", "node_id": "ugSurgery", "label_en": "Navigate to UG Oral Surgery (Ground Floor)", "label_kn": "ಯುಜಿ ಬಾಯಿ ಶಸ್ತ್ರಚಿಕಿತ್ಸೆಗೆ ಮಾರ್ಗ ತೋರಿಸಿ"},
        }

    if any(w in q for w in ["oral medicine", "ಬಾಯಿ ವೈದ್ಯಕೀಯ"]):
        return {
            "answer_en": "Oral Medicine (UG and PG) is on the Ground Floor on the left side of the Central Corridor.",
            "answer_kn": "ಬಾಯಿ ವೈದ್ಯಕೀಯ (ಯುಜಿ ಮತ್ತು ಪಿಜಿ) ನೆಲ ಮಹಡಿಯಲ್ಲಿ ಕೇಂದ್ರ ಕಾರಿಡಾರ್‌ನ ಎಡಭಾಗದಲ್ಲಿದೆ.",
            "quick_nav": {"floor": "0", "node_id": "oralUG", "label_en": "Navigate to Oral Medicine UG (Ground Floor)", "label_kn": "ಬಾಯಿ ವೈದ್ಯಕೀಯ ಯುಜಿಗೆ ಮಾರ್ಗ ತೋರಿಸಿ"},
        }

    if any(w in q for w in ["principal", "board room", "accounts", "office", "ಪ್ರಾಂಶುಪಾಲ", "ಲೆಕ್ಕಪತ್ರ", "ಕಚೇರಿ"]):
        return {
            "answer_en": "Principal's Chamber, Office, Accounts, and Board Room are all on the First Floor.",
            "answer_kn": "ಪ್ರಾಂಶುಪಾಲರ ಕೊಠಡಿ, ಕಚೇರಿ, ಲೆಕ್ಕಪತ್ರ ವಿಭಾಗ ಮತ್ತು ಬೋರ್ಡ್ ರೂಮ್ ಎಲ್ಲವೂ ಮೊದಲ ಮಹಡಿಯಲ್ಲಿವೆ.",
            "quick_nav": {"floor": "1", "node_id": "office", "label_en": "Navigate to Office (1st Floor)", "label_kn": "ಕಚೇರಿಗೆ ಮಾರ್ಗ ತೋರಿಸಿ (1ನೇ ಮಹಡಿ)"},
        }

    if any(w in q for w in ["toilet", "washroom", "restroom", "ಶೌಚಾಲಯ"]):
        return {
            "answer_en": "A Toilet is confirmed on the Ground Floor at the top of the Central Corridor next to Lift 1 (Second Floor also shows a provisional toilet link).",
            "answer_kn": "ನೆಲ ಮಹಡಿಯಲ್ಲಿ ಲಿಫ್ಟ್ 1 ಪಕ್ಕದಲ್ಲಿ ಕೇಂದ್ರ ಕಾರಿಡಾರ್‌ನ ಮೇಲ್ಭಾಗದಲ್ಲಿ ಶೌಚಾಲಯವಿದೆ.",
            "quick_nav": {"floor": "0", "node_id": "toilet", "label_en": "Navigate to Toilet (Ground Floor)", "label_kn": "ಶೌಚಾಲಯಕ್ಕೆ ಮಾರ್ಗ ತೋರಿಸಿ"},
        }

    if any(w in q for w in ["seminar", "record", "nac", "ಸೆಮಿನಾರ್", "ದಾಖಲೆ"]):
        return {
            "answer_en": "Seminar Hall and Record Room are on the Second Floor. NAC is present on the Second Floor and Fourth Floor.",
            "answer_kn": "ಸೆಮಿನಾರ್ ಹಾಲ್ ಮತ್ತು ದಾಖಲೆ ಕೊಠಡಿ ಎರಡನೇ ಮಹಡಿಯಲ್ಲಿವೆ. ಎನ್‌ಎಸಿ ಎರಡನೇ ಮತ್ತು ನಾಲ್ಕನೇ ಮಹಡಿಗಳಲ್ಲಿದೆ.",
            "quick_nav": {"floor": "2", "node_id": "seminar", "label_en": "Navigate to Seminar Hall (2nd Floor)", "label_kn": "ಸೆಮಿನಾರ್ ಹಾಲ್‌ಗೆ ಮಾರ್ಗ ತೋರಿಸಿ"},
        }

    # Try symptom/service mapping fallback
    suggestion = suggest_department(q)
    if suggestion.get("matched"):
        return {
            "answer_en": f"For that concern/service, you can visit {suggestion['department_en']} on the {suggestion['floor_name_en']}. {suggestion['reason_en']} ({suggestion['disclaimer_en']})",
            "answer_kn": f"ಈ ಸೇವೆಗಾಗಿ ನೀವು {suggestion['floor_name_kn']}ನಲ್ಲಿರುವ {suggestion['department_kn']} ವಿಭಾಗಕ್ಕೆ ಭೇಟಿ ನೀಡಬಹುದು. {suggestion['reason_kn']} ({suggestion['disclaimer_kn']})",
            "quick_nav": {
                "floor": suggestion["floor"],
                "node_id": suggestion["node_id"],
                "label_en": f"Navigate to {suggestion['department_en']}",
                "label_kn": f"{suggestion['department_kn']}ಗೆ ಮಾರ್ಗ ತೋರಿಸಿ",
            },
        }

    return {
        "answer_en": (
            "I could not find an exact match for that question. I do not diagnose medical conditions. "
            "Please ask about a department name, floor, lift, or contact Reception on the Ground Floor."
        ),
        "answer_kn": (
            "ನಿಮ್ಮ ಪ್ರಶ್ನೆಗೆ ನಿಖರ ಉತ್ತರ ಸಿಗಲಿಲ್ಲ. ನಾನು ವೈದ್ಯಕೀಯ ರೋಗನಿರ್ಣಯ ಮಾಡುವುದಿಲ್ಲ. "
            "ದಯವಿಟ್ಟು ವಿಭಾಗದ ಹೆಸರು, ಮಹಡಿ, ಲಿಫ್ಟ್ ಬಗ್ಗೆ ಕೇಳಿ ಅಥವಾ ನೆಲ ಮಹಡಿಯ ಸ್ವಾಗತ ಕೇಂದ್ರವನ್ನು ಸಂಪರ್ಕಿಸಿ."
        ),
        "quick_nav": {"floor": "0", "node_id": "newReception", "label_en": "Navigate to Reception (Ground Floor)", "label_kn": "ಸ್ವಾಗತ ಕೇಂದ್ರಕ್ಕೆ ಮಾರ್ಗ ತೋರಿಸಿ"},
    }


@app.route("/")
def index():
    return render_template("index.html", floors=FLOORS, floor_graphs=FLOOR_GRAPHS)


@app.route("/navigate")
def navigate():
    dest_floor = request.args.get("destFloor", request.args.get("floor", "0"))
    dest_node = request.args.get("dest", "")
    start_floor = request.args.get("startFloor", "0")
    start_node = request.args.get("start", "entrance")
    active_floor = request.args.get("viewFloor", dest_floor if dest_floor in FLOORS else "0")

    if dest_floor not in FLOORS:
        dest_floor = "0"
    if start_floor not in FLOORS:
        start_floor = "0"
    if active_floor not in FLOORS:
        active_floor = "0"

    # Validate destination node against actual navigation graph
    dest_valid = bool(dest_node and is_valid_location(dest_floor, dest_node))
    if not dest_valid:
        dest_node = ""

    if not is_valid_location(start_floor, start_node):
        start_floor = "0"
        start_node = "entrance"

    return render_template(
        "navigate.html",
        floors=FLOORS,
        floor_graphs=FLOOR_GRAPHS,
        initial_state={
            "startFloor": start_floor,
            "startNode": start_node,
            "destFloor": dest_floor,
            "destNode": dest_node,
            "destValid": dest_valid,
            "viewFloor": active_floor,
        },
    )


@app.route("/api/hospital-data")
def api_hospital_data():
    return jsonify({
        "floors": FLOORS,
        "floor_graphs": FLOOR_GRAPHS,
        "vertical_shafts": VERTICAL_SHAFTS,
    })


@app.route("/api/suggest", methods=["POST"])
def api_suggest():
    data = request.get_json(silent=True) or {}
    query = data.get("query", "")
    return jsonify(suggest_department(query))


@app.route("/api/route", methods=["POST"])
def api_route():
    data = request.get_json(silent=True) or {}
    start_floor = str(data.get("startFloor", "0"))
    start_node = str(data.get("startNode", ""))
    end_floor = str(data.get("endFloor", "0"))
    end_node = str(data.get("endNode", ""))
    mode = str(data.get("mode", "any"))

    if mode not in ("any", "lift", "staircase"):
        mode = "any"

    if not is_valid_location(start_floor, start_node):
        return jsonify({
            "ok": False,
            "error_en": "Invalid starting location selected.",
            "error_kn": "ಆಯ್ಕೆ ಮಾಡಿದ ಪ್ರಾರಂಭಿಕ ಸ್ಥಳ ಮಾನ್ಯವಾಗಿಲ್ಲ.",
        }), 400

    if not is_valid_location(end_floor, end_node):
        return jsonify({
            "ok": False,
            "error_en": "Invalid destination location selected.",
            "error_kn": "ಆಯ್ಕೆ ಮಾಡಿದ ಗಮ್ಯಸ್ಥಾನ ಮಾನ್ಯವಾಗಿಲ್ಲ.",
        }), 400

    if start_floor == end_floor and start_node == end_node:
        return jsonify({
            "ok": False,
            "error_en": "Starting point and destination cannot be the same. Please select two different locations.",
            "error_kn": "ಪ್ರಾರಂಭಿಕ ಸ್ಥಳ ಮತ್ತು ಗಮ್ಯಸ್ಥಾನ ಒಂದೇ ಆಗಿರಬಾರದು. ದಯವಿಟ್ಟು ಎರಡು ವಿಭಿನ್ನ ಸ್ಥಳಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        }), 400

    result = dijkstra_route(start_floor, start_node, end_floor, end_node, mode=mode)
    if not result:
        return jsonify({
            "ok": False,
            "error_en": (
                "No connected route exists between these locations with the selected option. "
                "Some areas (such as Oral Pathology Left Section or Left/Middle Staircases on Fourth Floor) "
                "do not have confirmed doorway connections in the floor plan."
            ),
            "error_kn": (
                "ಆಯ್ಕೆ ಮಾಡಿದ ಸ್ಥಳಗಳ ನಡುವೆ ಸಂಪರ್ಕಿತ ಮಾರ್ಗ ಲಭ್ಯವಿಲ್ಲ. "
                "ಕೆಲವು ವಿಭಾಗಗಳಿಗೆ (ಉದಾಹರಣೆಗೆ ನಾಲ್ಕನೇ ಮಹಡಿಯ ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ ಎಡ ವಿಭಾಗ ಅಥವಾ ಎಡ/ಮಧ್ಯ ಮೆಟ್ಟಿಲುಗಳು) "
                "ಮೂಲ ನಕ್ಷೆಯಲ್ಲಿ ದೃಢೀಕೃತ ಬಾಗಿಲು ಸಂಪರ್ಕವಿಲ್ಲ."
            ),
        }), 200

    return jsonify({"ok": True, **result})


@app.route("/api/assistant", methods=["POST"])
def api_assistant():
    data = request.get_json(silent=True) or {}
    question = data.get("question", "")
    return jsonify(answer_assistant_question(question))


if __name__ == "__main__":

  app.run(
    host="127.0.0.1",
    port=5000,
    debug=False
)