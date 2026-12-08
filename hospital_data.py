"""
Hospital floor architecture data, verified navigation graphs, vertical
floor-to-floor connections, symptom-to-department mappings, and
English/Kannada labels for the Dental Hospital Smart Indoor Navigation System.
"""

FLOORS = {
    "0": {
        "id": "0",
        "name_en": "Ground Floor",
        "name_kn": "ನೆಲ ಮಹಡಿ",
        "subtitle_en": "Dental Hospital – Reception, Oral Medicine, Oral Surgery & X-Ray",
        "subtitle_kn": "ದಂತ ಆಸ್ಪತ್ರೆ – ಸ್ವಾಗತ ಕೇಂದ್ರ, ಬಾಯಿ ವೈದ್ಯಕೀಯ, ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ ಮತ್ತು ಎಕ್ಸ್-ರೇ",
        "viewBox": "0 0 1200 850",
        "template": "floors/floor_0.svg.html",
        "north_note_en": "Default map top points to Building North (0°). Adjust calibration if needed.",
        "north_note_kn": "ನಕ್ಷೆಯ ಮೇಲ್ಭಾಗವು ಕಟ್ಟಡದ ಉತ್ತರ (0°) ದಿಕ್ಕನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಅಗತ್ಯವಿದ್ದರೆ ಹೊಂದಿಸಿ.",
        "architecture_notes_en": [
            "All main rooms connect through the Central Corridor and Lounge doorways.",
            "Lift 2 and Staircase 3 are located on the Parking side and connect via the Outside Walking Path."
        ],
        "architecture_notes_kn": [
            "ಎಲ್ಲಾ ಮುಖ್ಯ ಕೊಠಡಿಗಳು ಕೇಂದ್ರ ಕಾರಿಡಾರ್ ಮತ್ತು ಲಾಂಜ್ ಬಾಗಿಲುಗಳ ಮೂಲಕ ಸಂಪರ್ಕ ಹೊಂದಿವೆ.",
            "ಲಿಫ್ಟ್ 2 ಮತ್ತು ಮೆಟ್ಟಿಲು 3 ಪಾರ್ಕಿಂಗ್ ಬದಿಯಲ್ಲಿದ್ದು ಹೊರಗಿನ ನಡಿಗೆ ಮಾರ್ಗದ ಮೂಲಕ ಸಂಪರ್ಕ ಹೊಂದಿವೆ."
        ]
    },
    "1": {
        "id": "1",
        "name_en": "First Floor",
        "name_kn": "ಮೊದಲ ಮಹಡಿ",
        "subtitle_en": "Prosthodontics, Administration, Office, Accounts & Principal's Chamber",
        "subtitle_kn": "ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್, ಆಡಳಿತ ಕಚೇರಿ, ಲೆಕ್ಕಪತ್ರ ವಿಭಾಗ ಮತ್ತು ಪ್ರಾಂಶುಪಾಲರ ಕೊಠಡಿ",
        "viewBox": "0 0 1536 1139",
        "template": "floors/floor_1.svg.html",
        "north_note_en": "Default map top points to Building North (0°). Adjust calibration if needed.",
        "north_note_kn": "ನಕ್ಷೆಯ ಮೇಲ್ಭಾಗವು ಕಟ್ಟಡದ ಉತ್ತರ (0°) ದಿಕ್ಕನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಅಗತ್ಯವಿದ್ದರೆ ಹೊಂದಿಸಿ.",
        "architecture_notes_en": [
            "All Prosthodontics clinics, Board Room, Accounts, Office, and Principal's Chamber follow verified corridor doorways."
        ],
        "architecture_notes_kn": [
            "ಎಲ್ಲಾ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ ಚಿಕಿತ್ಸಾಲಯಗಳು, ಬೋರ್ಡ್ ರೂಮ್, ಲೆಕ್ಕಪತ್ರ, ಕಚೇರಿ ಮತ್ತು ಪ್ರಾಂಶುಪಾಲರ ಕೊಠಡಿಗಳು ದೃಢೀಕೃತ ಕಾರಿಡಾರ್ ಬಾಗಿಲುಗಳನ್ನು ಅನುಸರಿಸುತ್ತವೆ."
        ]
    },
    "2": {
        "id": "2",
        "name_en": "Second Floor",
        "name_kn": "ಎರಡನೇ ಮಹಡಿ",
        "subtitle_en": "Conservative Dentistry, Orthodontics, Seminar Hall, Record Room & NAC",
        "subtitle_kn": "ಕನ್ಸರ್ವೇಟಿವ್ ದಂತಚಿಕಿತ್ಸೆ, ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್, ಸೆಮಿನಾರ್ ಹಾಲ್, ದಾಖಲೆ ಕೊಠಡಿ ಮತ್ತು ಎನ್‌ಎಸಿ",
        "viewBox": "0 0 1344 1124",
        "template": "floors/floor_2.svg.html",
        "north_note_en": "Default map top points to Building North (0°). Adjust calibration if needed.",
        "north_note_kn": "ನಕ್ಷೆಯ ಮೇಲ್ಭಾಗವು ಕಟ್ಟಡದ ಉತ್ತರ (0°) ದಿಕ್ಕನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಅಗತ್ಯವಿದ್ದರೆ ಹೊಂದಿಸಿ.",
        "architecture_notes_en": [
            "Provisional notice (from original plan): A few right-side (PG Ortho Clinic 2, Toilet) and stair access links are provisional because the original drawing does not depict every doorway."
        ],
        "architecture_notes_kn": [
            "ತಾತ್ಕಾಲಿಕ ಸೂಚನೆ (ಮೂಲ ನಕ್ಷೆಯಿಂದ): ಬಲಭಾಗದ (ಪಿಜಿ ಆರ್ಥೋ ಕ್ಲಿನಿಕ್ 2, ಶೌಚಾಲಯ) ಮತ್ತು ಕೆಲವು ಮೆಟ್ಟಿಲು ಸಂಪರ್ಕಗಳು ತಾತ್ಕಾಲಿಕವಾಗಿವೆ ಏಕೆಂದರೆ ಮೂಲ ನಕ್ಷೆಯಲ್ಲಿ ಎಲ್ಲಾ ಬಾಗಿಲುಗಳನ್ನು ತೋರಿಸಲಾಗಿಲ್ಲ."
        ]
    },
    "3": {
        "id": "3",
        "name_en": "Third Floor",
        "name_kn": "ಮೂರನೇ ಮಹಡಿ",
        "subtitle_en": "Pedodontics & Periodontics UG/PG Clinics",
        "subtitle_kn": "ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಮತ್ತು ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ/ಪಿಜಿ ಚಿಕಿತ್ಸಾಲಯಗಳು",
        "viewBox": "0 0 1344 1124",
        "template": "floors/floor_3.svg.html",
        "north_note_en": "Default map top points to Building North (0°). Adjust calibration if needed.",
        "north_note_kn": "ನಕ್ಷೆಯ ಮೇಲ್ಭಾಗವು ಕಟ್ಟಡದ ಉತ್ತರ (0°) ದಿಕ್ಕನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಅಗತ್ಯವಿದ್ದರೆ ಹೊಂದಿಸಿ.",
        "architecture_notes_en": [
            "Pedodontics and Periodontics clinics connect along the Central Corridor through verified doorways.",
            "The open top corridor connects Upper Lift, Back Door, and the Right Corridor."
        ],
        "architecture_notes_kn": [
            "ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಮತ್ತು ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ಚಿಕಿತ್ಸಾಲಯಗಳು ದೃಢೀಕೃತ ಬಾಗಿಲುಗಳ ಮೂಲಕ ಕೇಂದ್ರ ಕಾರಿಡಾರ್‌ಗೆ ಸಂಪರ್ಕ ಹೊಂದಿವೆ.",
            "ಮೇಲ್ಭಾಗದ ತೆರೆದ ಕಾರಿಡಾರ್ ಮೇಲಿನ ಲಿಫ್ಟ್, ಹಿಂಬಾಗಿಲು ಮತ್ತು ಬಲ ಕಾರಿಡಾರ್ ಅನ್ನು ಸಂಪರ್ಕಿಸುತ್ತದೆ."
        ]
    },
    "4": {
        "id": "4",
        "name_en": "Fourth Floor",
        "name_kn": "ನಾಲ್ಕನೇ ಮಹಡಿ",
        "subtitle_en": "Community Dentistry, Oral Pathology & NAC",
        "subtitle_kn": "ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ, ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ ಮತ್ತು ಎನ್‌ಎಸಿ",
        "viewBox": "0 0 1400 1100",
        "template": "floors/floor_4.svg.html",
        "north_note_en": "Default map top points to Building North (0°). Adjust calibration if needed.",
        "north_note_kn": "ನಕ್ಷೆಯ ಮೇಲ್ಭಾಗವು ಕಟ್ಟಡದ ಉತ್ತರ (0°) ದಿಕ್ಕನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಅಗತ್ಯವಿದ್ದರೆ ಹೊಂದಿಸಿ.",
        "architecture_notes_en": [
            "Fourth Floor only has the Lower-Right Lift and Lower-Right Staircase confirmed in the original drawing (no Upper Lift on this floor).",
            "Provisional notice (from original plan): The lower passage, NAC/Lift/Lower Staircase doors, and Right Oral Pathology doorway are provisional demo connections requiring physical confirmation.",
            "Oral Pathology (Left Section), Left Staircase, and Middle Staircase have no confirmed doorway in the original drawing and intentionally report no connected route."
        ],
        "architecture_notes_kn": [
            "ನಾಲ್ಕನೇ ಮಹಡಿಯಲ್ಲಿ ಕೆಳ-ಬಲ ಲಿಫ್ಟ್ ಮತ್ತು ಕೆಳ-ಬಲ ಮೆಟ್ಟಿಲು ಮಾತ್ರ ಮೂಲ ನಕ್ಷೆಯಲ್ಲಿ ದೃಢೀಕರಿಸಲ್ಪಟ್ಟಿವೆ (ಈ ಮಹಡಿಯಲ್ಲಿ ಮೇಲಿನ ಲಿಫ್ಟ್ ಇಲ್ಲ).",
            "ತಾತ್ಕಾಲಿಕ ಸೂಚನೆ (ಮೂಲ ನಕ್ಷೆಯಿಂದ): ಕೆಳಗಿನ ಮಾರ್ಗ, ಎನ್‌ಎಸಿ/ಲಿಫ್ಟ್/ಕೆಳ ಮೆಟ್ಟಿಲು ಬಾಗಿಲುಗಳು ಮತ್ತು ಬಲ ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ ಬಾಗಿಲು ಭೌತಿಕ ದೃಢೀಕರಣದ ಅಗತ್ಯವಿರುವ ತಾತ್ಕಾಲಿಕ ಸಂಪರ್ಕಗಳಾಗಿವೆ.",
            "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ (ಎಡ ವಿಭಾಗ), ಎಡ ಮೆಟ್ಟಿಲು ಮತ್ತು ಮಧ್ಯದ ಮೆಟ್ಟಿಲುಗಳಿಗೆ ಮೂಲ ನಕ್ಷೆಯಲ್ಲಿ ದೃಢೀಕೃತ ಬಾಗಿಲು ಇಲ್ಲದ ಕಾರಣ ಮಾರ್ಗ ಲಭ್ಯವಿಲ್ಲ ಎಂದು ತೋರಿಸಲಾಗುತ್ತದೆ."
        ]
    }
}


