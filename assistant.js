/* ========================================================
   Smart Hospital Assistant (Chatbot Widget)
   Non-diagnostic directory & floor guidance assistant
   ======================================================== */

(function () {
  document.addEventListener("DOMContentLoaded", () => {
    const fab = document.getElementById("assistantFab");
    const drawer = document.getElementById("assistantDrawer");
    const closeBtn = document.getElementById("assistantClose");
    const form = document.getElementById("assistantForm");
    const input = document.getElementById("assistantInput");
    const messages = document.getElementById("assistantMessages");
    const quickBtns = document.querySelectorAll(".assistant-q-btn");

    if (!fab || !drawer) return;

    fab.addEventListener("click", () => {
      drawer.classList.toggle("open");
      if (drawer.classList.contains("open")) {
        input.focus();
      }
    });

    closeBtn.addEventListener("click", () => {
      drawer.classList.remove("open");
    });

    function appendMsg(text, sender, quickNav) {
      const div = document.createElement("div");
      div.className = `chat-msg ${sender}`;
      const p = document.createElement("div");
      p.textContent = text;
      div.appendChild(p);

      if (quickNav && quickNav.floor !== undefined && quickNav.node_id) {
        const navBtn = document.createElement("button");
        navBtn.type = "button";
        navBtn.className = "btn btn-primary";
        navBtn.style.marginTop = "8px";
        navBtn.style.padding = "6px 10px";
        navBtn.style.fontSize = "0.8rem";
        navBtn.textContent =
          window.currentLang === "kn"
            ? quickNav.label_kn || "ಮಾರ್ಗ ತೋರಿಸಿ"
            : quickNav.label_en || "Navigate Here";
        navBtn.addEventListener("click", () => {
          const url = `/navigate?destFloor=${encodeURIComponent(quickNav.floor)}&dest=${encodeURIComponent(quickNav.node_id)}`;
          window.location.href = url;
        });
        div.appendChild(navBtn);
      }

      messages.appendChild(div);
      messages.scrollTop = messages.scrollHeight;
    }

    async function askAssistant(question) {
      const q = (question || "").trim();
      if (!q) return;
      appendMsg(q, "user");
      input.value = "";

      try {
        const res = await fetch("/api/assistant", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ question: q }),
        });
        const data = await res.json();
        const replyText =
          window.currentLang === "kn" ? data.answer_kn : data.answer_en;
        appendMsg(replyText, "bot", data.quick_nav);
      } catch (err) {
        appendMsg(
          window.currentLang === "kn"
            ? "ಸರ್ವರ್ ಸಂಪರ್ಕದಲ್ಲಿ ದೋಷ ಉಂಟಾಗಿದೆ."
            : "Unable to reach the assistant server right now.",
          "bot"
        );
      }
    }

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      askAssistant(input.value);
    });

    quickBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        askAssistant(btn.textContent);
      });
    });
  });
})();
