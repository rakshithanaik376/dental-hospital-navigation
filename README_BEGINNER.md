# Dental Hospital Smart Indoor Navigation System — Beginner & Viva Guide

## 1. Project Folder Structure

```text
dental-hospital-navigation/
├── app.py                     # Python Flask backend (web pages, Dijkstra algorithm, APIs)
├── hospital_data.py           # All 5 floor coordinates, corridor edges, lifts/stairs, symptom map
├── requirements.txt           # Required Python package (Flask)
├── README_BEGINNER.md         # This beginner & viva preparation guide
├── tests/
│   └── test_navigation.py     # Automated tests for graphs, routes, symptoms, and APIs
├── static/
│   ├── css/
│   │   └── style.css          # Blue-and-white hospital UI + preserved SVG styles for all 5 floors
│   └── js/
│       ├── i18n.js            # English and Kannada translation switcher
│       ├── navigation.js      # Draws SVG routes, arrows, green/red markers, floor-to-floor steps
│       ├── compass.js         # Live phone compass, direction check, alerts, calibration & simulator
│       └── assistant.js       # Smart Hospital Assistant chatbot widget
└── templates/
    ├── base.html              # Shared header, language toggle, and assistant widget
    ├── index.html             # Smart Homepage (symptom input, department suggestion, floor directory)
    ├── navigate.html          # Navigation & Live Compass page (contains all 5 floors)
    └── floors/
        ├── floor_0.svg.html   # Ground Floor original SVG architecture
        ├── floor_1.svg.html   # First Floor original SVG architecture
        ├── floor_2.svg.html   # Second Floor original SVG architecture
        ├── floor_3.svg.html   # Third Floor original SVG architecture
        └── floor_4.svg.html   # Fourth Floor original SVG architecture
```

---

## 2. How to Run the Project

1. Open PowerShell or Command Prompt in the `dental-hospital-navigation` folder:
   ```powershell
   cd C:\Users\user\.gemini\antigravity\scratch\dental-hospital-navigation
   ```
2. Install Flask (if not already installed):
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. Run the Flask server:
   ```powershell
   python app.py
   ```
4. Open your browser and visit:
   `http://127.0.0.1:5000`

> **Important Note for Testing Live Phone Compass on Mobile:**
> Modern mobile browsers (Chrome on Android, Safari on iOS) only allow orientation sensor access over **HTTPS** (or `localhost`). To test on a phone over Wi-Fi, use a local HTTPS tunnel (such as ngrok / Cloudflare Tunnel) or enable HTTPS on Flask. On a laptop without a magnetometer, use the **Desktop / Demo Compass Tester** slider on the Navigation page.

---

## 3. How Frontend and Backend Connect

1. **Homepage (`templates/index.html`) → Backend (`/api/suggest`)**:
   - When the patient types a concern (for example, `"Tooth alignment concern"`), JavaScript sends a `POST` request to `/api/suggest` in `app.py`.
   - `app.py` checks `SYMPTOM_MAPPINGS` in `hospital_data.py` and returns JSON with the department name, floor number, and non-diagnostic disclaimer.
   - When the user clicks **Confirm & Open Navigation Map**, the page opens `/navigate?destFloor=2&dest=orthoDept` and saves the choice in `sessionStorage` so the destination is automatically selected.

2. **Navigation Page (`templates/navigate.html` + `static/js/navigation.js`) → Backend (`/api/route`)**:
   - When the user clicks **Show Route**, `navigation.js` sends `startFloor`, `startNode`, `endFloor`, `endNode`, and `mode` (`any`, `lift`, or `staircase`) to `/api/route`.
   - `app.py` builds the 5-floor graph and runs **Dijkstra's shortest-path algorithm** (`dijkstra_route`).
   - It returns walking legs (with SVG `(x, y)` points, compass bearings, and turn instructions) and floor-transfer legs (`Go to Lift → Select Floor → Exit → Follow the blue route`).
   - `navigation.js` draws the animated blue `<polyline>`, directional `<polygon>` arrowheads, green `START` marker, and red `DESTINATION` marker on the preserved SVG floor plans.

3. **Important JavaScript Functions**:
   - `calculateAndDrawRoute()` in `static/js/navigation.js`: Calls `/api/route`, draws routes on each floor SVG, and builds interactive steps.
   - `selectStep(idx)` in `static/js/navigation.js`: Highlights the current walking step, switches floor maps if needed, and updates `CompassController.setRequiredSegmentBearing()`.
   - `processRawHeading(rawDeg)` & `updateUI()` in `static/js/compass.js`: Smooths phone compass sensor angles using circular `sin`/`cos` averaging, compares the phone heading against the required route bearing, and shows `"Correct direction! Continue."` or `"Wrong direction! Please turn towards the route."`.

---

## 4. Architectural Verification Notes (For Demo & Viva)

- **Preserved Architecture**: All 5 original SVG floor plans (walls, rooms, labels, doors, staircases) are kept intact.
- **First Floor Fix**: Fixed a mismatch in the original First Floor script where the dropdown used `board` while the node was named `boardDoor`.
- **Floor-to-Floor Accuracy**:
  - **Upper / Main Lift** connects Floors 0, 1, 2, and 3 (it is not present on the Fourth Floor SVG).
  - **Parking / Lower-Right Lift & Lower-Right Staircase** connect all 5 floors (0 through 4).
- **Unverified / Provisional Connections (Preserved from Original Plans)**:
  - **Second Floor**: Right-side links (`PG Ortho Clinic 2`, `Toilet`) and middle stair links are marked provisional because the original drawing does not show every doorway.
  - **Fourth Floor**: `Oral Pathology - Left Section`, `Staircase - Left`, and `Staircase - Middle` have no confirmed corridor doors in the original drawing, so the system intentionally shows `"No connected route"` when selected.

---

## 5. Quick Viva Questions & Answers

1. **Q: Why did you use Dijkstra's algorithm?**
   A: Because our hospital corridors form a weighted graph where distances between corridor intersections vary. Dijkstra's algorithm guarantees finding the shortest connected path without cutting through rooms or walls.
2. **Q: Why can't a phone compass alone detect if a patient walked into the wrong corridor?**
   A: A compass (magnetometer) only measures **facing direction** (yaw/heading in degrees), not `(x, y)` indoor position. Knowing exact indoor position and true off-route deviation requires additional indoor positioning hardware such as **BLE beacons**, **Wi-Fi RTT**, or **Visual Positioning**.
3. **Q: How does the system handle magnetic interference in a hospital?**
   A: `compass.js` applies a circular exponential moving average filter to smooth jitter, allows an adjustable angular tolerance slider (`±15°` to `±60°`), includes a Building North calibration offset, and displays `"Direction unclear. Hold your phone steady."` if rapid sensor jumps occur.