# Per-floor verified graph data.
# Coordinates match the original SVG viewBoxes.
FLOOR_GRAPHS = {
    "0": {
        "nodes": {
            "entrance": {"x": 450, "y": 740, "en": "Main Entrance", "kn": "ಮುಖ್ಯ ಪ್ರವೇಶ ದ್ವಾರ"},
            "lounge": {"x": 450, "y": 660, "en": "Lounge", "kn": "ವಿಶ್ರಾಂತಿ ಹಾಲ್ (ಲಾಂಜ್)"},
            "loungeCenter": {"x": 450, "y": 575, "en": "Lounge Corridor Junction", "kn": "ಲಾಂಜ್ ಕಾರಿಡಾರ್ ಜಂಕ್ಷನ್"},
            "corridorTop": {"x": 450, "y": 200, "en": "Top Corridor Junction", "kn": "ಮೇಲ್ಭಾಗದ ಕಾರಿಡಾರ್ ಜಂಕ್ಷನ್"},
            "corridorTopLift": {"x": 397, "y": 170, "en": "Corridor outside Lift 1", "kn": "ಲಿಫ್ಟ್ 1 ಹೊರಗಿನ ಕಾರಿಡಾರ್"},
            "corridorTopToilet": {"x": 462, "y": 170, "en": "Corridor outside Toilet", "kn": "ಶೌಚಾಲಯದ ಹೊರಗಿನ ಕಾರಿಡಾರ್"},
            "corridorXray": {"x": 450, "y": 227, "en": "Central Corridor (near X-Ray)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಎಕ್ಸ್-ರೇ ಹತ್ತಿರ)"},
            "corridorPG": {"x": 450, "y": 310, "en": "Central Corridor (near Oral Medicine PG)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಬಾಯಿ ವೈದ್ಯಕೀಯ ಪಿಜಿ ಹತ್ತಿರ)"},
            "corridorUG": {"x": 450, "y": 420, "en": "Central Corridor (near Oral Medicine UG)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಬಾಯಿ ವೈದ್ಯಕೀಯ ಯುಜಿ ಹತ್ತಿರ)"},
            "corridorSurgeryUG": {"x": 450, "y": 255, "en": "Central Corridor (near UG Oral Surgery)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಯುಜಿ ಬಾಯಿ ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ ಹತ್ತಿರ)"},
            "corridorSurgeryPG": {"x": 450, "y": 392, "en": "Central Corridor (near PG Oral Surgery)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಪಿಜಿ ಬಾಯಿ ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ ಹತ್ತಿರ)"},
            "xray": {"x": 390, "y": 227, "en": "X-Ray Dryer", "kn": "ಎಕ್ಸ್-ರೇ ಡ್ರೈಯರ್"},
            "oralPG": {"x": 390, "y": 310, "en": "Oral Medicine PG", "kn": "ಬಾಯಿ ವೈದ್ಯಕೀಯ ಪಿಜಿ"},
            "oralUG": {"x": 390, "y": 420, "en": "Oral Medicine UG", "kn": "ಬಾಯಿ ವೈದ್ಯಕೀಯ ಯುಜಿ"},
            "ugSurgery": {"x": 510, "y": 255, "en": "UG Oral Surgery", "kn": "ಯುಜಿ ಬಾಯಿ ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ"},
            "pgSurgery": {"x": 510, "y": 392, "en": "PG Oral Surgery", "kn": "ಪಿಜಿ ಬಾಯಿ ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ"},
            "lift1": {"x": 397, "y": 140, "en": "Lift 1", "kn": "ಲಿಫ್ಟ್ 1"},
            "toilet": {"x": 462, "y": 140, "en": "Toilet", "kn": "ಶೌಚಾಲಯ"},
            "oldReception": {"x": 285, "y": 575, "en": "Old Patient Reception", "kn": "ಹಳೆಯ ರೋಗಿಗಳ ಸ್ವಾಗತ ಕೇಂದ್ರ"},
            "newReception": {"x": 615, "y": 575, "en": "New Patient Reception", "kn": "ಹೊಸ ರೋಗಿಗಳ ಸ್ವಾಗತ ಕೇಂದ್ರ"},
            "staircase1": {"x": 130, "y": 575, "en": "Staircase 1", "kn": "ಮೆಟ್ಟಿಲು 1"},
            "staircase2": {"x": 770, "y": 575, "en": "Staircase 2", "kn": "ಮೆಟ್ಟಿಲು 2"},
            "outside1": {"x": 450, "y": 805, "en": "Outside Walkway (Main Entrance)", "kn": "ಹೊರಗಿನ ನಡಿಗೆ ಮಾರ್ಗ (ಮುಖ್ಯ ದ್ವಾರ)"},
            "outside4": {"x": 1020, "y": 805, "en": "Outside Walkway (Parking)", "kn": "ಹೊರಗಿನ ನಡಿಗೆ ಮಾರ್ಗ (ಪಾರ್ಕಿಂಗ್)"},
            "parkingEntrance": {"x": 1020, "y": 740, "en": "Parking Entrance", "kn": "ಪಾರ್ಕಿಂಗ್ ಪ್ರವೇಶ"},
            "parkingLower": {"x": 1020, "y": 700, "en": "Parking Lower Path", "kn": "ಪಾರ್ಕಿಂಗ್ ಕೆಳ ಮಾರ್ಗ"},
            "parkingLiftJunction": {"x": 1020, "y": 677, "en": "Path outside Lift 2", "kn": "ಲಿಫ್ಟ್ 2 ಹೊರಗಿನ ಮಾರ್ಗ"},
            "parking": {"x": 1020, "y": 350, "en": "Parking Area", "kn": "ಪಾರ್ಕಿಂಗ್ ಪ್ರದೇಶ"},
            "lift2": {"x": 1010, "y": 677, "en": "Lift 2", "kn": "ಲಿಫ್ಟ್ 2"},
            "staircase3": {"x": 1112, "y": 715, "en": "Staircase 3", "kn": "ಮೆಟ್ಟಿಲು 3"},
            "stairApproach": {"x": 1112, "y": 740, "en": "Staircase 3 Entrance", "kn": "ಮೆಟ್ಟಿಲು 3 ಪ್ರವೇಶ"}
        },
        "edges": [
            ["entrance", "lounge"],
            ["lounge", "loungeCenter"],
            ["loungeCenter", "oldReception"],
            ["loungeCenter", "newReception"],
            ["oldReception", "staircase1"],
            ["newReception", "staircase2"],
            ["loungeCenter", "corridorUG"],
            ["corridorUG", "corridorSurgeryPG"],
            ["corridorSurgeryPG", "corridorPG"],
            ["corridorPG", "corridorSurgeryUG"],
            ["corridorSurgeryUG", "corridorXray"],
            ["corridorXray", "corridorTop"],
            ["corridorTop", "corridorTopLift"],
            ["corridorTopLift", "lift1"],
            ["corridorTop", "corridorTopToilet"],
            ["corridorTopToilet", "toilet"],
            ["corridorXray", "xray"],
            ["corridorPG", "oralPG"],
            ["corridorUG", "oralUG"],
            ["corridorSurgeryUG", "ugSurgery"],
            ["corridorSurgeryPG", "pgSurgery"],
            ["entrance", "outside1"],
            ["outside1", "outside4"],
            ["outside4", "parkingEntrance"],
            ["parkingEntrance", "parkingLower"],
            ["parkingLower", "parkingLiftJunction"],
            ["parkingLiftJunction", "lift2"],
            ["parkingLiftJunction", "parking"],
            ["parkingEntrance", "stairApproach"],
            ["stairApproach", "staircase3"]
        ],
        "selectable": [
            {"id": "entrance", "category": "entrance"},
            {"id": "lounge", "category": "facility"},
            {"id": "oldReception", "category": "facility"},
            {"id": "newReception", "category": "facility"},
            {"id": "oralUG", "category": "department"},
            {"id": "oralPG", "category": "department"},
            {"id": "ugSurgery", "category": "department"},
            {"id": "pgSurgery", "category": "department"},
            {"id": "xray", "category": "facility"},
            {"id": "toilet", "category": "facility"},
            {"id": "parking", "category": "facility"},
            {"id": "lift1", "category": "lift"},
            {"id": "lift2", "category": "lift"},
            {"id": "staircase1", "category": "staircase"},
            {"id": "staircase2", "category": "staircase"},
            {"id": "staircase3", "category": "staircase"}
        ]
    },
    "1": {
        "nodes": {
            "topLift": {"x": 483, "y": 166, "en": "Top Lift", "kn": "ಮೇಲಿನ ಲಿಫ್ಟ್"},
            "backDoor": {"x": 589, "y": 166, "en": "Back Door", "kn": "ಹಿಂಬಾಗಿಲು"},
            "topJunction": {"x": 545, "y": 166, "en": "Top Corridor Junction", "kn": "ಮೇಲ್ಭಾಗದ ಕಾರಿಡಾರ್ ಜಂಕ್ಷನ್"},
            "topRight": {"x": 1040, "y": 166, "en": "Right Corridor Turn", "kn": "ಬಲ ಕಾರಿಡಾರ್ ತಿರುವು"},
            "centerTop": {"x": 545, "y": 325, "en": "Central Corridor (Upper)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಮೇಲ್ಭಾಗ)"},
            "centerUGRight": {"x": 545, "y": 322, "en": "Central Corridor (near UG Prosthodontics)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಯುಜಿ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ ಹತ್ತಿರ)"},
            "centerMiddle": {"x": 545, "y": 485, "en": "Central Corridor (Middle)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಮಧ್ಯ)"},
            "centerLower": {"x": 545, "y": 646, "en": "Central Corridor (Lower)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಕೆಳಭಾಗ)"},
            "centerStairRow": {"x": 545, "y": 754, "en": "Central Corridor (Staircase Level)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಮೆಟ್ಟಿಲು ಮಟ್ಟ)"},
            "centerBottom": {"x": 545, "y": 860, "en": "Lower Corridor Junction", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ ಜಂಕ್ಷನ್"},
            "preClinical": {"x": 489, "y": 325, "en": "Pre-Clinical Prosthodontics Lab", "kn": "ಪ್ರಿ-ಕ್ಲಿನಿಕಲ್ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ ಲ್ಯಾಬ್"},
            "ugLeft": {"x": 489, "y": 646, "en": "UG Prosthodontics - Left", "kn": "ಯುಜಿ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ - ಎಡ"},
            "ugRight": {"x": 602, "y": 322, "en": "UG Prosthodontics - Central", "kn": "ಯುಜಿ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ - ಕೇಂದ್ರ"},
            "pgRight": {"x": 602, "y": 645, "en": "PG Prosthodontics", "kn": "ಪಿಜಿ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್"},
            "rightLower": {"x": 1040, "y": 718, "en": "Right Corridor (near Board Room)", "kn": "ಬಲ ಕಾರಿಡಾರ್ (ಬೋರ್ಡ್ ರೂಮ್ ಹತ್ತಿರ)"},
            "board": {"x": 1083, "y": 718, "en": "Board Room", "kn": "ಬೋರ್ಡ್ ರೂಮ್"},
            "stairPG": {"x": 385, "y": 754, "en": "Staircase near PG Prosthodontics", "kn": "ಪಿಜಿ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ ಹತ್ತಿರದ ಮೆಟ್ಟಿಲು"},
            "stairAccounts": {"x": 693, "y": 754, "en": "Staircase near Accounts", "kn": "ಲೆಕ್ಕಪತ್ರ ವಿಭಾಗದ ಹತ್ತಿರದ ಮೆಟ್ಟಿಲು"},
            "lowerLeftTurn": {"x": 310, "y": 860, "en": "Lower Corridor (West)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಪಶ್ಚಿಮ)"},
            "lowerLeftDoorApproach": {"x": 310, "y": 837, "en": "Corridor outside PG Prosthodontics 2", "kn": "ಪಿಜಿ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ 2 ಹೊರಗಿನ ಕಾರಿಡಾರ್"},
            "lowerOffice": {"x": 435, "y": 860, "en": "Lower Corridor (near Office)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಕಚೇರಿ ಹತ್ತಿರ)"},
            "lowerAccounts": {"x": 828, "y": 860, "en": "Lower Corridor (near Accounts & Principal)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಲೆಕ್ಕಪತ್ರ ಮತ್ತು ಪ್ರಾಂಶುಪಾಲರ ಹತ್ತಿರ)"},
            "lowerRight": {"x": 1040, "y": 860, "en": "Lower Right Corridor Junction", "kn": "ಕೆಳ ಬಲ ಕಾರಿಡಾರ್ ಜಂಕ್ಷನ್"},
            "lowerFarRight": {"x": 1274, "y": 860, "en": "Lower Corridor (near Bottom Staircase)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಕೆಳ ಮೆಟ್ಟಿಲು ಹತ್ತಿರ)"},
            "pgTwo": {"x": 282, "y": 837, "en": "PG Prosthodontics 2", "kn": "ಪಿಜಿ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ 2"},
            "office": {"x": 435, "y": 910, "en": "Office", "kn": "ಕಚೇರಿ"},
            "accounts": {"x": 828, "y": 812, "en": "Accounts", "kn": "ಲೆಕ್ಕಪತ್ರ ವಿಭಾಗ"},
            "principal": {"x": 828, "y": 910, "en": "Principal's Chamber", "kn": "ಪ್ರಾಂಶುಪಾಲರ ಕೊಠಡಿ"},
            "bottomLiftApproach": {"x": 1155, "y": 860, "en": "Lower Corridor (outside Bottom Lift)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಕೆಳ ಲಿಫ್ಟ್ ಹೊರಗೆ)"},
            "bottomLift": {"x": 1155, "y": 959, "en": "Bottom Lift", "kn": "ಕೆಳಗಿನ ಲಿಫ್ಟ್"},
            "bottomStair": {"x": 1274, "y": 910, "en": "Bottom Staircase", "kn": "ಕೆಳಗಿನ ಮೆಟ್ಟಿಲು"}
        },
        "edges": [
            ["topLift", "topJunction"],
            ["topJunction", "backDoor"],
            ["backDoor", "topRight"],
            ["topJunction", "centerUGRight"],
            ["centerUGRight", "centerTop"],
            ["centerTop", "centerMiddle"],
            ["centerMiddle", "centerLower"],
            ["centerLower", "centerStairRow"],
            ["centerStairRow", "centerBottom"],
            ["centerTop", "preClinical"],
            ["centerUGRight", "ugRight"],
            ["centerLower", "ugLeft"],
            ["centerLower", "pgRight"],
            ["topRight", "rightLower"],
            ["rightLower", "board"],
            ["rightLower", "lowerRight"],
            ["centerStairRow", "stairPG"],
            ["centerStairRow", "stairAccounts"],
            ["centerBottom", "lowerOffice"],
            ["lowerOffice", "lowerLeftTurn"],
            ["lowerLeftTurn", "lowerLeftDoorApproach"],
            ["lowerLeftDoorApproach", "pgTwo"],
            ["lowerOffice", "office"],
            ["centerBottom", "lowerAccounts"],
            ["lowerAccounts", "accounts"],
            ["lowerAccounts", "principal"],
            ["lowerAccounts", "lowerRight"],
            ["lowerRight", "bottomLiftApproach"],
            ["bottomLiftApproach", "bottomLift"],
            ["bottomLiftApproach", "lowerFarRight"],
            ["lowerFarRight", "bottomStair"]
        ],
        "selectable": [
            {"id": "preClinical", "category": "department"},
            {"id": "ugLeft", "category": "department"},
            {"id": "ugRight", "category": "department"},
            {"id": "pgRight", "category": "department"},
            {"id": "pgTwo", "category": "department"},
            {"id": "accounts", "category": "facility"},
            {"id": "office", "category": "facility"},
            {"id": "principal", "category": "facility"},
            {"id": "board", "category": "facility"},
            {"id": "topLift", "category": "lift"},
            {"id": "bottomLift", "category": "lift"},
            {"id": "backDoor", "category": "entrance"},
            {"id": "stairPG", "category": "staircase"},
            {"id": "stairAccounts", "category": "staircase"},
            {"id": "bottomStair", "category": "staircase"}
        ]
    },
    "2": {
        "nodes": {
            "lift": {"x": 550, "y": 160, "en": "Upper Lift", "kn": "ಮೇಲಿನ ಲಿಫ್ಟ್"},
            "backDoor": {"x": 634, "y": 160, "en": "Back Door", "kn": "ಹಿಂಬಾಗಿಲು"},
            "centerTop": {"x": 617, "y": 250, "en": "Central Corridor (Upper)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಮೇಲ್ಭಾಗ)"},
            "centerConservative": {"x": 617, "y": 380, "en": "Central Corridor (near Conservative Dentistry)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಕನ್ಸರ್ವೇಟಿವ್ ದಂತಚಿಕಿತ್ಸೆ ಹತ್ತಿರ)"},
            "conservative": {"x": 555, "y": 380, "en": "Department of Conservative Dentistry - UG Section", "kn": "ಕನ್ಸರ್ವೇಟಿವ್ ದಂತಚಿಕಿತ್ಸೆ ವಿಭಾಗ - ಯುಜಿ"},
            "centerLower": {"x": 617, "y": 785, "en": "Central Corridor (Staircase Level)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಮೆಟ್ಟಿಲು ಮಟ್ಟ)"},
            "centerBottom": {"x": 617, "y": 870, "en": "Lower Corridor (Center)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಮಧ್ಯ)"},
            "corridorPGClinic": {"x": 310, "y": 870, "en": "Lower Corridor (outside PG Clinic)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಪಿಜಿ ಕ್ಲಿನಿಕ್ ಹೊರಗೆ)"},
            "pgClinic": {"x": 278, "y": 870, "en": "PG Clinic", "kn": "ಪಿಜಿ ಕ್ಲಿನಿಕ್"},
            "stairLeft": {"x": 446, "y": 785, "en": "Left Staircase", "kn": "ಎಡ ಮೆಟ್ಟಿಲು"},
            "stairRight": {"x": 768, "y": 785, "en": "Right Staircase", "kn": "ಬಲ ಮೆಟ್ಟಿಲು"},
            "orthoTop": {"x": 900, "y": 785, "en": "Department of Orthodontics (Upper)", "kn": "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್ ವಿಭಾಗ (ಮೇಲ್ಭಾಗ)"},
            "corridorSeminar": {"x": 364, "y": 870, "en": "Lower Corridor (outside Seminar Hall)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಸೆಮಿನಾರ್ ಹಾಲ್ ಹೊರಗೆ)"},
            "seminarDoor": {"x": 364, "y": 925, "en": "Seminar Hall Doorway", "kn": "ಸೆಮಿನಾರ್ ಹಾಲ್ ಬಾಗಿಲು"},
            "seminar": {"x": 364, "y": 970, "en": "Seminar Hall", "kn": "ಸೆಮಿನಾರ್ ಹಾಲ್"},
            "corridorOrthoDept": {"x": 548, "y": 870, "en": "Lower Corridor (outside Orthodontics)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್ ಹೊರಗೆ)"},
            "orthoDeptDoor": {"x": 548, "y": 925, "en": "Orthodontics Doorway", "kn": "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್ ಬಾಗಿಲು"},
            "orthoDept": {"x": 548, "y": 970, "en": "Department of Orthodontics - Lower Section", "kn": "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್ ವಿಭಾಗ - ಕೆಳ ವಿಭಾಗ"},
            "corridorRecord": {"x": 755, "y": 870, "en": "Lower Corridor (outside Record Room)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ದಾಖಲೆ ಕೊಠಡಿ ಹೊರಗೆ)"},
            "recordDoor": {"x": 755, "y": 925, "en": "Record Room Doorway", "kn": "ದಾಖಲೆ ಕೊಠಡಿ ಬಾಗಿಲು"},
            "record": {"x": 755, "y": 970, "en": "Record Room", "kn": "ದಾಖಲೆ ಕೊಠಡಿ"},
            "corridorNac": {"x": 955, "y": 870, "en": "Lower Corridor (outside NAC)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಎನ್‌ಎಸಿ ಹೊರಗೆ)"},
            "nacDoor": {"x": 955, "y": 925, "en": "NAC Doorway", "kn": "ಎನ್‌ಎಸಿ ಬಾಗಿಲು"},
            "nac": {"x": 955, "y": 970, "en": "NAC", "kn": "ಎನ್‌ಎಸಿ"},
            "rightLower": {"x": 1134, "y": 870, "en": "Lower Right Corridor", "kn": "ಕೆಳ ಬಲ ಕಾರಿಡಾರ್"},
            "bottomLift": {"x": 1134, "y": 970, "en": "Lower Lift", "kn": "ಕೆಳಗಿನ ಲಿಫ್ಟ್"},
            "bottomStairApproach": {"x": 1227, "y": 870, "en": "Lower Corridor (near Staircase)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಮೆಟ್ಟಿಲು ಹತ್ತಿರ)"},
            "bottomStair": {"x": 1227, "y": 1090, "en": "Lower Staircase", "kn": "ಕೆಳಗಿನ ಮೆಟ್ಟಿಲು"},
            "pgOrtho2": {"x": 1153, "y": 559, "en": "PG Ortho Clinic 2 (Provisional)", "kn": "ಪಿಜಿ ಆರ್ಥೋ ಕ್ಲಿನಿಕ್ 2 (ತಾತ್ಕಾಲಿಕ)"},
            "toilet": {"x": 1152, "y": 272, "en": "Toilet (Provisional)", "kn": "ಶೌಚಾಲಯ (ತಾತ್ಕಾಲಿಕ)"}
        },
        "edges": [
            ["lift", "backDoor"],
            ["lift", "centerTop"],
            ["backDoor", "centerTop"],
            ["centerTop", "centerConservative"],
            ["centerConservative", "conservative"],
            ["centerConservative", "centerLower"],
            ["centerLower", "stairLeft"],
            ["centerLower", "stairRight"],
            ["stairRight", "orthoTop"],
            ["centerLower", "centerBottom"],
            ["centerBottom", "corridorOrthoDept"],
            ["corridorOrthoDept", "orthoDeptDoor"],
            ["orthoDeptDoor", "orthoDept"],
            ["corridorOrthoDept", "corridorSeminar"],
            ["corridorSeminar", "seminarDoor"],
            ["seminarDoor", "seminar"],
            ["corridorSeminar", "corridorPGClinic"],
            ["corridorPGClinic", "pgClinic"],
            ["centerBottom", "corridorRecord"],
            ["corridorRecord", "recordDoor"],
            ["recordDoor", "record"],
            ["corridorRecord", "corridorNac"],
            ["corridorNac", "nacDoor"],
            ["nacDoor", "nac"],
            ["corridorNac", "rightLower"],
            ["rightLower", "bottomLift"],
            ["rightLower", "bottomStairApproach"],
            ["bottomStairApproach", "bottomStair"],
            ["rightLower", "pgOrtho2"],
            ["pgOrtho2", "toilet"]
        ],
        "provisional_nodes": ["pgOrtho2", "toilet", "orthoTop", "stairLeft", "stairRight"],
        "selectable": [
            {"id": "conservative", "category": "department"},
            {"id": "orthoDept", "category": "department"},
            {"id": "orthoTop", "category": "department"},
            {"id": "pgClinic", "category": "department"},
            {"id": "pgOrtho2", "category": "department"},
            {"id": "seminar", "category": "facility"},
            {"id": "record", "category": "facility"},
            {"id": "nac", "category": "facility"},
            {"id": "toilet", "category": "facility"},
            {"id": "lift", "category": "lift"},
            {"id": "bottomLift", "category": "lift"},
            {"id": "backDoor", "category": "entrance"},
            {"id": "stairLeft", "category": "staircase"},
            {"id": "stairRight", "category": "staircase"},
            {"id": "bottomStair", "category": "staircase"}
        ]
    },
    "3": {
        "nodes": {
            "lift": {"x": 538, "y": 145, "en": "Upper Lift", "kn": "ಮೇಲಿನ ಲಿಫ್ಟ್"},
            "backDoor": {"x": 630, "y": 145, "en": "Back Door", "kn": "ಹಿಂಬಾಗಿಲು"},
            "centralEntry": {"x": 538, "y": 160, "en": "Top Corridor (outside Upper Lift)", "kn": "ಮೇಲ್ಭಾಗದ ಕಾರಿಡಾರ್ (ಮೇಲಿನ ಲಿಫ್ಟ್ ಹೊರಗೆ)"},
            "centralTop": {"x": 580, "y": 160, "en": "Top & Central Corridor Junction", "kn": "ಮೇಲ್ಭಾಗ ಮತ್ತು ಕೇಂದ್ರ ಕಾರಿಡಾರ್ ಜಂಕ್ಷನ್"},
            "topBackDoor": {"x": 630, "y": 160, "en": "Top Corridor (outside Back Door)", "kn": "ಮೇಲ್ಭಾಗದ ಕಾರಿಡಾರ್ (ಹಿಂಬಾಗಿಲು ಹೊರಗೆ)"},
            "topRightCorner": {"x": 1114, "y": 160, "en": "Top-Right Corridor Corner", "kn": "ಮೇಲ್ಭಾಗದ ಬಲ ಕಾರಿಡಾರ್ ತಿರುವು"},
            "centralUG": {"x": 580, "y": 384, "en": "Central Corridor (near Pedodontics UG)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ ಹತ್ತಿರ)"},
            "centralPerioPG": {"x": 580, "y": 432, "en": "Central Corridor (near Periodontics PG)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ಪಿಜಿ ಹತ್ತಿರ)"},
            "doorPedUG": {"x": 530, "y": 384, "en": "Pedodontics UG Clinic", "kn": "ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ ಚಿಕಿತ್ಸಾಲಯ"},
            "doorPerioPG": {"x": 630, "y": 432, "en": "PG Clinic Periodontics", "kn": "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ಪಿಜಿ ಚಿಕಿತ್ಸಾಲಯ"},
            "centralPG": {"x": 580, "y": 688, "en": "Central Corridor (near Pedodontics PG)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಪಿಜಿ ಹತ್ತಿರ)"},
            "centralPerioUG": {"x": 580, "y": 697, "en": "Central Corridor (near Periodontics UG)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ ಹತ್ತಿರ)"},
            "doorPedPG": {"x": 530, "y": 688, "en": "Pedodontics PG Clinic", "kn": "ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಪಿಜಿ ಚಿಕಿತ್ಸಾಲಯ"},
            "doorPerioUG": {"x": 630, "y": 697, "en": "UG Clinic Periodontics", "kn": "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ ಚಿಕಿತ್ಸಾಲಯ"},
            "centralStairRow": {"x": 580, "y": 873, "en": "Central Corridor (Staircase Level)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಮೆಟ್ಟಿಲು ಮಟ್ಟ)"},
            "leftStair": {"x": 447, "y": 873, "en": "Left Staircase", "kn": "ಎಡ ಮೆಟ್ಟಿಲು"},
            "middleStair": {"x": 732, "y": 873, "en": "Middle Staircase", "kn": "ಮಧ್ಯದ ಮೆಟ್ಟಿಲು"},
            "lowerJunction": {"x": 580, "y": 975, "en": "Lower Corridor Junction", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ ಜಂಕ್ಷನ್"},
            "pedPG2": {"x": 375, "y": 975, "en": "Pedodontics PG Clinic 2", "kn": "ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಪಿಜಿ ಚಿಕಿತ್ಸಾಲಯ 2"},
            "perioBottom": {"x": 780, "y": 975, "en": "UG Clinic Periodontics - Lower", "kn": "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ ಚಿಕಿತ್ಸಾಲಯ - ಕೆಳ ವಿಭಾಗ"},
            "rightCorridorMiddle": {"x": 1114, "y": 526, "en": "Right Corridor", "kn": "ಬಲ ಕಾರಿಡಾರ್"},
            "rightCorridorBottom": {"x": 1114, "y": 940, "en": "Right Corridor (Lower)", "kn": "ಬಲ ಕಾರಿಡಾರ್ (ಕೆಳಭಾಗ)"},
            "bottomCorridor": {"x": 1045, "y": 940, "en": "Lower Corridor (outside Lower Lift)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಕೆಳ ಲಿಫ್ಟ್ ಹೊರಗೆ)"},
            "bottomLift": {"x": 1045, "y": 1035, "en": "Lower Lift", "kn": "ಕೆಳಗಿನ ಲಿಫ್ಟ್"},
            "bottomStairApproach": {"x": 1151, "y": 940, "en": "Lower Corridor (outside Lower Staircase)", "kn": "ಕೆಳಗಿನ ಕಾರಿಡಾರ್ (ಕೆಳ ಮೆಟ್ಟಿಲು ಹೊರಗೆ)"},
            "bottomStair": {"x": 1151, "y": 1035, "en": "Lower Staircase", "kn": "ಕೆಳಗಿನ ಮೆಟ್ಟಿಲು"}
        },
        "edges": [
            ["lift", "centralEntry"],
            ["centralEntry", "centralTop"],
            ["centralTop", "topBackDoor"],
            ["topBackDoor", "backDoor"],
            ["topBackDoor", "topRightCorner"],
            ["topRightCorner", "rightCorridorMiddle"],
            ["rightCorridorMiddle", "rightCorridorBottom"],
            ["rightCorridorBottom", "bottomCorridor"],
            ["bottomCorridor", "bottomLift"],
            ["rightCorridorBottom", "bottomStairApproach"],
            ["bottomStairApproach", "bottomStair"],
            ["centralTop", "centralUG"],
            ["centralUG", "doorPedUG"],
            ["centralUG", "centralPerioPG"],
            ["centralPerioPG", "doorPerioPG"],
            ["centralPerioPG", "centralPG"],
            ["centralPG", "doorPedPG"],
            ["centralPG", "centralPerioUG"],
            ["centralPerioUG", "doorPerioUG"],
            ["centralPerioUG", "centralStairRow"],
            ["centralStairRow", "leftStair"],
            ["centralStairRow", "middleStair"],
            ["centralStairRow", "lowerJunction"],
            ["lowerJunction", "pedPG2"],
            ["lowerJunction", "perioBottom"]
        ],
        "selectable": [
            {"id": "doorPedUG", "category": "department"},
            {"id": "doorPedPG", "category": "department"},
            {"id": "pedPG2", "category": "department"},
            {"id": "doorPerioPG", "category": "department"},
            {"id": "doorPerioUG", "category": "department"},
            {"id": "perioBottom", "category": "department"},
            {"id": "lift", "category": "lift"},
            {"id": "bottomLift", "category": "lift"},
            {"id": "backDoor", "category": "entrance"},
            {"id": "leftStair", "category": "staircase"},
            {"id": "middleStair", "category": "staircase"},
            {"id": "bottomStair", "category": "staircase"}
        ]
    },
    "4": {
        "nodes": {
            "upperStart": {"x": 565, "y": 110, "en": "Central Corridor - Upper", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ - ಮೇಲ್ಭಾಗ"},
            "upperTurn": {"x": 565, "y": 324, "en": "Central Corridor (near Community Dentistry UG)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ ಯುಜಿ ಹತ್ತಿರ)"},
            "ugDoor": {"x": 520, "y": 324, "en": "Community Dentistry - UG Section", "kn": "ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ - ಯುಜಿ ವಿಭಾಗ"},
            "middleTurn": {"x": 565, "y": 589, "en": "Central Corridor (near Community Dentistry PG)", "kn": "ಕೇಂದ್ರ ಕಾರಿಡಾರ್ (ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ ಪಿಜಿ ಹತ್ತಿರ)"},
            "pgDoor": {"x": 520, "y": 589, "en": "Community Dentistry - PG Section", "kn": "ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ - ಪಿಜಿ ವಿಭಾಗ"},
            "lowerPassage1": {"x": 565, "y": 824, "en": "Lower Passage (Provisional)", "kn": "ಕೆಳಗಿನ ಮಾರ್ಗ (ತಾತ್ಕಾಲಿಕ)"},
            "oralRightDoor": {"x": 1010, "y": 824, "en": "Oral Pathology Doorway (Provisional)", "kn": "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ ಬಾಗಿಲು (ತಾತ್ಕಾಲಿಕ)"},
            "oralRightCorner": {"x": 850, "y": 824, "en": "Oral Pathology Corridor", "kn": "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ ಒಳ ಮಾರ್ಗ"},
            "oralRightInside": {"x": 850, "y": 750, "en": "Oral Pathology - Right Section", "kn": "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ - ಬಲ ವಿಭಾಗ"},
            "nacCorridor": {"x": 1090, "y": 824, "en": "Corridor outside NAC", "kn": "ಎನ್‌ಎಸಿ ಹೊರಗಿನ ಕಾರಿಡಾರ್"},
            "nacDoor": {"x": 1090, "y": 850, "en": "NAC Doorway (Provisional)", "kn": "ಎನ್‌ಎಸಿ ಬಾಗಿಲು (ತಾತ್ಕಾಲಿಕ)"},
            "nacInside": {"x": 1090, "y": 955, "en": "NAC", "kn": "ಎನ್‌ಎಸಿ"},
            "rightLower": {"x": 1160, "y": 824, "en": "Right Corridor - Lower", "kn": "ಬಲ ಕಾರಿಡಾರ್ - ಕೆಳಭಾಗ"},
            "rightMiddle": {"x": 1160, "y": 480, "en": "Right Corridor - Middle", "kn": "ಬಲ ಕಾರಿಡಾರ್ - ಮಧ್ಯ"},
            "rightTop": {"x": 1160, "y": 110, "en": "Right Corridor - Upper", "kn": "ಬಲ ಕಾರಿಡಾರ್ - ಮೇಲ್ಭಾಗ"},
            "rightLiftApproach": {"x": 1160, "y": 885, "en": "Corridor Junction (Lift & Staircase)", "kn": "ಕಾರಿಡಾರ್ ಜಂಕ್ಷನ್ (ಲಿಫ್ಟ್ ಮತ್ತು ಮೆಟ್ಟಿಲು)"},
            "liftCorridor": {"x": 1205, "y": 885, "en": "Corridor outside Lift", "kn": "ಲಿಫ್ಟ್ ಹೊರಗಿನ ಕಾರಿಡಾರ್"},
            "liftDoor": {"x": 1205, "y": 920, "en": "Lift Doorway (Provisional)", "kn": "ಲಿಫ್ಟ್ ಬಾಗಿಲು (ತಾತ್ಕಾಲಿಕ)"},
            "liftInside": {"x": 1205, "y": 985, "en": "Lift", "kn": "ಲಿಫ್ಟ್"},
            "stairCorridor": {"x": 1285, "y": 885, "en": "Corridor outside Lower Staircase", "kn": "ಕೆಳ ಮೆಟ್ಟಿಲು ಹೊರಗಿನ ಕಾರಿಡಾರ್"},
            "stairDoor": {"x": 1285, "y": 920, "en": "Lower Staircase Doorway (Provisional)", "kn": "ಕೆಳ ಮೆಟ್ಟಿಲು ಬಾಗಿಲು (ತಾತ್ಕಾಲಿಕ)"},
            "stairInside": {"x": 1285, "y": 985, "en": "Staircase - Lower Right", "kn": "ಮೆಟ್ಟಿಲು - ಕೆಳ ಬಲ"},
            "oralLeftInside": {"x": 285, "y": 850, "en": "Oral Pathology - Left Section (No Confirmed Door)", "kn": "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ - ಎಡ ವಿಭಾಗ (ದೃಢೀಕೃತ ಬಾಗಿಲು ಇಲ್ಲ)"},
            "stairLeftInside": {"x": 460, "y": 725, "en": "Staircase - Left (No Confirmed Door)", "kn": "ಮೆಟ್ಟಿಲು - ಎಡ (ದೃಢೀಕೃತ ಬಾಗಿಲು ಇಲ್ಲ)"},
            "stairMiddleInside": {"x": 690, "y": 725, "en": "Staircase - Middle (No Confirmed Door)", "kn": "ಮೆಟ್ಟಿಲು - ಮಧ್ಯ (ದೃಢೀಕೃತ ಬಾಗಿಲು ಇಲ್ಲ)"}
        },
        "edges": [
            ["upperStart", "upperTurn"],
            ["upperTurn", "ugDoor"],
            ["upperTurn", "middleTurn"],
            ["middleTurn", "pgDoor"],
            ["middleTurn", "lowerPassage1"],
            ["lowerPassage1", "oralRightCorner"],
            ["oralRightCorner", "oralRightDoor"],
            ["oralRightCorner", "oralRightInside"],
            ["oralRightDoor", "nacCorridor"],
            ["nacCorridor", "nacDoor"],
            ["nacDoor", "nacInside"],
            ["nacCorridor", "rightLower"],
            ["rightLower", "rightMiddle"],
            ["rightMiddle", "rightTop"],
            ["rightLower", "rightLiftApproach"],
            ["rightLiftApproach", "liftCorridor"],
            ["liftCorridor", "liftDoor"],
            ["liftDoor", "liftInside"],
            ["rightLiftApproach", "stairCorridor"],
            ["stairCorridor", "stairDoor"],
            ["stairDoor", "stairInside"]
        ],
        "unconnected_nodes": ["oralLeftInside", "stairLeftInside", "stairMiddleInside"],
        "provisional_nodes": ["oralRightInside", "nacInside", "liftInside", "stairInside"],
        "selectable": [
            {"id": "ugDoor", "category": "department"},
            {"id": "pgDoor", "category": "department"},
            {"id": "oralRightInside", "category": "department"},
            {"id": "oralLeftInside", "category": "department"},
            {"id": "nacInside", "category": "facility"},
            {"id": "liftInside", "category": "lift"},
            {"id": "stairInside", "category": "staircase"},
            {"id": "stairLeftInside", "category": "staircase"},
            {"id": "stairMiddleInside", "category": "staircase"}
        ]
    }
}


# Vertical connections across floors.
# Only confirmed lifts/staircases on each floor are linked!
VERTICAL_SHAFTS = [
    {
        "id": "upper_lift",
        "mode": "lift",
        "en": "Main / Upper Lift",
        "kn": "ಮುಖ್ಯ / ಮೇಲಿನ ಲಿಫ್ಟ್",
        "floors": {
            "0": "lift1",
            "1": "topLift",
            "2": "lift",
            "3": "lift"
        }
    },
    {
        "id": "lower_lift",
        "mode": "lift",
        "en": "Parking / Lower-Right Lift",
        "kn": "ಪಾರ್ಕಿಂಗ್ / ಕೆಳ-ಬಲ ಲಿಫ್ಟ್",
        "floors": {
            "0": "lift2",
            "1": "bottomLift",
            "2": "bottomLift",
            "3": "bottomLift",
            "4": "liftInside"
        }
    },
    {
        "id": "left_stair",
        "mode": "staircase",
        "en": "Left Staircase",
        "kn": "ಎಡ ಮೆಟ್ಟಿಲು",
        "floors": {
            "0": "staircase1",
            "1": "stairPG",
            "2": "stairLeft",
            "3": "leftStair"
        }
    },
    {
        "id": "middle_stair",
        "mode": "staircase",
        "en": "Right / Middle Staircase",
        "kn": "ಬಲ / ಮಧ್ಯದ ಮೆಟ್ಟಿಲು",
        "floors": {
            "0": "staircase2",
            "1": "stairAccounts",
            "2": "stairRight",
            "3": "middleStair"
        }
    },
    {
        "id": "lower_stair",
        "mode": "staircase",
        "en": "Parking / Lower-Right Staircase",
        "kn": "ಪಾರ್ಕಿಂಗ್ / ಕೆಳ-ಬಲ ಮೆಟ್ಟಿಲು",
        "floors": {
            "0": "staircase3",
            "1": "bottomStair",
            "2": "bottomStair",
            "3": "bottomStair",
            "4": "stairInside"
        }
    }
]


# Reviewed, non-diagnostic symptom / service mappings.
SYMPTOM_MAPPINGS = [
    {
        "id": "oral_exam",
        "keywords": [
            "oral examination", "oral exam", "dental consultation", "consultation",
            "checkup", "check up", "general check", "screening", "mouth ulcer",
            "ulcer", "mouth sore", "lesion", "white patch", "red patch", "first visit",
            "oral medicine", "ಬಾಯಿ ಪರೀಕ್ಷೆ", "ಸಮಾಲೋಚನೆ", "ತಪಾಸಣೆ", "ಬಾಯಿ ಹುಣ್ಣು"
        ],
        "floor": "0",
        "node_id": "oralUG",
        "department_en": "Oral Medicine UG",
        "department_kn": "ಬಾಯಿ ವೈದ್ಯಕೀಯ ಯುಜಿ",
        "reason_en": "Oral Medicine UG handles initial oral examinations, dental consultations, and general mouth screening.",
        "reason_kn": "ಬಾಯಿ ವೈದ್ಯಕೀಯ ಯುಜಿ ವಿಭಾಗವು ಪ್ರಾಥಮಿಕ ಬಾಯಿ ಪರೀಕ್ಷೆ, ದಂತ ಸಮಾಲೋಚನೆ ಮತ್ತು ಸಾಮಾನ್ಯ ತಪಾಸಣೆಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ."
    },
    {
        "id": "tooth_pain",
        "keywords": [
            "tooth pain", "toothache", "tooth ache", "pain in tooth", "cavity",
            "decay", "caries", "filling", "sensitivity", "cold sensitivity", "hot sensitivity",
            "root canal", "rct", "broken tooth", "chipped tooth", "conservative",
            "ಹಲ್ಲು ನೋವು", "ಹಲ್ಲಿನ ನೋವು", "ಹುಳುಕು ಹಲ್ಲು", "ಫಿಲ್ಲಿಂಗ್", "ರೂಟ್ ಕೆನಾಲ್"
        ],
        "floor": "2",
        "node_id": "conservative",
        "department_en": "Department of Conservative Dentistry - UG Section",
        "department_kn": "ಕನ್ಸರ್ವೇಟಿವ್ ದಂತಚಿಕಿತ್ಸೆ ವಿಭಾಗ - ಯುಜಿ",
        "reason_en": "Conservative Dentistry handles tooth pain, cavities, fillings, sensitivity, and root canal care.",
        "reason_kn": "ಕನ್ಸರ್ವೇಟಿವ್ ದಂತಚಿಕಿತ್ಸೆ ವಿಭಾಗವು ಹಲ್ಲು ನೋವು, ಹುಳುಕು ಹಲ್ಲು, ಫಿಲ್ಲಿಂಗ್ ಮತ್ತು ರೂಟ್ ಕೆನಾಲ್ ಸೇವೆಗಳನ್ನು ನೀಡುತ್ತದೆ."
    },
    {
        "id": "orthodontics",
        "keywords": [
            "alignment", "tooth alignment", "braces", "crooked", "crooked teeth",
            "malocclusion", "bite", "overbite", "underbite", "gap between teeth",
            "spacing", "aligner", "orthodontic", "orthodontics", "straighten",
            "ಹಲ್ಲುಗಳ ಜೋಡಣೆ", "ಬ್ರೇಸಸ್", "ವಕ್ರ ಹಲ್ಲು", "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್"
        ],
        "floor": "2",
        "node_id": "orthoDept",
        "department_en": "Department of Orthodontics - Lower Section",
        "department_kn": "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್ ವಿಭಾಗ - ಕೆಳ ವಿಭಾಗ",
        "reason_en": "The Department of Orthodontics handles tooth alignment concerns, braces, and bite correction.",
        "reason_kn": "ಆರ್ಥೋಡಾಂಟಿಕ್ಸ್ ವಿಭಾಗವು ಹಲ್ಲುಗಳ ಜೋಡಣೆ, ಬ್ರೇಸಸ್ ಮತ್ತು ಕಚ್ಚುವಿಕೆ ಸರಿಪಡಿಸುವಿಕೆಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ."
    },
    {
        "id": "periodontics",
        "keywords": [
            "gum", "gums", "bleeding gums", "swollen gums", "gum pain", "gum disease",
            "cleaning", "scaling", "tartar", "plaque", "loose tooth", "loose teeth",
            "bad breath", "periodontics", "periodontal",
            "ಒಸಡು", "ಒಸಡು ರಕ್ತಸ್ರಾವ", "ಒಸಡು ನೋವು", "ಹಲ್ಲು ಸ್ವಚ್ಛತೆ", "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್"
        ],
        "floor": "3",
        "node_id": "doorPerioUG",
        "department_en": "UG Clinic Periodontics",
        "department_kn": "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ ಚಿಕಿತ್ಸಾಲಯ",
        "reason_en": "Periodontics handles gum-related concerns, bleeding gums, teeth cleaning (scaling), and gum care.",
        "reason_kn": "ಪೀರಿಯೋಡಾಂಟಿಕ್ಸ್ ವಿಭಾಗವು ಒಸಡು ಸಂಬಂಧಿತ ಸಮಸ್ಯೆಗಳು, ರಕ್ತಸ್ರಾವ ಮತ್ತು ಹಲ್ಲು ಸ್ವಚ್ಛತೆಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ."
    },
    {
        "id": "pedodontics",
        "keywords": [
            "child", "children", "kid", "kids", "pediatric", "baby tooth", "milk tooth",
            "pedodontics", "son", "daughter", "ಮಗು", "ಮಕ್ಕಳ ಹಲ್ಲು", "ಪೀಡೋಡಾಂಟಿಕ್ಸ್"
        ],
        "floor": "3",
        "node_id": "doorPedUG",
        "department_en": "Pedodontics UG Clinic",
        "department_kn": "ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ ಚಿಕಿತ್ಸಾಲಯ",
        "reason_en": "Pedodontics UG Clinic specializes in dental care for children.",
        "reason_kn": "ಪೀಡೋಡಾಂಟಿಕ್ಸ್ ಯುಜಿ ಚಿಕಿತ್ಸಾಲಯವು ಮಕ್ಕಳ ದಂತ ಆರೈಕೆಗೆ ಮೀಸಲಾಗಿದೆ."
    },
    {
        "id": "oral_surgery",
        "keywords": [
            "extraction", "remove tooth", "pull tooth", "wisdom tooth", "impacted",
            "jaw pain", "jaw swelling", "surgery", "oral surgery", "stitches",
            "ಹಲ್ಲು ತೆಗೆಯುವುದು", "ಬುದ್ಧಿ ಹಲ್ಲು", "ದವಡೆ ನೋವು", "ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ"
        ],
        "floor": "0",
        "node_id": "ugSurgery",
        "department_en": "UG Oral Surgery",
        "department_kn": "ಯುಜಿ ಬಾಯಿ ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ",
        "reason_en": "UG Oral Surgery handles tooth extractions, wisdom tooth concerns, and minor oral surgical care.",
        "reason_kn": "ಯುಜಿ ಬಾಯಿ ಶಸ್ತ್ರಚಿಕಿತ್ಸೆ ವಿಭಾಗವು ಹಲ್ಲು ತೆಗೆಯುವುದು ಮತ್ತು ಬುದ್ಧಿ ಹಲ್ಲಿನ ಚಿಕಿತ್ಸೆಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ."
    },
    {
        "id": "prosthodontics",
        "keywords": [
            "denture", "dentures", "crown", "cap", "bridge", "missing tooth",
            "missing teeth", "artificial tooth", "implant", "prosthodontics",
            "ಕೃತಕ ಹಲ್ಲು", "ದಂತಪಂಕ್ತಿ", "ಕ್ಯಾಪ್", "ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್"
        ],
        "floor": "1",
        "node_id": "ugRight",
        "department_en": "UG Prosthodontics - Central",
        "department_kn": "ಯುಜಿ ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ - ಕೇಂದ್ರ",
        "reason_en": "Prosthodontics handles crowns, bridges, dentures, and replacement of missing teeth.",
        "reason_kn": "ಪ್ರೋಸ್ಥೋಡಾಂಟಿಕ್ಸ್ ವಿಭಾಗವು ಕ್ಯಾಪ್, ಬ್ರಿಡ್ಜ್ ಮತ್ತು ಕೃತಕ ಹಲ್ಲುಗಳ ಜೋಡಣೆಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ."
    },
    {
        "id": "xray",
        "keywords": [
            "x-ray", "xray", "x ray", "radiograph", "scan", "imaging",
            "ಎಕ್ಸ್-ರೇ", "ಎಕ್ಸ್ರೇ"
        ],
        "floor": "0",
        "node_id": "xray",
        "department_en": "X-Ray Dryer",
        "department_kn": "ಎಕ್ಸ್-ರೇ ಡ್ರೈಯರ್",
        "reason_en": "The X-Ray unit is located on the Ground Floor.",
        "reason_kn": "ಎಕ್ಸ್-ರೇ ವಿಭಾಗವು ನೆಲ ಮಹಡಿಯಲ್ಲಿದೆ."
    },
    {
        "id": "oral_pathology",
        "keywords": [
            "pathology", "oral pathology", "biopsy", "lab report", "tissue test", "blood test",
            "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ", "ಬಯಾಪ್ಸಿ", "ಲ್ಯಾಬ್"
        ],
        "floor": "4",
        "node_id": "oralRightInside",
        "department_en": "Oral Pathology - Right Section",
        "department_kn": "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ - ಬಲ ವಿಭಾಗ",
        "reason_en": "Oral Pathology is located on the Fourth Floor.",
        "reason_kn": "ಬಾಯಿ ರೋಗಶಾಸ್ತ್ರ ವಿಭಾಗವು ನಾಲ್ಕನೇ ಮಹಡಿಯಲ್ಲಿದೆ."
    },
    {
        "id": "community_dentistry",
        "keywords": [
            "community", "community dentistry", "public health", "camp", "preventive",
            "awareness", "ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ"
        ],
        "floor": "4",
        "node_id": "ugDoor",
        "department_en": "Community Dentistry - UG Section",
        "department_kn": "ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ - ಯುಜಿ ವಿಭಾಗ",
        "reason_en": "Community Dentistry (UG Section) is located on the Fourth Floor.",
        "reason_kn": "ಸಮುದಾಯ ದಂತಚಿಕಿತ್ಸೆ (ಯುಜಿ ವಿಭಾಗ) ನಾಲ್ಕನೇ ಮಹಡಿಯಲ್ಲಿದೆ."
    },
    {
        "id": "new_reception",
        "keywords": [
            "new patient", "register", "registration", "op card", "new card", "reception",
            "ಹೊಸ ರೋಗಿ", "ನೋಂದಣಿ", "ಸ್ವಾಗತ"
        ],
        "floor": "0",
        "node_id": "newReception",
        "department_en": "New Patient Reception",
        "department_kn": "ಹೊಸ ರೋಗಿಗಳ ಸ್ವಾಗತ ಕೇಂದ್ರ",
        "reason_en": "New patients can register and receive guidance at New Patient Reception on the Ground Floor.",
        "reason_kn": "ಹೊಸ ರೋಗಿಗಳು ನೆಲ ಮಹಡಿಯಲ್ಲಿರುವ ಹೊಸ ರೋಗಿಗಳ ಸ್ವಾಗತ ಕೇಂದ್ರದಲ್ಲಿ ನೋಂದಣಿ ಮಾಡಬಹುದು."
    },
    {
        "id": "old_reception",
        "keywords": [
            "old patient", "follow up", "followup", "returning patient", "old card",
            "ಹಳೆಯ ರೋಗಿ", "ಮರು ಭೇಟಿ"
        ],
        "floor": "0",
        "node_id": "oldReception",
        "department_en": "Old Patient Reception",
        "department_kn": "ಹಳೆಯ ರೋಗಿಗಳ ಸ್ವಾಗತ ಕೇಂದ್ರ",
        "reason_en": "Returning patients can check in at Old Patient Reception on the Ground Floor.",
        "reason_kn": "ಹಳೆಯ ರೋಗಿಗಳು ನೆಲ ಮಹಡಿಯಲ್ಲಿರುವ ಹಳೆಯ ರೋಗಿಗಳ ಸ್ವಾಗತ ಕೇಂದ್ರವನ್ನು ಸಂಪರ್ಕಿಸಬಹುದು."
    },
    {
        "id": "accounts",
        "keywords": [
            "fee", "fees", "payment", "pay", "bill", "billing", "receipt", "accounts", "cash",
            "ಶುಲ್ಕ", "ಪಾವತಿ", "ಬಿಲ್", "ಲೆಕ್ಕಪತ್ರ"
        ],
        "floor": "1",
        "node_id": "accounts",
        "department_en": "Accounts",
        "department_kn": "ಲೆಕ್ಕಪತ್ರ ವಿಭಾಗ",
        "reason_en": "Fee payments and billing are handled at the Accounts counter on the First Floor.",
        "reason_kn": "ಶುಲ್ಕ ಪಾವತಿ ಮತ್ತು ಬಿಲ್ಲಿಂಗ್ ಮೊದಲ ಮಹಡಿಯ ಲೆಕ್ಕಪತ್ರ ವಿಭಾಗದಲ್ಲಿದೆ."
    },
    {
        "id": "office",
        "keywords": [
            "office", "admin", "administration", "certificate", "records", "principal", "board room",
            "ಕಚೇರಿ", "ಪ್ರಾಂಶುಪಾಲರು", "ಬೋರ್ಡ್ ರೂಮ್"
        ],
        "floor": "1",
        "node_id": "office",
        "department_en": "Office",
        "department_kn": "ಕಚೇರಿ",
        "reason_en": "The Administrative Office (along with Principal's Chamber and Board Room) is on the First Floor.",
        "reason_kn": "ಆಡಳಿತ ಕಚೇರಿ (ಮತ್ತು ಪ್ರಾಂಶುಪಾಲರ ಕೊಠಡಿ, ಬೋರ್ಡ್ ರೂಮ್) ಮೊದಲ ಮಹಡಿಯಲ್ಲಿದೆ."
    }
]
