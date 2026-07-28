/* ============================================================
   ОН КЛИНИК — landing interactions (no framework, no build step)
   Ports the three interactive behaviours from the design export's
   sections.jsx / component JSX:
     · method tabs switch the detail block   (ByMethod / SegmentedControl)
     · FAQ rows expand / collapse            (Accordion)
     · before/after result wipes on drag     (ResultCard)
   ============================================================ */
(function () {
  "use strict";

  var IMG = "./assets/images/";

  /* ── 5. By method: tabs switch image + copy + advantages ── */
  var METHODS = {
    "Классическая блефаропластика": {
      img: IMG + "prep.png",
      body: "Хирург делает аккуратные разрезы вдоль естественных складок век, удаляет излишки кожи, убирает жировые грыжи и формирует более выразительный, «открытый» взгляд.",
      pros: ["Стойкий результат на 7–10 лет", "Работа со всеми слоями тканей", "Незаметные рубцы в складке"],
    },
    "Трансконъюктивальная": {
      img: IMG + "eyes-before-after.png",
      body: "Разрез выполняется с внутренней стороны века, без внешних надрезов. Подходит для коррекции жировых грыж нижних век у молодых пациентов.",
      pros: ["Полное отсутствие видимых рубцов", "Короткий период реабилитации", "Минимальная травматичность"],
    },
    "Лазерная блефаропластика": {
      img: IMG + "clinic.jpg",
      body: "Разрезы выполняются лазером DEKA, что снижает кровопотерю и сокращает отёк. Лазер одновременно коагулирует ткани.",
      pros: ["Меньше отёков и синяков", "Стерильность разреза", "Ускоренное заживление"],
    },
  };

  function featureItem(text) {
    var row = document.createElement("div");
    row.className = "oc-feature";
    var ring = document.createElement("span");
    ring.className = "oc-feature__ring";
    ring.setAttribute("aria-hidden", "true");
    ring.innerHTML =
      '<svg width="15" height="10" viewBox="0 0 15 10" fill="none">' +
      '<path d="M1 5.2 L5.2 9 L14 1" stroke="var(--oc-ink)" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    var span = document.createElement("span");
    span.className = "oc-feature__text";
    span.textContent = text;
    row.appendChild(ring);
    row.appendChild(span);
    return row;
  }

  function selectMethod(name) {
    var m = METHODS[name];
    if (!m) return;
    var img = document.getElementById("method-img");
    var title = document.getElementById("method-title");
    var desc = document.getElementById("method-desc");
    var pros = document.getElementById("method-pros");
    if (img) img.src = m.img;
    if (title) title.textContent = name;
    if (desc) desc.textContent = m.body;
    if (pros) {
      pros.innerHTML = "";
      pros.style.display = "flex";
      pros.style.flexDirection = "column";
      pros.style.gap = "20px";
      m.pros.forEach(function (p) { pros.appendChild(featureItem(p)); });
    }
    var tabs = document.querySelectorAll("#method-tabs .oc-seg__btn");
    tabs.forEach(function (btn) {
      btn.setAttribute("aria-selected", btn.getAttribute("data-method") === name ? "true" : "false");
    });
  }

  var tabRow = document.getElementById("method-tabs");
  if (tabRow) {
    tabRow.addEventListener("click", function (e) {
      var btn = e.target.closest(".oc-seg__btn");
      if (btn) selectMethod(btn.getAttribute("data-method"));
    });
    // seed the default-selected tab (Трансконъюктивальная)
    selectMethod("Трансконъюктивальная");
  }

  /* ── 15. FAQ: expand / collapse ── */
  document.querySelectorAll(".oc-acc").forEach(function (acc) {
    var btn = acc.querySelector(".oc-acc__btn");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var open = acc.getAttribute("data-open") === "true";
      acc.setAttribute("data-open", open ? "false" : "true");
      btn.setAttribute("aria-expanded", open ? "false" : "true");
    });
  });

  /* ── 11. Results: draggable before/after wipe ── */
  document.querySelectorAll(".oc-result__media").forEach(function (media) {
    var range = media.querySelector(".oc-result__range");
    var before = media.querySelector(".oc-result__before");
    var divider = media.querySelector(".oc-result__divider");
    var handle = media.querySelector(".oc-result__handle");
    if (!range) return;
    function apply() {
      var pos = Number(range.value);
      if (before) before.style.clipPath = "inset(0 " + (100 - pos) + "% 0 0)";
      if (divider) divider.style.left = pos + "%";
      if (handle) handle.style.left = pos + "%";
    }
    range.addEventListener("input", apply);
    apply();
  });
})();
