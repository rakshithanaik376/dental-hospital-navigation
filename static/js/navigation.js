/* ========================================================
   Dental Hospital Smart Indoor Navigation Controller
   ======================================================== */

(function () {
  const NS = "http://www.w3.org/2000/svg";
  const data = window.HOSPITAL_DATA || {};
  const initState = window.INITIAL_NAV_STATE || {};

  let currentViewFloor = String(initState.viewFloor || "0");
  let activeRouteData = null;
  let flatSteps = [];
  let activeStepIndex = 0;

  let originalStart = null;
  let originalEnd = null;
  let isReturning = false;

  // Walking / position-tracking state
  let positionMarkers = {}; // floorId -> SVG circle element
  let futureArrows = {};    // floorId -> SVG polygon element
  let currentPositionPoint = null; // {x, y, floor} of the "You are here" marker

  // -------------------------------------------------------
  // 1. INITIALIZE ORIGINAL SVG STAIR TREADS & DOORS
  // -------------------------------------------------------
  function initOriginalSvgDetails() {
    // Floor 1 stair treads & doors
    const f1Steps = document.getElementById("floor1-steps");
    if (f1Steps && f1Steps.children.length === 0) {
      const addPath = (parent, d) => {
        const p = document.createElementNS(NS, "path");
        p.setAttribute("d", d);
        parent.appendChild(p);
      };
      for (let x = 303; x < 489; x += 22.5) addPath(f1Steps, `M${x} 713V810`);
      for (let x = 624; x < 784; x += 22.5) addPath(f1Steps, `M${x} 713V810`);
      for (let y = 927; y <= 1029; y += 17) addPath(f1Steps, `M1222 ${y}H1324`);
    }

    const f1Doors = document.getElementById("floor1-doors");
    if (f1Doors && f1Doors.children.length === 0) {
      const addDoor = (x, y, side) => {
        const g = document.createElementNS(NS, "g");
        g.dataset.door = side;
        g.setAttribute(
          "transform",
          `translate(${x} ${y}) ${
            side === "right"
              ? "scale(-1 1)"
              : side === "top"
              ? "matrix(0 -1 -1 0 0 0)"
              : ""
          }`
        );
        g.innerHTML = `
          <path d="M0 0V32" stroke="#fffdf6" stroke-width="8"/>
          <path class="door" d="M0 0 A32 32 0 0 1 32 32 H0"/>
        `;
        f1Doors.appendChild(g);
      };
      [
        [489, 325, "right"],
        [602, 322, "left"],
        [489, 646, "right"],
        [602, 645, "left"],
        [1083, 718, "left"],
        [475, 994, "right"],
        [578, 994, "left"],
        [282, 837, "left"],
        [489, 125, "top"],
        [591, 125, "top"],
        [828, 812, "top"],
        [435, 910, "top"],
        [1166, 959, "top"],
      ].forEach((d) => addDoor(...d));
    }

    // Floor 2 stair lines
    const f2Stairs = document.getElementById("floor2-stair-lines");
    if (f2Stairs && f2Stairs.children.length === 0) {
      const stairLine = (x1, y1, x2, y2) => {
        const n = document.createElementNS(NS, "line");
        n.setAttribute("x1", x1);
        n.setAttribute("y1", y1);
        n.setAttribute("x2", x2);
        n.setAttribute("y2", y2);
        f2Stairs.appendChild(n);
      };
      for (let y = 738; y < 830; y += 15) stairLine(345, y, 547, y);
      for (let y = 738; y < 838; y += 15) stairLine(687, y, 850, y);
      for (let y = 976; y < 1105; y += 16) stairLine(1178, y, 1276, y);
    }

    // Floor 3 stair treads
    const f3Treads = document.getElementById("floor3-treads");
    if (f3Treads && f3Treads.children.length === 0) {
      const addLine = (x1, y1, x2, y2) => {
        const n = document.createElementNS(NS, "line");
        n.setAttribute("x1", x1);
        n.setAttribute("y1", y1);
        n.setAttribute("x2", x2);
        n.setAttribute("y2", y2);
        f3Treads.appendChild(n);
      };
      for (let y = 837; y < 924; y += 14) addLine(383, y, 512, y);
      for (let y = 837; y < 905; y += 14) addLine(673, y, 792, y);
      for (let y = 967; y < 1067; y += 14) addLine(1092, y, 1211, y);
    }

    // Floor 4 stair treads
    const f4Treads = document.getElementById("floor4-treads");
    if (f4Treads && f4Treads.children.length === 0) {
      const addLine = (x1, y1, x2, y2) => {
        const n = document.createElementNS(NS, "line");
        n.setAttribute("x1", x1);
        n.setAttribute("y1", y1);
        n.setAttribute("x2", x2);
        n.setAttribute("y2", y2);
        f4Treads.appendChild(n);
      };
      for (let y = 665; y < 792; y += 15) addLine(408, y, 512, y);
      for (let x = 625; x < 763; x += 15) addLine(x, 660, x, 790);
      for (let y = 935; y < 1042; y += 14) addLine(1248, y, 1322, y);
    }
  }

  // -------------------------------------------------------
  // 2. DROPDOWN & SESSION STATE HELPERS
  // -------------------------------------------------------
  function getFloorLabel(floorId) {
    const f = data.floors[floorId];
    if (!f) return floorId;
    return window.currentLang === "kn" ? f.name_kn : f.name_en;
  }

  function getNodeLabel(floorId, nodeId) {
    const f = data.floor_graphs[floorId];
    if (!f || !f.nodes[nodeId]) return nodeId;
    return window.currentLang === "kn" ? f.nodes[nodeId].kn : f.nodes[nodeId].en;
  }

  function populateFloorSelect(selectEl, selectedFloor) {
    selectEl.innerHTML = "";
    ["0", "1", "2", "3", "4"].forEach((fid) => {
      const opt = document.createElement("option");
      opt.value = fid;
      opt.textContent = getFloorLabel(fid);
      selectEl.appendChild(opt);
    });
    selectEl.value = selectedFloor in data.floors ? selectedFloor : "0";
  }

  function populateLocationSelect(selectEl, floorId, selectedNodeId) {
    const fgraph = data.floor_graphs[floorId];
    selectEl.innerHTML = "";
    if (!fgraph) return;
    fgraph.selectable.forEach((item) => {
      const opt = document.createElement("option");
      opt.value = item.id;
      opt.textContent = getNodeLabel(floorId, item.id);
      selectEl.appendChild(opt);
    });
    if (selectedNodeId && fgraph.nodes[selectedNodeId]) {
      selectEl.value = selectedNodeId;
    }
  }

  function updateSelectedDestinationBanner() {
    const banner = document.getElementById("selectedDestBanner");
    const bannerText = document.getElementById("selectedDestText");
    const endFloor = document.getElementById("endFloor").value;
    const endNode = document.getElementById("endLoc").value;

    if (!banner || !bannerText || !endNode) return;
    banner.style.display = "flex";
    bannerText.textContent = `${getNodeLabel(endFloor, endNode)} (${getFloorLabel(endFloor)})`;

    // Sync to sessionStorage and URL query parameters without reloading
    try {
      sessionStorage.setItem(
        "dh_destination",
        JSON.stringify({ floor: endFloor, node: endNode })
      );
      const url = new URL(window.location.href);
      url.searchParams.set("destFloor", endFloor);
      url.searchParams.set("dest", endNode);
      window.history.replaceState({}, "", url.toString());
    } catch (_) {}
  }

  function switchFloorView(floorId) {
    currentViewFloor = String(floorId);
    document.querySelectorAll(".floor-panel").forEach((panel) => {
      panel.classList.toggle("active", panel.dataset.floor === currentViewFloor);
    });
    document.querySelectorAll(".floor-tab").forEach((tab) => {
      tab.classList.toggle("active", tab.dataset.floor === currentViewFloor);
    });

    const fInfo = data.floors[currentViewFloor];
    const titleEl = document.getElementById("activeFloorHeading");
    const subEl = document.getElementById("activeFloorSubtitle");
    const notesEl = document.getElementById("archNotesList");

    if (fInfo && titleEl && subEl) {
      titleEl.textContent = window.currentLang === "kn" ? fInfo.name_kn : fInfo.name_en;
      subEl.textContent = window.currentLang === "kn" ? fInfo.subtitle_kn : fInfo.subtitle_en;
    }
    if (fInfo && notesEl) {
      const notes =
        window.currentLang === "kn" ? fInfo.architecture_notes_kn : fInfo.architecture_notes_en;
      notesEl.innerHTML = notes.map((n) => `<li>${n}</li>`).join("");
    }
  }

  // -------------------------------------------------------
  // 3. SVG ROUTE DRAWING & CLEAR
  // -------------------------------------------------------
  function clearFloorSvg(floorId) {
    const poly = document.getElementById(`route-${floorId}`);
    const arrows = document.getElementById(`routeArrows-${floorId}`);
    const sMarker = document.getElementById(`startMarker-${floorId}`);
    const eMarker = document.getElementById(`endMarker-${floorId}`);
    const sLabel = document.getElementById(`startLabel-${floorId}`);
    const eLabel = document.getElementById(`endLabel-${floorId}`);

    if (poly) {
      poly.style.display = "none";
      poly.setAttribute("points", "");
    }
    if (arrows) arrows.innerHTML = "";
    positionMarkers[floorId] = null;
    futureArrows[floorId] = null;
    [sMarker, eMarker, sLabel, eLabel].forEach((el) => {
      if (el) el.setAttribute("opacity", "0");
    });
  }

  function clearAllFloorSvgs() {
    ["0", "1", "2", "3", "4"].forEach(clearFloorSvg);
    document.querySelectorAll(".floor-tab").forEach((tab) => tab.classList.remove("has-route"));
  }

  function drawArrowsOnFloor(floorId, points) {
    const group = document.getElementById(`routeArrows-${floorId}`);
    if (!group) return;
    group.innerHTML = "";

    const isGround = floorId === "0";
    const spacing = isGround ? 55 : 85;
    const arrowSize = isGround ? 7 : 9;

    // Draw directional arrowheads on segments (keep final doorway crisp)
    for (let i = 0; i < points.length - 1; i++) {
      const a = points[i];
      const b = points[i + 1];
      const dx = b.x - a.x;
      const dy = b.y - a.y;
      const len = Math.hypot(dx, dy);
      if (len < 36) continue;

      const angleDeg = (Math.atan2(dy, dx) * 180) / Math.PI;
      const maxDist = i === points.length - 2 ? len - 22 : len - 14;
      for (let d = 26; d < maxDist; d += spacing) {
        const x = a.x + (dx / len) * d;
        const y = a.y + (dy / len) * d;

        const poly = document.createElementNS(NS, "polygon");
        poly.setAttribute(
          "points",
          `-${arrowSize},-${arrowSize * 0.65} 0,-${arrowSize * 0.65} ${arrowSize * 1.15},0 0,${arrowSize * 0.65} -${arrowSize},${arrowSize * 0.65} -${arrowSize * 0.3},0`
        );
        poly.setAttribute("transform", `translate(${x} ${y}) rotate(${angleDeg})`);
        poly.setAttribute("class", "route-arrow");
        group.appendChild(poly);
      }
    }
  }

  // -------------------------------------------------------
  // 3.2. ROUTE OVERLAY ELEMENTS (POSITION MARKER + FUTURE ARROW)
  // -------------------------------------------------------
  function ensureRouteOverlays(floorId) {
    const group = document.getElementById(`routeArrows-${floorId}`);
    if (!group) return;

    if (!positionMarkers[floorId]) {
      const marker = document.createElementNS(NS, "circle");
      marker.setAttribute("class", "position-marker");
      marker.setAttribute("r", "8");
      marker.setAttribute("opacity", "0");
      group.appendChild(marker);
      positionMarkers[floorId] = marker;
    }

    if (!futureArrows[floorId]) {
      const arrow = document.createElementNS(NS, "polygon");
      arrow.setAttribute("class", "future-arrow");
      arrow.setAttribute("points", "-7,-5 0,-5 9,0 0,5 -7,5 -3,0");
      arrow.setAttribute("opacity", "0");
      group.appendChild(arrow);
      futureArrows[floorId] = arrow;
    }
  }

  function hideRouteOverlays(floorId) {
    if (positionMarkers[floorId]) positionMarkers[floorId].setAttribute("opacity", "0");
    if (futureArrows[floorId]) futureArrows[floorId].setAttribute("opacity", "0");
  }

  function showPositionAt(floorId, x, y) {
    if (positionMarkers[floorId]) {
      positionMarkers[floorId].setAttribute("cx", x);
      positionMarkers[floorId].setAttribute("cy", y);
      positionMarkers[floorId].setAttribute("opacity", "1");
      currentPositionPoint = { x, y, floor: floorId };
    }
  }

  function showFutureArrow(floorId, x, y, angleDeg) {
    const arrow = futureArrows[floorId];
    if (!arrow) return;
    if (angleDeg === null || angleDeg === undefined) {
      arrow.setAttribute("opacity", "0");
      return;
    }
    arrow.setAttribute("transform", `translate(${x} ${y}) rotate(${angleDeg})`);
    arrow.setAttribute("opacity", "1");
  }

  function drawWalkLeg(leg) {
    const floorId = String(leg.floor);
    const pts = leg.points;
    if (!pts || pts.length === 0) return;

    const poly = document.getElementById(`route-${floorId}`);
    const sMarker = document.getElementById(`startMarker-${floorId}`);
    const eMarker = document.getElementById(`endMarker-${floorId}`);
    const sLabel = document.getElementById(`startLabel-${floorId}`);
    const eLabel = document.getElementById(`endLabel-${floorId}`);

    if (poly) {
      poly.setAttribute("points", pts.map((p) => `${p.x},${p.y}`).join(" "));
      poly.style.display = "block";
    }

    drawArrowsOnFloor(floorId, pts);

    // Ensure position marker & future arrow elements exist on this floor
    ensureRouteOverlays(floorId);

    const first = pts[0];
    const last = pts[pts.length - 1];
    const labelOffset = floorId === "0" ? 18 : 24;

    // Place the "You are here" position marker at the start of this walking leg
    showPositionAt(floorId, first.x, first.y);

    if (sMarker && sLabel) {
      sMarker.setAttribute("cx", first.x);
      sMarker.setAttribute("cy", first.y);
      sMarker.setAttribute("opacity", "1");
      sLabel.setAttribute("x", first.x);
      sLabel.setAttribute("y", first.y - labelOffset);
      sLabel.textContent = window.currentLang === "kn" ? "ಪ್ರಾರಂಭ" : "START";
      sLabel.setAttribute("opacity", "1");
    }

    if (eMarker && eLabel) {
      eMarker.setAttribute("cx", last.x);
      eMarker.setAttribute("cy", last.y);
      eMarker.setAttribute("opacity", "1");
      eLabel.setAttribute("x", last.x);
      eLabel.setAttribute("y", last.y - labelOffset);
      eLabel.textContent = window.currentLang === "kn" ? "ಗಮ್ಯಸ್ಥಾನ" : "DESTINATION";
      eLabel.setAttribute("opacity", "1");
    }

    const tab = document.querySelector(`.floor-tab[data-floor="${floorId}"]`);
    if (tab) tab.classList.add("has-route");
  }

  // -------------------------------------------------------
  // 4. RENDER STEP-BY-STEP & COMPASS SYNC
  // -------------------------------------------------------
  function buildFlatSteps(routeData) {
    flatSteps = [];
    routeData.legs.forEach((leg) => {
      if (leg.type === "walk") {
        leg.segments.forEach((seg) => {
          flatSteps.push({
            type: "walk",
            floor: leg.floor,
            bearing: seg.bearing,
            fromX: seg.from.x,
            fromY: seg.from.y,
            toX: seg.to.x,
            toY: seg.to.y,
            text_en: seg.step_en,
            text_kn: seg.step_kn,
            from_id: seg.from.id,
          });
        });
      } else if (leg.type === "transfer") {
        flatSteps.push({
          type: "transfer",
          floor: leg.from_floor,
          to_floor: leg.to_floor,
          bearing: null,
          text_en: leg.instruction_en,
          text_kn: leg.instruction_kn,
        });
      }
    });
  }

  function selectStep(idx) {
    if (!flatSteps.length) return;
    activeStepIndex = Math.max(0, Math.min(idx, flatSteps.length - 1));
    const step = flatSteps[activeStepIndex];

    // Switch floor map if step is on another floor
    if (step.floor && step.floor !== currentViewFloor) {
      switchFloorView(step.floor);
    }

    // Highlight active step in UI
    document.querySelectorAll("#stepsList .step-item").forEach((el, i) => {
      el.classList.toggle("active", i === activeStepIndex);
    });

    const stepBadge = document.getElementById("activeStepBadge");
    if (stepBadge) {
      stepBadge.textContent = `${window.t("activeStepLabel")} ${activeStepIndex + 1}/${flatSteps.length}`;
    }

    // Update live phone compass with this segment's required bearing
    if (window.CompassController) {
      window.CompassController.setRequiredSegmentBearing(step.bearing);
    }

    // --- Position marker ("You are here") + Future arrow (next step direction) ---
    // Hide overlays on all floors first
    ["0", "1", "2", "3", "4"].forEach((f) => hideRouteOverlays(f));

    if (step.type === "walk" && step.fromX != null && step.fromY != null) {
      // Show "You are here" at the start of the current walking segment
      showPositionAt(step.floor, step.fromX, step.fromY);

      // Show future arrow pointing along this segment's bearing (direction to walk next).
      // Bearing: 0=up(North),90=right(East). Arrow polygon points right at 0° rotation,
      // so subtract 90° to align with bearing.
      const arrowAngle = step.bearing != null ? step.bearing - 90 : null;
      showFutureArrow(step.floor, step.fromX, step.fromY, arrowAngle);
    }
  }

  function renderStepsAndTransfers(routeData) {
    const stepsList = document.getElementById("stepsList");
    const transferBox = document.getElementById("transferBanner");
    const prevBtn = document.getElementById("prevStepBtn");
    const nextBtn = document.getElementById("nextStepBtn");

    buildFlatSteps(routeData);

    if (!stepsList) return;
    stepsList.innerHTML = "";

    const transferLegs = routeData.legs.filter((l) => l.type === "transfer");
    if (transferBox) {
      if (transferLegs.length > 0) {
        const firstT = transferLegs[0];
        const msg =
          window.currentLang === "kn" ? firstT.instruction_kn : firstT.instruction_en;
        const targetLabel = getFloorLabel(firstT.to_floor);
        transferBox.style.display = "flex";
        transferBox.innerHTML = `
          <div>
            <strong>${window.currentLang === "kn" ? "ಮಹಡಿ ಬದಲಾವಣೆ:" : "Floor-to-Floor Transfer:"}</strong>
            <span>${msg}</span>
          </div>
          <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
            <button type="button" class="btn btn-primary" id="switchTargetFloorBtn">
              ${window.t("switchFloorBtn")} ${targetLabel}
            </button>
            <button type="button" class="btn btn-secondary" id="switchBackSourceBtn">
              ${window.t("transferBackBtn")}
            </button>
          </div>
        `;
        document
          .getElementById("switchTargetFloorBtn")
          .addEventListener("click", () => switchFloorView(firstT.to_floor));
        document
          .getElementById("switchBackSourceBtn")
          .addEventListener("click", () => {
            // Calculate and draw a proper return route back to the original start,
            // not just switch the floor view.
            returnRouteHandler();
          });
      } else {
        transferBox.style.display = "none";
      }
    }

    flatSteps.forEach((step, idx) => {
      const li = document.createElement("li");
      li.className = `step-item ${step.type === "transfer" ? "transfer-step" : ""}`;
      const fName = getFloorLabel(step.floor);
      const body = window.currentLang === "kn" ? step.text_kn : step.text_en;
      li.textContent = `${idx + 1}. [${fName}] ${body}`;
      li.addEventListener("click", () => selectStep(idx));
      stepsList.appendChild(li);
    });

    if (prevBtn) prevBtn.disabled = flatSteps.length === 0;
    if (nextBtn) nextBtn.disabled = flatSteps.length === 0;

    if (flatSteps.length > 0) {
      selectStep(0);
    }
  }

  // -------------------------------------------------------
  // 5. REQUEST & DISPLAY ROUTE
  // -------------------------------------------------------
  async function calculateAndDrawRoute(startFloor, startNode, endFloor, endNode) {
    const mode = document.getElementById("travelMode").value;
    const statusBox = document.getElementById("routeMessage");

    clearAllFloorSvgs();

    try {
      const res = await fetch("/api/route", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          startFloor,
          startNode,
          endFloor,
          endNode,
          mode,
        }),
      });
      const result = await res.json();

      if (!result.ok) {
        activeRouteData = null;
        if (statusBox) {
          statusBox.className = "status-banner error";
          statusBox.textContent =
            window.currentLang === "kn" ? result.error_kn : result.error_en;
        }
        document.getElementById("stepsList").innerHTML = "";
        document.getElementById("transferBanner").style.display = "none";
        if (window.CompassController) {
          window.CompassController.setRequiredSegmentBearing(null);
        }
        return false;
      }

      activeRouteData = result;
      result.legs.forEach((leg) => {
        if (leg.type === "walk") {
          drawWalkLeg(leg);
        }
      });

      // Open starting floor map so user sees the green START marker immediately
      switchFloorView(startFloor);
      renderStepsAndTransfers(result);

      if (statusBox) {
        statusBox.className = "status-banner success";
        const sLabel = `${getNodeLabel(startFloor, startNode)} (${getFloorLabel(startFloor)})`;
        const eLabel = `${getNodeLabel(endFloor, endNode)} (${getFloorLabel(endFloor)})`;
        statusBox.textContent =
          window.currentLang === "kn"
            ? `ಮಾರ್ಗ ಸಿದ್ಧವಾಗಿದೆ: ${sLabel} → ${eLabel} | ನೀಲಿ ಬಾಣಗಳನ್ನು ಅನುಸರಿಸಿ.`
            : `Route ready: ${sLabel} → ${eLabel} | Follow the blue arrows.`;
      }

      document.getElementById("returnButton").disabled = false;
      const simBtn = document.getElementById("simOffRouteBtn");
      if (simBtn) simBtn.disabled = false;
      return true;
    } catch (err) {
      if (statusBox) {
        statusBox.className = "status-banner error";
        statusBox.textContent =
          window.currentLang === "kn"
            ? "ಮಾರ್ಗ ಲೆಕ್ಕಾಚಾರದಲ್ಲಿ ದೋಷ ಉಂಟಾಗಿದೆ."
            : "Error communicating with navigation server.";
      }
      return false;
    }
  }

  function showRouteHandler() {
    const startFloor = document.getElementById("startFloor").value;
    const startNode = document.getElementById("startLoc").value;
    const endFloor = document.getElementById("endFloor").value;
    const endNode = document.getElementById("endLoc").value;

    originalStart = { floor: startFloor, node: startNode };
    originalEnd = { floor: endFloor, node: endNode };
    isReturning = false;
    document.getElementById("returnButton").textContent = window.t("returnBtn");

    calculateAndDrawRoute(startFloor, startNode, endFloor, endNode);
  }

  function returnRouteHandler() {
    if (!originalStart || !originalEnd) return;
    let s, e;
    if (!isReturning) {
      s = originalEnd;
      e = originalStart;
      isReturning = true;
    } else {
      s = originalStart;
      e = originalEnd;
      isReturning = false;
    }

    const startFloorSel = document.getElementById("startFloor");
    const startLocSel = document.getElementById("startLoc");
    const endFloorSel = document.getElementById("endFloor");
    const endLocSel = document.getElementById("endLoc");

    startFloorSel.value = s.floor;
    populateLocationSelect(startLocSel, s.floor, s.node);
    endFloorSel.value = e.floor;
    populateLocationSelect(endLocSel, e.floor, e.node);
    updateSelectedDestinationBanner();

    document.getElementById("returnButton").textContent = isReturning
      ? window.t("showOriginalBtn")
      : window.t("returnBtn");

    calculateAndDrawRoute(s.floor, s.node, e.floor, e.node);
  }

  function clearRouteHandler() {
    clearAllFloorSvgs();
    activeRouteData = null;
    flatSteps = [];
    activeStepIndex = 0;
    currentPositionPoint = null;
    originalStart = null;
    originalEnd = null;
    isReturning = false;

    const statusBox = document.getElementById("routeMessage");
    if (statusBox) {
      statusBox.className = "status-banner";
      statusBox.textContent = window.t("defaultMsg");
    }
    const stepsList = document.getElementById("stepsList");
    if (stepsList) {
      stepsList.innerHTML = `<li class="muted">${window.t("noStepsYet")}</li>`;
    }
    document.getElementById("transferBanner").style.display = "none";
    document.getElementById("returnButton").disabled = true;
    document.getElementById("returnButton").textContent = window.t("returnBtn");
    document.getElementById("prevStepBtn").disabled = true;
    document.getElementById("nextStepBtn").disabled = true;

    const simBtn = document.getElementById("simOffRouteBtn");
    if (simBtn) simBtn.disabled = true;
    const posBadge = document.getElementById("posModeBadge");
    if (posBadge) posBadge.textContent = window.t("posBadgeLabel");

    if (window.CompassController) {
      window.CompassController.setRequiredSegmentBearing(null);
    }
  }

  // -------------------------------------------------------
  // 6. SIMULATED BLE OFF-ROUTE DEMO (SECTION 7)
  // -------------------------------------------------------
  function simulateBleOffRoute() {
    if (!activeRouteData) return;
    const posBadge = document.getElementById("posModeBadge");
    const statusBox = document.getElementById("routeMessage");
    if (posBadge) posBadge.textContent = window.t("posBadgeSim");

    // Pick a different nearby valid starting node on the currently viewed floor
    const fgraph = data.floor_graphs[currentViewFloor];
    const endFloor = document.getElementById("endFloor").value;
    const endNode = document.getElementById("endLoc").value;

    const candidate = fgraph.selectable.find(
      (item) =>
        item.id !== endNode &&
        !(fgraph.unconnected_nodes || []).includes(item.id) &&
        item.id !== document.getElementById("startLoc").value
    );
    if (!candidate) return;

    if (statusBox) {
      statusBox.className = "status-banner error";
      statusBox.textContent = window.t("simOffRouteWarn");
    }

    setTimeout(() => {
      document.getElementById("startFloor").value = currentViewFloor;
      populateLocationSelect(
        document.getElementById("startLoc"),
        currentViewFloor,
        candidate.id
      );
      calculateAndDrawRoute(currentViewFloor, candidate.id, endFloor, endNode);
    }, 900);
  }

  // -------------------------------------------------------
  // 7. BOOTSTRAP PAGE
  // -------------------------------------------------------
  document.addEventListener("DOMContentLoaded", () => {
    initOriginalSvgDetails();

    const startFloorSel = document.getElementById("startFloor");
    const startLocSel = document.getElementById("startLoc");
    const endFloorSel = document.getElementById("endFloor");
    const endLocSel = document.getElementById("endLoc");

    if (!startFloorSel || !endFloorSel) return;

    // Determine initial destination (URL params take priority, else sessionStorage)
    let destFloor = initState.destFloor || "0";
    let destNode = initState.destNode || "";
    if (!initState.destValid) {
      try {
        const stored = JSON.parse(sessionStorage.getItem("dh_destination") || "null");
        if (stored && stored.floor in data.floors && data.floor_graphs[stored.floor].nodes[stored.node]) {
          destFloor = stored.floor;
          destNode = stored.node;
        }
      } catch (_) {}
    }
    if (!destNode) {
      destFloor = "0";
      destNode = "oralUG";
    }

    const startFloor = initState.startFloor || "0";
    const startNode = initState.startNode || "entrance";

    populateFloorSelect(startFloorSel, startFloor);
    populateLocationSelect(startLocSel, startFloorSel.value, startNode);

    populateFloorSelect(endFloorSel, destFloor);
    populateLocationSelect(endLocSel, endFloorSel.value, destNode);

    updateSelectedDestinationBanner();
    switchFloorView(initState.destValid ? destFloor : currentViewFloor);

    // Dropdown change handlers
    startFloorSel.addEventListener("change", () => {
      populateLocationSelect(startLocSel, startFloorSel.value);
    });

    endFloorSel.addEventListener("change", () => {
      populateLocationSelect(endLocSel, endFloorSel.value);
      updateSelectedDestinationBanner();
      switchFloorView(endFloorSel.value);
    });

    endLocSel.addEventListener("change", () => {
      updateSelectedDestinationBanner();
    });

    // Floor tabs
    document.querySelectorAll(".floor-tab").forEach((tab) => {
      tab.addEventListener("click", () => switchFloorView(tab.dataset.floor));
    });

    // Main control buttons
    document.getElementById("showRouteButton").addEventListener("click", showRouteHandler);
    document.getElementById("returnButton").addEventListener("click", returnRouteHandler);
    document.getElementById("clearButton").addEventListener("click", clearRouteHandler);

    document.getElementById("prevStepBtn").addEventListener("click", () => {
      selectStep(activeStepIndex - 1);
    });
    document.getElementById("nextStepBtn").addEventListener("click", () => {
      selectStep(activeStepIndex + 1);
    });

    const simOffBtn = document.getElementById("simOffRouteBtn");
    if (simOffBtn) {
      simOffBtn.addEventListener("click", simulateBleOffRoute);
    }

    // Re-translate dynamic dropdowns & route labels when user switches English <-> Kannada
    window.addEventListener("dh:langchange", () => {
      const sf = startFloorSel.value;
      const sl = startLocSel.value;
      const ef = endFloorSel.value;
      const el = endLocSel.value;

      populateFloorSelect(startFloorSel, sf);
      populateLocationSelect(startLocSel, sf, sl);
      populateFloorSelect(endFloorSel, ef);
      populateLocationSelect(endLocSel, ef, el);
      updateSelectedDestinationBanner();
      switchFloorView(currentViewFloor);

      if (activeRouteData) {
        activeRouteData.legs.forEach((leg) => {
          if (leg.type === "walk") drawWalkLeg(leg);
        });
        renderStepsAndTransfers(activeRouteData);
      } else {
        clearRouteHandler();
      }
    });
  });
})();
