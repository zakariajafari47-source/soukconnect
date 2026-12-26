import { labels } from "./words.js";
import { cover, icon } from "./art.js";
const $ = (s) => document.querySelector(s),
  main = $("main"),
  modal = $("dialog");
const langs = ["fr", "en", "ar"];
let verificationPending = false;
let lang = localStorage.booksLang || "fr",
  data = {},
  me = null,
  route = "",
  id = "",
  params = {},
  serial = 0,
  toastTimer,
  chatVersion = "",
  returnTo = "",
  lastSeen = 0;
const t = (k) =>
  Object.hasOwn(labels, k) ? labels[k][langs.indexOf(lang)] : k;
const h = (v) =>
  String(v ?? "").replace(/[&<>"']/g, (c) => "&#" + c.charCodeAt(0) + ";");
const date = (s) =>
  s
    ? new Date(s).toLocaleString(lang + "-MA", {
        dateStyle: "medium",
        timeStyle: "short",
      })
    : "—";
const money = (v) =>
  new Intl.NumberFormat(lang + "-MA", { maximumFractionDigits: 2 }).format(v) +
  (lang == "ar" ? " د.م." : " DH");
const url = (p) => new URLSearchParams(p).toString();
const link = (p, l = p, c = "") =>
  `<a class="${c}" href="#${h(p)}">${t(l)}</a>`;
const button = (a, l = a, i = "", extra = "") =>
  `<button type="button" data-act="${a}" data-id="${i}" ${extra}>${t(l)}</button>`;
const field = (k, v = "", type = "text", extra = "", optional = false) =>
  `<label>${t(k)}<input type="${type}" name="${k}" value="${h(v)}" ${extra} ${optional ? "" : "required"}></label>`;
const area = (k, v = "", optional = false) =>
  `<label>${t(k)}<textarea name="${k}" maxlength="2500" ${optional ? "" : "required"}>${h(v)}</textarea></label>`;
const check = (k, val, yes, l) =>
  `<label class="row"><input type="checkbox" name="${k}" value="${h(val)}" ${yes ? "checked" : ""}>${l}</label>`;
const hidden = (k, v) => `<input type="hidden" name="${k}" value="${h(v)}">`;
const select = (k, opts, v, blank = false) =>
  `<label>${t(k)}<select name="${k}">${blank ? '<option value="">—</option>' : ""}${opts.map(([key, label]) => `<option value="${key}" ${String(key) == v ? "selected" : ""}>${h(label)}</option>`).join("")}</select></label>`;
const form = (a, body, l = a, c = "panel") =>
  `<form data-op="${a}" class="${c}" novalidate>${body}<button class="primary">${t(l)}</button></form>`;
const title = (k) => `<h1>${h(t(k))}</h1>`;
const image = (k) =>
  field(
    k,
    "",
    "file",
    'accept="image/jpeg,image/png,image/webp" ' +
      (k == "images" ? "multiple" : ""),
    true,
  ) + '<div class="previews"></div>';
const empty = () => `<p class="empty">${t("empty")}</p>`;
const cats = () => data.categories.map((c) => [c.id, c[lang]]);
const states = () => [0, 1, 2, 3].map((k) => [k, t("c" + k)]);
const tag = (s) => `<span class="tag">${h(t(s))}</span>`;
function say(msg) {
  const el = $("#toast");
  el.textContent = msg;
  el.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => (el.hidden = true), 5000);
}
async function api(a, q = {}, post = false) {
  let body = q instanceof FormData ? q : new URLSearchParams(q);
  if (post) body.set("lang", lang);
  let res = await fetch(
    "/api/" + a + (post ? "" : "?" + url(q)),
    post ? { method: "POST", headers: { "X-CSRFToken": data.csrf }, body } : {},
  );
  let x = await res
    .json()
    .catch(() => ({ error: res.status == 403 ? "denied" : "service" }));
  if (!res.ok)
    throw Object.assign(Error(t(x.error || "service")), { code: x.error });
  return x;
}
function nav(p) {
  if (location.hash == "#" + p) render();
  else location.hash = p;
}
function top() {
  let brand = `<a class="brand" href="#home"><img src="/logo.svg" alt="">Souk<span>Connect</span></a>`;
  const n = (k, ic, count) =>
    `<a aria-label="${t(k)}" class="tool" href="#${k}">${icon(ic)}<b id="${k}">${count || ""}</b></a>`;
  $("header").innerHTML =
    `<div class="wrap row bar">${brand}<nav class="row">${["home", "catalog", "how"].map((k) => link(k, k, route == k ? "current" : "")).join("")}</nav><div class="row tools"><label class="language">${icon("globe")}<select aria-label="${t("language")}" id="lang">${langs.map((k) => `<option ${k == lang ? "selected" : ""} value="${k}">${k == "ar" ? "عربي" : k.toUpperCase()}</option>`).join("")}</select></label>${n("favorites", "heart")}${me ? n("threads", "chat", data.unread) + n("notices", "bell", data.alerts) : ""}<a class="account row" href="#${me ? "profile" : "login"}">${icon("user")}<span>${me ? h(me.name.split(" ")[0]) : t("login")}</span></a><a class="primary row" href="#sell">${icon("plus")}${t("sell")}</a></div></div>${data.announcement ? '<div class="banner">' + h(data.announcement) + "</div>" : ""}`;
  $("footer").innerHTML =
    `<div class="wrap row">${brand}${["about", "contactPage", "privacy", "terms"].map((k) => link(k)).join("")}<span>© SoukConnect Maroc</span></div>`;
}
const like = (b) =>
  `<button class="like ${data.likes.includes(b.id) ? "liked" : ""}" aria-label="${t("favorites")}" aria-pressed="${data.likes.includes(b.id)}" data-act="favorite" data-id="${b.id}">${icon("heart")}</button>`;
function card(b) {
  return `<article><a href="#detail/${b.id}"><div class="art a${b.id % 5}">${cover(b, h)}${b.seller.demo ? tag("demo") : ""}</div><div class="info"><div class="row apart"><strong>${money(b.price)}</strong>${tag(b.state == "available" ? "c" + b.condition : b.state)}</div><h3 dir="auto">${h(b.title)}</h3><p dir="auto">${h(b.author)}</p><small>${icon("pin")}${h(b.seller.city)} · ${date(b.created).split(",")[0]}</small>${route == "catalog" ? tag(cats().find((x) => x[0] == b.category)?.[1]) : ""}</div></a>${like(b)}</article>`;
}
const grid = (books) =>
  books.length
    ? `<div class="grid">${books.map(card).join("")}</div>`
    : empty();
function shelf(k, books, more = false) {
  return books.length
    ? `<section><div class="row apart"><h2>${t(k)}</h2>${more ? link("catalog", t("more") + icon("arrow"), "row") : ""}</div>${grid(books)}</section>`
    : "";
}
function search(q = "") {
  return `<div class="searchbox">${icon("search")}<input autocomplete="off" list="hints" name="q" aria-label="${t("search")}" placeholder="${t("hint")}" maxlength="100" value="${h(q)}"><datalist id="hints"></datalist></div>`;
}
function genres() {
  return `<div class="genres row">${[["", t("all")], ...cats()].map(([i, l]) => link("catalog?category=" + i, h(l), String(i) == (params.category || "") ? "active" : "")).join("")}</div>`;
}
function how() {
  return `<section class="steps"><h2>${t("how")}</h2><div class="row">${["find", "chat", "exchange"].map((k, i) => `<div><b>0${i + 1}</b>${t(k)}</div>`).join("")}</div>${link("sell", "sell", "primary")}</section>`;
}
async function home() {
  let x = await api("catalog", { mode: "home" });
  return `<section class="hero"><div><h1>${t("slogan")}<br><em>${t("end")}</em></h1><p>${t("intro")}</p>${form("search", search(), "search", "finder")}</div></section>${genres()}${shelf("latest", x.books.slice(0, 5), true)}${shelf("featured", x.featured)}${shelf("popular", x.popular)}${shelf("recommended", x.recommended)}${how()}`;
}
async function catalog() {
  const p = params,
    q = { ...p, mode: route },
    x = await api("catalog", q),
    pg = Number(p.page || 0);
  let rec = JSON.parse(localStorage.recent || "[]");
  return (
    title(route) +
    genres() +
    form(
      "search",
      search(p.q) +
        select("category", cats(), p.category, true) +
        field("city", p.city, "text", "", true) +
        select("condition", states(), p.condition, true) +
        field("min", p.min, "number", 'min="0" step=".01"', true) +
        field("max", p.max, "number", 'min="0" step=".01"', true) +
        select(
          "sort",
          [
            ["new", t("latest")],
            ...["asc", "desc", "old"].map((k) => [k, t(k)]),
          ],
          p.sort,
        ),
      "search",
      "filters",
    ) +
    (rec.length
      ? `<p>${t("recent")} · ${rec.map((v) => link("catalog?" + url({ q: v }), h(v))).join(" · ")} ${button("clearRecent", "delete")}</p>`
      : "") +
    `<p>${x.total} · ${t("listings")}</p>` +
    grid(x.books) +
    `<div class="row pager">${pg ? link(route + "?" + url({ ...p, page: pg - 1 }), "prev") : ""}${(pg + 1) * 12 < x.total ? link(route + "?" + url({ ...p, page: pg + 1 }), "next") : ""}</div>`
  );
}
function person(s) {
  return `<a class="row person" href="#seller/${s.id}">${s.photo ? '<img src="/photos/' + s.photo + '" alt="">' : icon("user")}${h(s.name)} · ${h(s.city)} ${s.demo ? tag("demo") : ""}</a>`;
}
const report = (kind, i) =>
  button("report", "report", i, 'data-kind="' + kind + '"');
function reviews(x) {
  return `<section><h2>${t("reviews")} · ★ ${x.rating?.toFixed(1) || "—"}</h2>${x.reviews.map((v) => `<p>★ ${v.stars} · ${h(v.purchase__thread__buyer__first_name)} · ${date(v.created)}<br>${h(v.body)} ${report("review", v.id)}</p>`).join("") || empty()}</section>`;
}
async function detail() {
  const x = await api("detail", { id }),
    b = x.book,
    mine = me?.id == b.seller.id;
  return (
    `<div class="detail"><div><div class="art">${cover(b, h)}</div><div class="previews">${b.images.map((f) => `<button data-act="zoom" data-id="${f}"><img src="/photos/${f}" alt="${t("images")}"></button>`).join("")}</div></div><div>${tag("c" + b.condition)} ${tag(b.state)} ${tag(cats().find((c) => c[0] == b.category)?.[1])}<h1 dir="auto">${h(b.title)}</h1><h3 dir="auto">${h(b.author)}</h3><p>${h(b.description)}</p><small>${h(b.isbn)} · ${date(b.created)}</small><h2>${money(b.price)}</h2>${person(x.seller)}<p>★ ${x.rating?.toFixed(1) || "—"}</p><div class="row">${mine ? (["paused", "available"].includes(b.state) ? link("edit/" + id, "edit", "primary") + button(b.state == "paused" ? "publish" : "pause", undefined, id) + button("delete", "delete", id) : link("threads")) : (b.state == "available" ? button("request", "request", id, 'class="primary"') + button("contact", "contact", id) : "") + like(b) + report("listing", id)}</div>${b.seller.demo ? "<p>" + t("demoInfo") + "</p>" : ""}</div></div>` +
    reviews(x) +
    shelf("similar", x.similar)
  );
}
async function seller() {
  let x = await api("seller", { id }),
    y = await api("catalog", { seller: id, page: params.page || 0 });
  return (
    person(x.seller) +
    report("account", id) +
    reviews(x) +
    shelf("listings", y.books) +
    (y.total > 12 ? link("catalog?seller=" + id, "more") : "")
  );
}
async function editor() {
  let b = route == "edit" ? (await api("detail", { id })).book : { images: [] };
  return (
    title(route) +
    (b.id ? "<p>" + t("editWarn") + "</p>" : "") +
    form(
      "save",
      hidden("id", b.id) +
        field("title", b.title) +
        field("author", b.author) +
        field("isbn", b.isbn, "text", "", true) +
        select("category", cats(), b.category) +
        select("condition", states(), b.condition) +
        field(
          "price",
          b.price,
          "number",
          'step=".01" min=".01" max="999999.99"',
        ) +
        button("assist") +
        area("description", b.description) +
        b.images
          .map((f) =>
            check(
              "remove",
              f,
              false,
              `<img src="/photos/${f}" alt="">${t("delete")}`,
            ),
          )
          .join("") +
        image("images") +
        t("imageError"),
      "save",
      "panel editor",
    )
  );
}
function passwordError(value) {
  const size = Array.from(value).length;
  if (size < 8 || size > 128) return "passwordLength";
  if (!value.trim()) return "passwordBlank";
  if (/^\p{Decimal_Number}+$/u.test(value)) return "passwordNumeric";
  return "";
}
function fieldProblem(f, message, name) {
  const target = f.elements.namedItem(name);
  const box = f.querySelector(".accountError");
  if (!box) {
    say(message);
    return;
  }
  box.textContent = message;
  if (target) {
    target.setAttribute("aria-invalid", "true");
    target.focus();
  }
}
function account() {
  let fields =
    field("name", me?.name) +
    field("city", me?.city) +
    field("phone", me?.phone, "tel", "", true) +
    image("photo");
  const creating = route !== "login";
  const pw =
    field(
      "password",
      "",
      "password",
      creating
        ? 'autocomplete="new-password" aria-describedby="passwordHint"'
        : 'autocomplete="current-password"',
    ) +
    (creating
      ? '<small id="passwordHint">' + t("passwordHint") + "</small>"
      : "") +
    '<div class="row">' +
    button("togglePassword", "showPassword") +
    (creating ? button("generatePassword") : "") +
    "</div>" +
    '<div role="alert" class="accountError"></div>';
  const email = field(
    "email",
    "",
    "email",
    'autocomplete="username" maxlength="150"',
  );
  if (route == "profile")
    return (
      title("profile") +
      `<div class="row">${["mine", "favorites", "threads", "notices", ...(me.admin ? ["board"] : [])].map((k) => link(k)).join("") + button("logout")}</div>` +
      form(
        "profile",
        fields +
          check("clear", 1, false, t("clear")) +
          "<b>" +
          t("mute") +
          '</b><div class="row">' +
          [
            "message",
            "pending",
            "accepted",
            "refused",
            "cancelled",
            "completed",
            "buyer_ok",
            "seller_ok",
            "meeting",
            "meeting_accepted",
            "meeting_refused",
            "review",
            "availability",
            "account",
            "hide",
            "restore",
            "remove",
            "hideReview",
            "restoreReview",
          ]
            .map((k) => check("mute", k, me.muted.includes(k), t(k)))
            .join("") +
          "</div>",
        "save",
      ) +
      form("password", field("current", "", "password") + pw, "change") +
      (me.admin ? "" : form("deactivate", field("current", "", "password")))
    );
  return `<section class="auth">${title(route)}${route === "login" && verificationPending ? "<p role=status>" + t("unverified") + " " + t("mail") + "</p>" : ""}${form(route, { register: fields + email + pw, login: email + pw, recover: email, resend: email, verify: hidden("token", id), reset: hidden("token", id) + pw }[route])}<div class="row">${[
    "register",
    "login",
    "recover",
    "resend",
  ]
    .filter((k) => k != route)
    .map((k) => link(k))
    .join("")}</div></section>`;
}
async function inbox() {
  if (route == "notices") {
    let x = await api("notices");
    return (
      title("notices") +
      button("read", "readAll") +
      (x.notices
        .map(
          (n) =>
            `<div class="line">${tag(n.event)} ${n.thread_id ? link("thread/" + n.thread_id, h(n.detail)) : h(t(n.detail))} · ${date(n.created)} ${n.seen ? "" : button("read", "read", n.id)}</div>`,
        )
        .join("") || empty())
    );
  }
  let x = await api("threads", params);
  return (
    title("threads") +
    form("search", search(params.q), "search", "finder") +
    (x.threads
      .map(
        (v) =>
          `<a class="line" href="#thread/${v.id}">${h(v.other.name)} · ${h(v.title)} ${v.unread ? tag(v.unread) : ""}</a>`,
      )
      .join("") || empty())
  );
}
function chat(x) {
  let p = x.purchase,
    keys = hidden("id", id) + hidden("purchase", p?.id),
    action = (a, l = a, m = "") =>
      button(a, l, id, `data-purchase="${p?.id}" data-meeting="${m}"`);
  let tools = "";
  if (p) {
    tools = tag(p.state) + " " + money(p.price) + " ";
    if (p.state == "pending")
      tools += x.buyer ? action("cancel") : action("accept") + action("refuse");
    if (p.state == "accepted") {
      let ok = x.buyer ? "buyer_ok" : "seller_ok";
      tools += p[ok] ? tag(ok) : action("confirm");
      tools += form(
        "propose",
        keys + field("place") + field("date", "", "datetime-local"),
        "propose",
        "row",
      );
    }
    if (p.state == "completed" && x.buyer && !x.reviewed)
      tools += form(
        "review",
        keys +
          select(
            "stars",
            [5, 4, 3, 2, 1].map((n) => [n, n]),
          ) +
          area("body"),
      );
  }
  let last = x.messages.at(-1)?.id;
  if (
    last &&
    lastSeen != last &&
    x.messages.some((m) => m.sender_id != me.id && !m.seen)
  ) {
    lastSeen = last;
    api("seen", { id, last }, true).catch(() => (lastSeen = 0));
  }
  return `<div class="panel">${tools}${x.meetings.map((m) => `<p>${h(m.place)} · ${date(m.date)} ${tag(m.state)} ${m.proposer_id != me.id && m.state == "pending" && p?.state == "accepted" ? action("agree", "accept", m.id) + action("decline", "refuse", m.id) : ""}</p>`).join("")}<details><summary>${t("history")}</summary>${x.history.map((e) => `<p>#${e.purchase_id} ${t(e.event)} · ${date(e.created)}</p>`).join("")}</details></div><div class="stream">${x.messages.length == 60 ? link("thread/" + id + "?before=" + x.messages[0].id, "prev") : ""}${params.before ? link("thread/" + id, "latest") : ""}${x.messages.map((m) => `<div class="bubble ${m.sender_id == me.id ? "own" : ""}"><p dir="auto">${h(m.body)}</p>${m.photo ? '<img src="/photos/' + m.photo + '" alt="">' : ""}<small>${date(m.created)} ${m.seen ? t("seen") : ""}</small>${m.sender_id != me.id ? report("message", m.id) : ""}</div>`).join("")}</div>`;
}
async function conversation() {
  let x = await api("conversation", { id, ...params });
  chatVersion = JSON.stringify(x);
  return (
    link("threads") +
    "<h2>" +
    link("detail/" + x.listing, h(x.title)) +
    "</h2>" +
    person(x.other) +
    '<div id="chat">' +
    chat(x) +
    "</div>" +
    form("send", hidden("id", id) + area("body", "", true) + image("photo"))
  );
}
async function admin() {
  let x = await api("board", params),
    section = (k, html) =>
      `<details open class="panel"><summary>${t(k)}</summary>${html || empty()}</details>`;
  const cat = (c) =>
    form(
      "category",
      hidden("id", c.id) +
        ["fr", "en", "ar"].map((k) => field(k, c[k])).join("") +
        field("rank", c.rank || 0, "number") +
        (c.id ? button("drop", "delete", c.id) : ""),
      "save",
      "row",
    );
  return (
    title("board") +
    `<div class="stats">${Object.entries(x.stats)
      .map(
        ([k, n]) =>
          `<div>${t(k)} <strong>${n}</strong><meter min="0" max="${Math.max(...Object.values(x.stats), 1)}" value="${n}"></meter></div>`,
      )
      .join("")}</div>` +
    form("search", search(params.q), "search", "finder") +
    section(
      "reports",
      x.reports
        .map(
          (r) =>
            `<div class="line">#${r.id} ${h(["keyword", "repeat"].includes(r.reason) ? t(r.reason) : r.reason)} · ${h(r.content)} ${r.review_id ? button("hideReview", undefined, r.review_id) + button("restoreReview", undefined, r.review_id) : ""}${r.listing_id ? link("detail/" + r.listing_id, "listings") + button("hide", undefined, r.listing_id) : ""}${r.account_id ? button("suspend", undefined, r.account_id) : ""}${form("resolve", hidden("id", r.id) + field("decision"), "resolve", "row")}</div>`,
        )
        .join(""),
    ) +
    section(
      "reviews",
      x.hiddenReviews
        .map(
          (v) =>
            '<div class="line">' +
            h(v.body) +
            button("restoreReview", undefined, v.id) +
            "</div>",
        )
        .join(""),
    ) +
    section(
      "users",
      x.users
        .map(
          (u) =>
            `<div class="line">#${u.id} ${h(u.first_name)} · ${h(u.profile__city)} · ${date(u.last_login)} · ${t("audit")} ${u.activity} ${u.is_superuser ? "" : button(u.is_active ? "suspend" : "activate", undefined, u.id)}</div>`,
        )
        .join(""),
    ) +
    section(
      "listings",
      x.listings
        .map(
          (v) =>
            `<div class="line">#${v.id} ${h(v.title)} ${tag(v.state)} ${button(v.hidden ? "restore" : "hide", undefined, v.id)} ${button("remove", undefined, v.id)}</div>`,
        )
        .join(""),
    ) +
    section("category", data.categories.map(cat).join("") + cat({})) +
    section(
      "settings",
      form(
        "settings",
        field("keywords", x.keywords, "text", "", true) +
          field("announcement", data.announcement, "text", "", true) +
          check("publishing", 1, x.publishing, t("publishing")),
        "save",
      ),
    ) +
    section(
      "backup",
      button("backup") +
        "<p>" +
        t("offline") +
        "</p>" +
        x.backups
          .map(
            (v) =>
              `<form method="post" action="/backup/${v}">${hidden("csrfmiddlewaretoken", data.csrf)}${v} <button>${t("download")}</button></form>`,
          )
          .join(""),
    ) +
    section(
      "audit",
      x.audit
        .map(
          (v) =>
            `<p>${date(v.created)} #${v.actor_id} ${h(t(v.action))} · ${h(v.target)}</p>`,
        )
        .join(""),
    )
  );
}
async function render() {
  let seq = ++serial;
  lastSeen = 0;
  let [path, q] = location.hash.slice(1).split("?");
  [route, id] = path.split("/");
  route = route || "home";
  if (id && !/^[a-zA-Z0-9:_-]+$/.test(id)) route = "missing";
  params = Object.fromEntries(new URLSearchParams(q));
  document.documentElement.lang = lang;
  document.documentElement.dir = lang == "ar" ? "rtl" : "ltr";
  main.innerHTML = '<div class="skeleton"></div>';
  modal.close();
  try {
    data = await api("init");
    me = data.me;
    if (
      !me &&
      [
        "sell",
        "edit",
        "mine",
        "favorites",
        "profile",
        "thread",
        "threads",
        "notices",
        "board",
      ].includes(route)
    ) {
      returnTo = location.hash.slice(1);
      nav("login");
      return;
    }
    top();
    let pages = {
      home,
      catalog,
      mine: catalog,
      favorites: catalog,
      detail,
      seller,
      how,
      sell: editor,
      edit: editor,
      threads: inbox,
      notices: inbox,
      thread: conversation,
      board: admin,
    };
    let html = Object.hasOwn(pages, route)
      ? await pages[route]()
      : [
            "profile",
            "register",
            "login",
            "reset",
            "verify",
            "recover",
            "resend",
          ].includes(route)
        ? account()
        : ["terms", "privacy", "about", "contactPage"].includes(route)
          ? title(route) +
            "<p>" +
            t(route.replace("Page", "") + "Text") +
            "</p>"
          : title("missing");
    if (seq != serial) return;
    main.innerHTML = html;
    document.title =
      "SoukConnect · " +
      (route == "home"
        ? "Books"
        : t(
            route == "thread"
              ? "threads"
              : route == "detail"
                ? "catalog"
                : route,
          ));
    window.scrollTo(0, 0);
  } catch (e) {
    main.innerHTML = title("missing") + link("home");
    say(e.message);
  }
}
async function act(a, d) {
  if (
    [
      "confirm",
      "delete",
      "remove",
      "deactivate",
      "drop",
      "suspend",
      "pause",
      "hide",
      "request",
    ].includes(a) &&
    !confirm(t("sure"))
  )
    return;
  let res = await api(a, d, true);
  let read = (k) => (d instanceof FormData ? d.get(k) : d[k]);
  if (a == "favorite") {
    let i = Number(read("id"));
    data.likes = data.likes.includes(i)
      ? data.likes.filter((n) => n != i)
      : [...data.likes, i];
    document.querySelectorAll(".like").forEach((el) => {
      if (el.dataset.id == i) {
        el.classList.toggle("liked", data.likes.includes(i));
        el.setAttribute("aria-pressed", data.likes.includes(i));
      }
    });
    if (route == "favorites") render();
    return;
  }
  modal.close();
  if (a === "register") verificationPending = res.verify;
  if (["verify", "login"].includes(a)) verificationPending = false;
  say(["recover", "resend"].includes(a) || res.verify ? t("mail") : t("done"));
  if (a == "login") {
    nav(returnTo || "home");
    returnTo = "";
    return;
  }
  if (["register", "recover", "verify", "reset", "resend"].includes(a))
    return nav("login");
  if (["logout", "deactivate"].includes(a)) {
    localStorage.removeItem("recent");
    return nav("home");
  }
  if (["request", "contact"].includes(a)) return nav("thread/" + res.id);
  if (a == "save") return nav("detail/" + res.id);
  if (a == "delete") return nav("mine");
  if (a == "send") {
    document.querySelector("[data-op=send]").reset();
    document.querySelector("[data-op=send] .previews").innerHTML = "";
    await refresh();
    return;
  }
  if (a != "report") {
    let y = scrollY;
    await render();
    scrollTo(0, y);
  }
}
function show(html) {
  modal.innerHTML = button("close") + html;
  modal.showModal();
}
function assist(f) {
  let name = f.elements.title.value,
    author = f.elements.author.value;
  if (!name || !author) return say(t("invalid"));
  let i = [
    /roman|novel|رواية/i,
    /enfant|prince|child|طفل/i,
    /habits|essai|فكر/i,
    /phys|cosmos|science|علم/i,
    /manga|tome|naruto|مانغا/i,
    /gramma|math|exam|نحو/i,
  ].findIndex((re) => re.test(name));
  let cat = data.categories.find(
    (c) =>
      c.fr ==
      ["Romans", "Jeunesse", "Essais", "Sciences", "BD & Manga", "Études"][i],
  );
  if (cat) f.elements.category.value = cat.id;
  else say(t("noCategory"));
  if (!f.elements.description.value)
    f.elements.description.value =
      t("draft") +
      " — " +
      name +
      " · " +
      author +
      ". " +
      t("condition") +
      " — " +
      t("c" + f.elements.condition.value) +
      ". " +
      me.city +
      ".";
}
document.addEventListener("click", async (e) => {
  let b = e.target.closest("[data-act]");
  if (!b) return;
  let { act: a, ...d } = b.dataset;
  if (a === "togglePassword" || a === "generatePassword") {
    const f = b.form,
      input = f.elements.namedItem("password");
    if (a === "generatePassword") {
      const alphabet =
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
      input.value = Array.from(
        crypto.getRandomValues(new Uint8Array(22)),
        (v) => alphabet[v % 64],
      ).join("");
      input.dispatchEvent(new Event("input", { bubbles: true }));
      f.querySelector("#passwordHint").textContent = t("savePassword");
    } else {
      const show = input.type === "password";
      input.type = show ? "text" : "password";
      b.textContent = t(show ? "hidePassword" : "showPassword");
    }
    input.focus();
    return;
  }
  if (a == "close") return modal.close();
  if (a == "clearRecent") {
    localStorage.removeItem("recent");
    return render();
  }
  if (a == "zoom") return show('<img src="/photos/' + d.id + '" alt="">');
  if (a == "assist") return assist(b.form);
  if (!me) {
    returnTo = location.hash.slice(1);
    nav("login");
    return;
  }
  if (a == "report")
    return show(
      form(
        "report",
        hidden("kind", d.kind) + hidden("id", d.id) + area("reason"),
      ),
    );
  b.disabled = true;
  try {
    await act(a, d);
  } catch (err) {
    say(err.message);
  } finally {
    b.disabled = false;
  }
});
document.addEventListener("submit", async (e) => {
  let f = e.target,
    a = f.dataset.op;
  if (!a) return;
  e.preventDefault();
  if (!f.checkValidity()) {
    const bad = f.querySelector(":invalid");
    bad?.focus();
    fieldProblem(
      f,
      bad.validity.valueMissing
        ? t("requiredField") + " · " + t(bad.name)
        : t(bad.type === "email" ? "emailInvalid" : "invalid"),
      bad.name,
    );
    return;
  }
  if (["register", "reset", "password"].includes(a)) {
    const error = passwordError(f.elements.namedItem("password").value);
    if (error) return fieldProblem(f, t(error), "password");
  }
  let d = new FormData(f);
  for (let [k, v] of d) if (v instanceof File && !v.name) d.delete(k);
  if (a == "search") {
    let s = d.get("q").trim();
    if (s && route != "threads" && route != "board")
      localStorage.recent = JSON.stringify(
        [...new Set([s, ...JSON.parse(localStorage.recent || "[]")])].slice(
          0,
          4,
        ),
      );
    return nav(
      (["threads", "board", "mine", "favorites"].includes(route)
        ? route
        : "catalog") +
        "?" +
        url(Object.fromEntries(d)),
    );
  }
  if (a == "propose") d.set("date", new Date(d.get("date")).toISOString());
  let b = e.submitter;
  b.disabled = true;
  try {
    await act(a, d);
  } catch (err) {
    if (modal.open) modal.close();
    const key =
      err.code?.startsWith("password") || err.code === "weak"
        ? "password"
        : {
            duplicate: "email",
            emailInvalid: "email",
            phoneInvalid: "phone",
            imageError: "photo",
          }[err.code];
    fieldProblem(f, err.message, key);
  } finally {
    b.disabled = false;
  }
});
document.addEventListener("change", (e) => {
  let el = e.target;
  if (el.id == "lang") {
    lang = localStorage.booksLang = el.value;
    render();
  }
  if (el.type == "file") {
    let p = el.closest("label").nextElementSibling;
    p.replaceChildren();
    for (let f of Array.from(el.files).slice(0, 6)) {
      if (
        f.size > 5242880 ||
        !["image/jpeg", "image/png", "image/webp"].includes(f.type)
      ) {
        say(t("imageError"));
        el.value = "";
        return;
      }
      let im = new Image();
      im.src = URL.createObjectURL(f);
      im.onload = () => URL.revokeObjectURL(im.src);
      p.append(im);
    }
  }
});
let timer;
document.addEventListener("input", (e) => {
  const f = e.target.form;
  if (f?.querySelector(".accountError")) {
    f.querySelector(".accountError").textContent = "";
    f.querySelectorAll("[aria-invalid]").forEach((el) =>
      el.removeAttribute("aria-invalid"),
    );
    if (e.target.name === "password" && f.querySelector("#passwordHint"))
      f.querySelector("#passwordHint").textContent = t("passwordHint");
  }
  if (e.target.name != "q" || !$("#hints") || route == "threads") return;
  clearTimeout(timer);
  timer = setTimeout(async () => {
    let q = e.target.value;
    if (q.length < 2) return;
    try {
      let x = await api("catalog", { q });
      if ($("#hints"))
        $("#hints").innerHTML = x.books
          .slice(0, 5)
          .map((b) => '<option value="' + h(b.title) + '">')
          .join("");
    } catch {}
  }, 350);
});
async function refresh() {
  if (!me || document.hidden) return;
  let seq = serial,
    d = await api("counts");
  if (seq != serial) return;
  if (!d.me || me.id !== d.me.id) return render();
  for (let [key, value] of [
    ["threads", d.unread],
    ["notices", d.alerts],
  ])
    if ($("#" + key)) $("#" + key).textContent = value || "";
  if (route == "thread" && $("#chat") && !params.before) {
    let x = await api("conversation", { id }),
      version = JSON.stringify(x);
    if (
      seq == serial &&
      version != chatVersion &&
      !$("#chat").contains(document.activeElement) &&
      ![
        ...$("#chat").querySelectorAll("textarea,input:not([type=hidden])"),
      ].some((el) => el.value)
    ) {
      chatVersion = version;
      $("#chat").innerHTML = chat(x);
    }
  }
}
setInterval(() => refresh().catch(() => {}), 6000);
window.addEventListener("hashchange", render);
render();
