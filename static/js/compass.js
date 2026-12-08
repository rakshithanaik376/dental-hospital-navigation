/* ========================================================
   Live Phone Compass & Direction Guidance Controller
   ========================================================
   Important technical note:
   - A phone compass detects which direction the phone is FACING.
   - It does NOT detect the user's exact indoor coordinates.
   - Real off-route coordinate detection requires BLE beacons,
     Wi-Fi RTT, or Visual Positioning hardware.
   ======================================================== */

window.CompassController = (function () {
  let phoneHeading = null;
  let smoothedSin = null;
  let smoothedCos = null;
  let lastRawHeading = null;
  let jitterCount = 0;
  let sensorActive = false;
  let sensorSupported = true;
  let permissionDenied = false;

  let requiredMapBearing = null; // SVG segment bearing (0 = map top)
  let toleranceDeg = 30;
  let calibrationOffset = 0; // Align map top with real Building North
  let voiceEnabled = false;
  let lastSpokenState = "";
  let lastSpokenTime = 0;
  let simulatedMode = false;

  const SMOOTHING_ALPHA = 0.28;

  function normalizeDeg(deg) {
    return ((deg % 360) + 360) % 360;
  }

  function signedAngleDiff(target, current) {
    return ((target - current + 540) % 360) - 180;
  }

  function getCardinalKey(deg) {
    const dirs = ["dirN", "dirNE", "dirE", "dirSE", "dirS", "dirSW", "dirW", "dirNW"];
    const idx = Math.round(normalizeDeg(deg) / 45) % 8;
    return dirs[idx];
  }

  function speak(text) {
    if (!voiceEnabled || !("speechSynthesis" in window)) return;
    const now = Date.now();
    if (text === lastSpokenState && now - lastSpokenTime < 4500) return;
    if (now - lastSpokenTime < 1800) return;
    try {
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(text);
      utter.lang = window.currentLang === "kn" ? "kn-IN" : "en-IN";
      utter.rate = 0.95;
      window.speechSynthesis.speak(utter);
      lastSpokenState = text;
      lastSpokenTime = now;
    } catch (_) {
      // Ignore speech errors on unsupported browsers
    }
  }

  function processRawHeading(rawDeg) {
    if (rawDeg === null || rawDeg === undefined || Number.isNaN(rawDeg)) {
      return;
    }
    const deg = normalizeDeg(rawDeg);

    // Check for sudden magnetic jumps / sensor instability
    if (lastRawHeading !== null) {
      const jump = Math.abs(signedAngleDiff(deg, lastRawHeading));
      if (jump > 55) {
        jitterCount = Math.min(jitterCount + 1, 5);
      } else {
        jitterCount = Math.max(jitterCount - 1, 0);
      }
    }
    lastRawHeading = deg;

    // Circular exponential moving average so 359 -> 1 wraps cleanly
    const rad = (deg * Math.PI) / 180;
    const s = Math.sin(rad);
    const c = Math.cos(rad);
    if (smoothedSin === null) {
      smoothedSin = s;
      smoothedCos = c;
    } else {
      smoothedSin = SMOOTHING_ALPHA * s + (1 - SMOOTHING_ALPHA) * smoothedSin;
      smoothedCos = SMOOTHING_ALPHA * c + (1 - SMOOTHING_ALPHA) * smoothedCos;
    }

    phoneHeading = normalizeDeg((Math.atan2(smoothedSin, smoothedCos) * 180) / Math.PI);
    updateUI();
  }

  function handleOrientationEvent(event) {
    if (simulatedMode) return;
    let heading = null;

    // iOS Safari provides webkitCompassHeading (degrees clockwise from True/Magnetic North)
    if (typeof event.webkitCompassHeading === "number") {
      heading = event.webkitCompassHeading;
    } else if (typeof event.alpha === "number") {
      // Standard W3C / Android Chrome: alpha is counter-clockwise from North when absolute
      heading = 360 - event.alpha;
    }

    if (heading === null) {
      return;
    }

    // Account for screen orientation if available
    const screenAngle =
      (window.screen && window.screen.orientation && window.screen.orientation.angle) ||
      window.orientation ||
      0;
    heading = normalizeDeg(heading + screenAngle);
    sensorActive = true;
    processRawHeading(heading);
  }

  async function enableCompass() {
    simulatedMode = false;
    permissionDenied = false;

    // Laptop / desktop has no phone compass sensor — fall back to the demo tester
    // slider so the compass still works on a laptop. Enter simulated mode silently
    // (no error banner); the user moves the Demo Compass Tester slider to drive it.
    if (!("DeviceOrientationEvent" in window)) {
      simulatedMode = true;
      sensorActive = true;
      updateUI();
      return;
    }

    // iOS 13+ requires explicit user-gesture permission
    if (typeof DeviceOrientationEvent.requestPermission === "function") {
      try {
        const response = await DeviceOrientationEvent.requestPermission();
        if (response !== "granted") {
          permissionDenied = true;
          updateUI(window.t("compassDenied"));
          return;
        }
      } catch (err) {
        permissionDenied = true;
        updateUI(window.t("compassDenied"));
        return;
      }
    }

    window.removeEventListener("deviceorientationabsolute", handleOrientationEvent);
    window.removeEventListener("deviceorientation", handleOrientationEvent);

    window.addEventListener("deviceorientationabsolute", handleOrientationEvent, true);
    window.addEventListener("deviceorientation", handleOrientationEvent, true);

    sensorActive = true;
    updateUI();

    // If no sensor readings arrive within 1.8s (e.g., laptop/desktop), show friendly message
    setTimeout(() => {
      if (phoneHeading === null && !simulatedMode) {
        sensorSupported = false;
        updateUI(window.t("compassUnsupported"));
      }
    }, 1800);
  }

  function setRequiredSegmentBearing(bearingDeg) {
    requiredMapBearing = bearingDeg === null || bearingDeg === undefined ? null : normalizeDeg(bearingDeg);
    updateUI();
  }

  function updateUI(explicitNotice) {
    const alertBox = document.getElementById("compassAlert");
    const needle = document.getElementById("compassNeedle");
    const targetMarker = document.getElementById("compassTargetMarker");
    const phoneReadout = document.getElementById("phoneHeadingText");
    const routeReadout = document.getElementById("routeHeadingText");
    const diffReadout = document.getElementById("headingDiffText");

    if (!alertBox) return;

    const targetBearing =
      requiredMapBearing === null ? null : normalizeDeg(requiredMapBearing + calibrationOffset);

    if (targetMarker) {
      if (targetBearing !== null) {
        targetMarker.style.display = "block";
        targetMarker.style.transform = `rotate(${targetBearing}deg)`;
      } else {
        targetMarker.style.display = "none";
      }
    }

    if (routeReadout) {
      if (targetBearing !== null) {
        routeReadout.textContent = `${Math.round(targetBearing)}° · ${window.t(getCardinalKey(targetBearing))}`;
      } else {
        routeReadout.textContent = "—";
      }
    }

    if (phoneHeading !== null && needle) {
      needle.style.transform = `rotate(${phoneHeading}deg)`;
    }

    if (phoneReadout) {
      if (phoneHeading !== null) {
        phoneReadout.textContent = `${Math.round(phoneHeading)}° · ${window.t(getCardinalKey(phoneHeading))}`;
      } else {
        phoneReadout.textContent = "—";
      }
    }

    if (explicitNotice) {
      alertBox.className = "compass-alert turn";
      alertBox.textContent = explicitNotice;
      if (diffReadout) diffReadout.textContent = "—";
      return;
    }

    if (jitterCount >= 3 && !simulatedMode) {
      alertBox.className = "compass-alert turn";
      alertBox.textContent = window.t("compassUnclear");
      if (diffReadout) diffReadout.textContent = "—";
      return;
    }

    if (targetBearing === null || phoneHeading === null) {
      alertBox.className = "compass-alert neutral";
      alertBox.textContent = permissionDenied
        ? window.t("compassDenied")
        : !sensorSupported
        ? window.t("compassUnsupported")
        : window.t("compassStatusWaiting");
      if (diffReadout) diffReadout.textContent = "—";
      return;
    }

    const diff = signedAngleDiff(targetBearing, phoneHeading);
    const absDiff = Math.abs(diff);

    if (diffReadout) {
      diffReadout.textContent = `${diff >= 0 ? "+" : ""}${Math.round(diff)}° (±${toleranceDeg}°)`;
    }

    if (absDiff <= toleranceDeg) {
      const msg = `${window.t("compassCorrect")} ${window.t("compassFollow")}`;
      alertBox.className = "compass-alert correct";
      alertBox.textContent = msg;
      speak(window.t("compassCorrect"));
    } else if (absDiff <= 105) {
      const turnMsg = diff > 0 ? window.t("compassTurnRight") : window.t("compassTurnLeft");
      const msg = `${window.t("compassWrong")} ${turnMsg}`;
      alertBox.className = "compass-alert turn";
      alertBox.textContent = msg;
      speak(turnMsg);
    } else {
      const turnMsg = diff > 0 ? window.t("compassTurnRight") : window.t("compassTurnLeft");
      const msg = `${window.t("compassWrong")} ${turnMsg}`;
      alertBox.className = "compass-alert wrong";
      alertBox.textContent = msg;
      speak(window.t("compassWrong"));
    }
  }

  function initControls() {
    const enableBtn = document.getElementById("enableCompassBtn");
    const voiceBtn = document.getElementById("voiceToggleBtn");
    const tolSlider = document.getElementById("toleranceSlider");
    const tolVal = document.getElementById("toleranceValue");
    const calSlider = document.getElementById("calibrationSlider");
    const calVal = document.getElementById("calibrationValue");
    const simSlider = document.getElementById("simHeadingSlider");
    const simVal = document.getElementById("simHeadingValue");

    if (enableBtn) {
      enableBtn.addEventListener("click", enableCompass);
    }

    if (voiceBtn) {
      voiceBtn.addEventListener("click", () => {
        voiceEnabled = !voiceEnabled;
        voiceBtn.textContent = voiceEnabled ? window.t("voiceToggleOn") : window.t("voiceToggleOff");
        voiceBtn.classList.toggle("btn-success", voiceEnabled);
        voiceBtn.classList.toggle("btn-secondary", !voiceEnabled);
      });
    }

    if (tolSlider && tolVal) {
      tolSlider.addEventListener("input", () => {
        toleranceDeg = Number(tolSlider.value);
        tolVal.textContent = `${toleranceDeg}°`;
        updateUI();
      });
    }

    if (calSlider && calVal) {
      calSlider.addEventListener("input", () => {
        calibrationOffset = Number(calSlider.value);
        calVal.textContent = `${calibrationOffset}°`;
        updateUI();
      });
    }

    if (simSlider && simVal) {
      simSlider.addEventListener("input", () => {
        simulatedMode = true;
        jitterCount = 0;
        const val = Number(simSlider.value);
        simVal.textContent = `${val}°`;
        phoneHeading = val;
        updateUI();
      });
    }

    window.addEventListener("dh:langchange", () => {
      if (voiceBtn) {
        voiceBtn.textContent = voiceEnabled ? window.t("voiceToggleOn") : window.t("voiceToggleOff");
      }
      updateUI();
    });

    updateUI();
  }

  document.addEventListener("DOMContentLoaded", initControls);

  return {
    enableCompass,
    setRequiredSegmentBearing,
    updateUI,
  };
})();
