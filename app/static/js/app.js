/* Student Management System — progressive enhancement only.
   Every action also works without JavaScript. */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ------------------------------------------------------------ confirmations */
  document.addEventListener("submit", function (event) {
    var form = event.target;
    var message = form.getAttribute("data-confirm");
    if (message && !window.confirm(message)) {
      event.preventDefault();
    }
  });

  /* ------------------------------------------------------------ flash messages */
  document.addEventListener("click", function (event) {
    var close = event.target.closest(".flash-close");
    if (close) {
      close.parentElement.remove();
    }
  });

  window.setTimeout(function () {
    document.querySelectorAll(".flash").forEach(function (flash) {
      flash.classList.add("flash-out");
      window.setTimeout(function () { flash.remove(); }, 400);
    });
  }, 5200);

  /* ------------------------------------------------------------ filters */
  document.querySelectorAll(".filters select").forEach(function (select) {
    select.addEventListener("change", function () {
      var form = select.closest("form");
      if (form && form.requestSubmit) { form.requestSubmit(); }
    });
  });

  /* ------------------------------------------------------------ theme switch */
  var root = document.documentElement;
  var toggle = document.getElementById("theme-toggle");
  var themeColorMeta = document.getElementById("theme-color-meta");

  function syncToggle() {
    var isDark = root.dataset.theme === "dark";
    if (themeColorMeta) { themeColorMeta.setAttribute("content", isDark ? "#140c08" : "#f6efe6"); }
    if (!toggle) { return; }
    toggle.setAttribute("aria-pressed", String(isDark));
    toggle.setAttribute("title", isDark ? "Switch to light theme" : "Switch to dark theme");
  }

  if (toggle) {
    syncToggle();
    toggle.addEventListener("click", function () {
      var next = root.dataset.theme === "dark" ? "light" : "dark";
      if (next === "dark") { root.dataset.theme = "dark"; } else { delete root.dataset.theme; }
      try { localStorage.setItem("sms-theme", next); } catch (error) { /* ignore */ }
      syncToggle();
    });
  }

  /* ------------------------------------------------------------ animated counters */
  var counters = document.querySelectorAll("[data-count]");
  if (!reduceMotion && "requestAnimationFrame" in window) {
    counters.forEach(function (node) {
      var target = parseFloat(node.getAttribute("data-count"));
      var decimals = parseInt(node.getAttribute("data-decimals") || "0", 10);
      if (!isFinite(target)) { return; }
      var duration = 850;
      var start = null;
      node.textContent = (0).toFixed(decimals);
      function frame(time) {
        if (start === null) { start = time; }
        var progress = Math.min(1, (time - start) / duration);
        var eased = 1 - Math.pow(1 - progress, 3);
        node.textContent = (target * eased).toFixed(decimals);
        if (progress < 1) { window.requestAnimationFrame(frame); }
      }
      window.requestAnimationFrame(frame);
    });
  }

  /* ------------------------------------------------------------ dialogs */
  document.querySelectorAll("[data-dialog-open]").forEach(function (trigger) {
    trigger.addEventListener("click", function (event) {
      var dialog = document.getElementById(trigger.getAttribute("data-dialog-open"));
      if (!dialog || typeof dialog.showModal !== "function") { return; }
      event.preventDefault();
      dialog.showModal();
      var firstField = dialog.querySelector("select, input:not([type=hidden])");
      if (firstField) { window.setTimeout(function () { firstField.focus(); }, 60); }
    });
  });

  document.querySelectorAll("[data-dialog-close]").forEach(function (button) {
    button.addEventListener("click", function () {
      var dialog = button.closest("dialog");
      if (dialog) { dialog.close(); }
    });
  });

  document.querySelectorAll("dialog").forEach(function (dialog) {
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) { dialog.close(); }
    });
  });

  var typeSelect = document.getElementById("quick-type");
  var weightNote = document.getElementById("weight-note");
  if (typeSelect && weightNote) {
    typeSelect.addEventListener("change", function () {
      var option = typeSelect.options[typeSelect.selectedIndex];
      if (option && option.dataset.weight) {
        weightNote.textContent = option.dataset.label + " counts for " + option.dataset.weight +
          "% of the course mark (weights re-normalised when a component is missing).";
      }
    });
  }

  /* ------------------------------------------------------------ route progress */
  document.addEventListener("click", function (event) {
    if (event.defaultPrevented) { return; }
    var link = event.target.closest("a");
    if (!link) { return; }
    var href = link.getAttribute("href");
    if (!href || href.charAt(0) === "#" || link.target === "_blank" ||
        link.hasAttribute("download") || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) {
      return;
    }
    if (link.origin !== window.location.origin) { return; }
    document.body.classList.add("route-loading");
  });
  window.addEventListener("pageshow", function () {
    document.body.classList.remove("route-loading");
  });

  /* ------------------------------------------------------------ instant search */
  var searchInput = document.getElementById("global-search-input");
  var searchPop = document.getElementById("search-pop");
  var searchForm = searchInput ? searchInput.closest("form") : null;
  var searchTimer = null;
  var searchRequest = null;
  var popIndex = -1;

  function clearNode(node) { while (node.firstChild) { node.removeChild(node.firstChild); } }

  function popGroup(label) {
    var element = document.createElement("div");
    element.className = "pop-group";
    element.textContent = label;
    return element;
  }

  function popItem(kind, title, subtitle, href) {
    var link = document.createElement("a");
    link.className = "pop-item";
    link.href = href;

    var avatar = document.createElement("span");
    avatar.className = "pop-avatar" + (kind === "course" ? " is-course" : "");
    avatar.textContent = kind === "course" ? "CS" : title.replace(/[^A-Za-z]/g, "").slice(0, 2).toUpperCase();

    var body = document.createElement("span");
    body.className = "pop-body";
    var strong = document.createElement("strong");
    strong.textContent = title;
    var small = document.createElement("small");
    small.textContent = subtitle;
    body.appendChild(strong);
    body.appendChild(small);

    link.appendChild(avatar);
    link.appendChild(body);
    return link;
  }

  function hideSearchPop() {
    if (searchPop) { searchPop.hidden = true; }
    popIndex = -1;
  }

  function renderSearchPop(data) {
    if (!searchPop) { return; }
    clearNode(searchPop);
    var total = (data.students || []).length + (data.courses || []).length;
    if (!total) {
      var empty = document.createElement("div");
      empty.className = "pop-empty";
      empty.textContent = "No student or course matches “" + (data.query || "") + "”.";
      searchPop.appendChild(empty);
      searchPop.hidden = false;
      return;
    }
    if (data.students && data.students.length) {
      searchPop.appendChild(popGroup("Students"));
      data.students.forEach(function (student) {
        searchPop.appendChild(popItem("student", student.name, student.number + " · " + student.program, student.url));
      });
    }
    if (data.courses && data.courses.length) {
      searchPop.appendChild(popGroup("Courses"));
      data.courses.forEach(function (course) {
        searchPop.appendChild(popItem("course", course.code + " — " + course.title, "Semester " + course.semester + " · " + course.teacher, course.url));
      });
    }
    var foot = document.createElement("div");
    foot.className = "pop-foot";
    var hint = document.createElement("span");
    hint.textContent = "↑ ↓ to navigate · Enter to open";
    var all = document.createElement("a");
    all.className = "link";
    all.href = (searchForm ? searchForm.getAttribute("action") : "/search") + "?q=" + encodeURIComponent(data.query || "");
    all.textContent = "All results";
    foot.appendChild(hint);
    foot.appendChild(all);
    searchPop.appendChild(foot);
    searchPop.hidden = false;
    popIndex = -1;
  }

  function runSearch(query) {
    if (searchRequest) { searchRequest.abort(); }
    searchRequest = new AbortController();
    fetch("/api/search?q=" + encodeURIComponent(query), { signal: searchRequest.signal })
      .then(function (response) { return response.ok ? response.json() : null; })
      .then(function (data) {
        if (data && searchInput.value.trim() === query) { renderSearchPop(data); }
      })
      .catch(function () { /* offline or aborted: keep the form usable */ });
  }

  if (searchInput && searchPop) {
    searchInput.addEventListener("input", function () {
      var query = searchInput.value.trim();
      window.clearTimeout(searchTimer);
      if (query.length < 2) { hideSearchPop(); return; }
      searchTimer = window.setTimeout(function () { runSearch(query); }, 190);
    });

    searchInput.addEventListener("keydown", function (event) {
      var items = searchPop.querySelectorAll(".pop-item");
      if (event.key === "ArrowDown" && items.length) {
        event.preventDefault();
        popIndex = (popIndex + 1) % items.length;
      } else if (event.key === "ArrowUp" && items.length) {
        event.preventDefault();
        popIndex = (popIndex - 1 + items.length) % items.length;
      } else if (event.key === "Enter" && popIndex >= 0 && items[popIndex]) {
        event.preventDefault();
        window.location.href = items[popIndex].href;
        return;
      } else if (event.key === "Escape") {
        hideSearchPop();
        return;
      } else {
        return;
      }
      items.forEach(function (item, index) {
        item.classList.toggle("is-active", index === popIndex);
      });
      if (items[popIndex]) { items[popIndex].scrollIntoView({ block: "nearest" }); }
    });

    document.addEventListener("click", function (event) {
      if (!event.target.closest(".search-wrap")) { hideSearchPop(); }
    });
  }

  /* ------------------------------------------------------------ command palette */
  var palette = document.getElementById("command-palette");
  var paletteInput = document.getElementById("palette-input");
  var paletteList = document.getElementById("palette-list");
  var paletteTrigger = document.getElementById("palette-trigger");
  var paletteData = document.getElementById("palette-data");
  var commands = [];
  var paletteIndex = 0;
  var paletteToken = 0;

  try {
    commands = JSON.parse(paletteData ? paletteData.textContent : "[]") || [];
  } catch (error) {
    commands = [];
  }

  var ICONS = {
    home: "M4 13h6V4H4v9Zm0 7h6v-5H4v5Zm10 0h6v-9h-6v9Zm0-16v5h6V4h-6Z",
    users: "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm-7 8a7 7 0 0 1 14 0H5Z",
    book: "M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3V4Zm3 2v11h9V7a1 1 0 0 0-1-1H8Z",
    award: "M5 3h14v18l-7-4-7 4V3Zm4 5h6v2H9V8Zm0 4h6v2H9v-2Z",
    search: "M10 4a6 6 0 1 0 3.7 10.7l4.3 4.3 1.4-1.4-4.3-4.3A6 6 0 0 0 10 4Zm0 2a4 4 0 1 1 0 8 4 4 0 0 1 0-8Z",
    "user-plus": "M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm-6 9a6 6 0 0 1 12 0H3Zm15-9v3h3v2h-3v3h-2v-3h-3v-2h3v-3h2Z",
    plus: "M11 5h2v6h6v2h-6v6h-2v-6H5v-2h6V5Z",
    "book-plus": "M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3V4Zm3 2v11h9V7a1 1 0 0 0-1-1H8Zm2 3h2v2h2v2h-2v2h-2v-2H8v-2h2V9Z",
    code: "M9.4 16.6 4.8 12l4.6-4.6L8 6l-6 6 6 6 1.4-1.4Zm5.2 0 4.6-4.6-4.6-4.6L16 6l6 6-6 6-1.4-1.4Z"
  };

  function paletteItem(command, group) {
    var link = document.createElement("a");
    link.className = "palette-item";
    link.href = command.href;
    link.dataset.group = group || "";

    var icon = document.createElement("span");
    icon.className = "palette-icon";
    icon.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + (ICONS[command.icon] || ICONS.plus) + '"></path></svg>';

    var copy = document.createElement("span");
    copy.className = "palette-copy";
    var title = document.createElement("strong");
    title.textContent = command.label;
    var hint = document.createElement("small");
    hint.textContent = command.hint || "";
    copy.appendChild(title);
    copy.appendChild(hint);

    var enter = document.createElement("span");
    enter.className = "enter";
    enter.textContent = "↵";

    link.appendChild(icon);
    link.appendChild(copy);
    link.appendChild(enter);
    return link;
  }

  function paletteGroup(label) {
    var element = document.createElement("div");
    element.className = "palette-group";
    element.textContent = label;
    return element;
  }

  function paletteNodes() {
    return Array.prototype.slice.call(paletteList.querySelectorAll(".palette-item"));
  }

  function setPaletteActive(index) {
    var items = paletteNodes();
    paletteIndex = index;
    items.forEach(function (item, position) {
      item.classList.toggle("is-active", position === index);
    });
    if (items[index]) { items[index].scrollIntoView({ block: "nearest" }); }
  }

  function baseCommands(query) {
    var needle = query.toLowerCase();
    return commands.filter(function (command) {
      if (!needle) { return true; }
      return (command.label + " " + (command.hint || "") + " " + (command.keywords || ""))
        .toLowerCase().indexOf(needle) !== -1;
    });
  }

  function renderPalette(query) {
    if (!paletteList) { return; }
    clearNode(paletteList);
    var filtered = baseCommands(query);
    if (filtered.length) {
      paletteList.appendChild(paletteGroup("Quick actions"));
      filtered.forEach(function (command) { paletteList.appendChild(paletteItem(command)); });
    }
    if (!filtered.length && query.length < 2) {
      var empty = document.createElement("div");
      empty.className = "pop-empty";
      empty.textContent = "No command matches your search.";
      paletteList.appendChild(empty);
    }
    setPaletteActive(0);
  }

  function paletteSearch(query) {
    var token = ++paletteToken;
    fetch("/api/search?q=" + encodeURIComponent(query))
      .then(function (response) { return response.ok ? response.json() : null; })
      .then(function (data) {
        if (!data || token !== paletteToken || !paletteInput || paletteInput.value.trim() !== query) { return; }
        var total = (data.students || []).length + (data.courses || []).length;
        if (!total) { return; }
        if (data.students && data.students.length) {
          paletteList.appendChild(paletteGroup("Students"));
          data.students.forEach(function (student) {
            paletteList.appendChild(paletteItem({
              label: student.name,
              hint: student.number + " · " + student.program,
              href: student.url,
              icon: "users"
            }, "students"));
          });
        }
        if (data.courses && data.courses.length) {
          paletteList.appendChild(paletteGroup("Courses"));
          data.courses.forEach(function (course) {
            paletteList.appendChild(paletteItem({
              label: course.code + " — " + course.title,
              hint: "Semester " + course.semester + " · " + course.teacher,
              href: course.url,
              icon: "book"
            }, "courses"));
          });
        }
        setPaletteActive(0);
      })
      .catch(function () { /* keep the palette usable offline */ });
  }

  function openPalette() {
    if (!palette || typeof palette.showModal !== "function") { return; }
    if (palette.open) { palette.close(); return; }
    palette.showModal();
    if (paletteInput) {
      paletteInput.value = "";
      paletteInput.focus();
    }
    renderPalette("");
  }

  if (palette && paletteInput && paletteList) {
    if (paletteTrigger) { paletteTrigger.addEventListener("click", openPalette); }

    paletteInput.addEventListener("input", function () {
      var query = paletteInput.value.trim();
      renderPalette(query);
      if (query.length >= 2) {
        window.clearTimeout(searchTimer);
        searchTimer = window.setTimeout(function () { paletteSearch(query); }, 180);
      }
    });

    paletteInput.addEventListener("keydown", function (event) {
      var items = paletteNodes();
      if (event.key === "ArrowDown" && items.length) {
        event.preventDefault();
        setPaletteActive((paletteIndex + 1) % items.length);
      } else if (event.key === "ArrowUp" && items.length) {
        event.preventDefault();
        setPaletteActive((paletteIndex - 1 + items.length) % items.length);
      } else if (event.key === "Enter") {
        if (items[paletteIndex]) {
          event.preventDefault();
          window.location.href = items[paletteIndex].href;
        }
      }
    });

    palette.addEventListener("close", function () {
      paletteToken++;
      paletteIndex = 0;
    });
  }

  /* ------------------------------------------------------------ shortcuts panel */
  var shortcutsDialog = document.getElementById("shortcuts-dialog");
  var shortcutsTrigger = document.getElementById("shortcuts-trigger");

  function openShortcuts() {
    if (shortcutsDialog && typeof shortcutsDialog.showModal === "function" && !shortcutsDialog.open) {
      shortcutsDialog.showModal();
    }
  }

  if (shortcutsTrigger) { shortcutsTrigger.addEventListener("click", openShortcuts); }

  document.addEventListener("keydown", function (event) {
    var typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);

    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      openPalette();
      return;
    }
    if (event.key === "?" && !typing && !event.ctrlKey && !event.metaKey) {
      event.preventDefault();
      openShortcuts();
      return;
    }
    if (event.key === "/" && !typing && searchInput) {
      event.preventDefault();
      searchInput.focus();
      searchInput.select();
    }
    if (event.key === "Escape" && document.activeElement === searchInput && searchInput.value !== "") {
      searchInput.value = "";
      hideSearchPop();
    }
  });

  /* ------------------------------------------------------------ offline shell */
  if ("serviceWorker" in navigator && /^https?:$/.test(window.location.protocol)) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/static/sw.js", { scope: "/" }).catch(function () {
        /* offline support is optional: keep the app fully usable */
      });
    });
  }
})();
