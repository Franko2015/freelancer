(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.add("js");
  // Ruta hasta la raíz del sitio ("" en la portada, "../" en las subpáginas).
  var BASE = document.body.getAttribute("data-root") || "";
  var PROJECTS = window.PROJECTS || [];
  var CATS = { web: "Aplicación web", juego: "Juego" };

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function link(text, href, cls) {
    var a = el("a", cls, text);
    a.href = href;
    if (/^https?:/.test(href)) { a.target = "_blank"; a.rel = "noopener"; }
    return a;
  }
  function thumb(p, eager) {
    var t = el("div", "thumb");
    var img = el("img");
    img.src = BASE + p.img; img.alt = p.imgAlt; img.width = 1200; img.height = 750;
    img.loading = eager ? "eager" : "lazy"; img.decoding = "async";
    t.appendChild(img);
    return t;
  }
  function meta(p) {
    var m = el("p", "card-meta");
    m.appendChild(el("span", null, CATS[p.cat]));
    m.appendChild(el("span", "sep", "·"));
    m.appendChild(el("span", null, p.demo ? "Demo en vivo" : "Solo código"));
    return m;
  }
  function tags(list) {
    var ul = el("ul", "tags");
    ul.setAttribute("aria-label", "Tecnologías");
    list.forEach(function (t) { ul.appendChild(el("li", null, t)); });
    return ul;
  }
  function links(p) {
    var l = el("div", "links");
    if (p.demo) l.appendChild(link("Ver demo", p.demo, "btn primary"));
    l.appendChild(link(p.demo ? "Código" : "Ver código", p.repo, "btn"));
    return l;
  }

  /* Portada: tarjetas compactas de los destacados */
  var featured = document.getElementById("featured");
  if (featured) {
    PROJECTS.filter(function (p) { return p.featured; }).forEach(function (p) {
      var c = el("article", "card");
      c.appendChild(thumb(p, false));
      var b = el("div", "card-body");
      b.appendChild(meta(p));
      b.appendChild(el("h3", null, p.title));
      b.appendChild(el("p", "tagline", p.tagline));
      b.appendChild(tags(p.tags.slice(0, 4)));
      var l = links(p);
      l.appendChild(link("Detalles", BASE + "proyectos/index.html#" + p.slug, "btn ghost"));
      b.appendChild(l);
      c.appendChild(b);
      featured.appendChild(c);
    });
    var total = document.getElementById("total-projects");
    if (total) total.textContent = PROJECTS.length;
  }

  /* Página de proyectos: ficha completa + filtros */
  var list = document.getElementById("project-list");
  if (list) {
    PROJECTS.forEach(function (p, i) {
      var c = el("article", "project");
      c.id = p.slug;
      c.dataset.cat = p.cat;
      c.appendChild(thumb(p, i < 2));
      var b = el("div", "card-body");
      b.appendChild(meta(p));
      b.appendChild(el("h2", null, p.title));
      b.appendChild(el("p", "tagline", p.tagline));
      b.appendChild(el("p", "desc", p.desc));
      var ul = el("ul", "points");
      p.points.forEach(function (t) { ul.appendChild(el("li", null, t)); });
      b.appendChild(ul);
      b.appendChild(tags(p.tags));
      b.appendChild(links(p));
      c.appendChild(b);
      list.appendChild(c);
    });

    var chips = document.querySelectorAll(".chip[data-filter]");
    var status = document.getElementById("filter-status");
    chips.forEach(function (ch) {
      var f = ch.dataset.filter;
      var n = f === "all" ? PROJECTS.length : PROJECTS.filter(function (p) { return p.cat === f; }).length;
      ch.querySelector(".count").textContent = "(" + n + ")";
      ch.addEventListener("click", function () {
        chips.forEach(function (o) { o.setAttribute("aria-pressed", String(o === ch)); });
        var shown = 0;
        list.querySelectorAll(".project").forEach(function (a) {
          var on = f === "all" || a.dataset.cat === f;
          a.hidden = !on;
          if (on) shown++;
        });
        if (status) status.textContent = "Mostrando " + shown + (shown === 1 ? " proyecto" : " proyectos");
      });
    });

    // Si se llega con #slug, llevar a esa ficha después de crearla.
    if (location.hash) {
      var target = document.getElementById(location.hash.slice(1));
      if (target) target.scrollIntoView();
    }
  }

  /* Tema claro / oscuro */
  var themeBtn = document.getElementById("theme");
  function applyTheme(t) {
    root.setAttribute("data-theme", t);
    if (themeBtn) themeBtn.setAttribute("aria-label", t === "dark" ? "Cambiar a tema claro" : "Cambiar a tema oscuro");
  }
  applyTheme(root.getAttribute("data-theme") || "light");
  if (themeBtn) themeBtn.addEventListener("click", function () {
    var t = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(t);
    try { localStorage.setItem("theme", t); } catch (e) {}
  });

  /* Menú móvil */
  var menu = document.getElementById("menu");
  var menuBtn = document.getElementById("menu-btn");
  function closeMenu() { menu.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); menuBtn.setAttribute("aria-label", "Abrir menú"); }
  if (menu && menuBtn) {
    menuBtn.addEventListener("click", function () {
      var open = menu.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
    });
    menu.addEventListener("click", function (e) { if (e.target.tagName === "A") closeMenu(); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.classList.contains("open")) { closeMenu(); menuBtn.focus(); }
    });
  }

  /* Aparición suave al hacer scroll */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.06 });
    document.querySelectorAll(".reveal").forEach(function (n) { io.observe(n); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (n) { n.classList.add("in"); });
  }

  /* Foto real si existe (assets/img/foto.jpg); si no, queda el avatar. */
  var photo = document.getElementById("photo");
  if (photo) {
    var test = new Image();
    test.onload = function () { photo.src = test.src; };
    test.src = BASE + "assets/img/foto.jpg";
  }

  /* Copiar datos de contacto */
  var toast = document.getElementById("toast");
  var timer;
  document.querySelectorAll("[data-copy]").forEach(function (b) {
    b.addEventListener("click", function () {
      var txt = b.getAttribute("data-copy");
      var done = function (ok) {
        if (!toast) return;
        toast.textContent = ok ? "Copiado: " + txt : "No se pudo copiar. " + txt;
        toast.classList.add("show");
        clearTimeout(timer);
        timer = setTimeout(function () { toast.classList.remove("show"); }, 2200);
      };
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { done(true); }, function () { done(false); });
      else done(false);
    });
  });

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
