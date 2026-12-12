/* ==========================================================================
   여행 경비 계산기 — prototype logic
   상태는 전부 URL 쿼리에 담긴다. 서버 없음, 외부 요청 없음.
   ========================================================================== */
(function () {
  "use strict";

  var D = window.TRAVEL_DATA;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var won = function (n) { return Math.round(n).toLocaleString("ko-KR"); };

  var el = {
    form: $("#calc"),
    people: $("#people"),
    nights: $("#nights"),
    hotel: $("#hotel-tier"),
    flight: $("#flight"),
    foodStyle: $("#food-style"),
    ticket: $("#ticket"),
    other: $("#other"),
    total: $("#total"),
    per: $("#per"),
    perDay: $("#per-day"),
    bar: $("#bar"),
    legend: $("#legend"),
    insight: $("#insight"),
    hotelLab: $("#hotel-label"),
    cityName: $("#city-name"),
    table: $("#examples"),
    checkin: $("#checkin"),
    copy: $("#copy-link"),
    save: $("#save-image"),
    nightsLabel: $("#nights-label"),
    fill: $("#fill-ref")
  };

  var city = null;
  var state = { people: 2, nights: 3, tier: "4", flight: 0, food: "normal", ticket: 0, other: 0 };

  function findCity(id) {
    for (var i = 0; i < D.cities.length; i++) if (D.cities[i].id === id) return D.cities[i];
    return D.cities[0];
  }

  /* ---------- state <-> url ---------------------------------------------- */
  function readState() {
    var q = new URLSearchParams(location.search);
    var cid = q.get("c") || window.__CITY__ || "tokyo";
    city = findCity(cid);
    state.people = clamp(num(q.get("p"), 2), 1, 8);
    state.nights = clamp(num(q.get("n"), 3), 1, 14);
    state.tier = ["3", "4", "5"].indexOf(q.get("h")) >= 0 ? q.get("h") : "4";
    state.food = ["light", "normal", "foodie"].indexOf(q.get("fd")) >= 0 ? q.get("fd") : "normal";
    state.flight = clamp(num(q.get("f"), city.flight.def), 0, 5000000);
    state.ticket = clamp(num(q.get("t"), city.ticket.def), 0, 5000000);
    state.other = clamp(num(q.get("s"), 0), 0, 5000000);
  }
  function writeState(push) {
    var q = new URLSearchParams();
    q.set("c", city.id);
    q.set("p", state.people);
    q.set("n", state.nights);
    q.set("h", state.tier);
    q.set("f", state.flight);
    q.set("fd", state.food);
    q.set("t", state.ticket);
    if (state.other) q.set("s", state.other);
    var url = location.pathname + "?" + q.toString();
    history.replaceState(null, "", url);
  }
  function num(v, d) { var n = parseInt(v, 10); return isNaN(n) ? d : n; }
  function clamp(n, a, b) { return Math.max(a, Math.min(b, n)); }

  /* ---------- calc -------------------------------------------------------- */
  function calc() {
    var p = state.people;
    var n = state.nights;
    var days = n + 1;
    var rooms = Math.ceil(p / 2);
    var hotel = city.hotel[state.tier];
    var parts = {
      flight: p * state.flight,
      hotel: rooms * n * hotel.def,
      food: p * days * city.food[state.food],
      local: p * days * city.local,
      ticket: p * state.ticket,
      other: p * state.other
    };
    var total = 0;
    for (var k in parts) total += parts[k];
    return { parts: parts, total: total, p: p, n: n, days: days, rooms: rooms, hotel: hotel };
  }

  var LABELS = {
    flight: "항공", hotel: "숙소", food: "식비",
    local: "교통", ticket: "티켓·액티비티", other: "쇼핑·기타"
  };

  function render() {
    var r = calc();

    el.total.innerHTML = won(r.total) + " <small>원</small>";
    el.per.textContent = won(r.total / r.p) + "원";
    el.perDay.textContent = won(r.total / r.p / r.days) + "원";
    el.hotelLab.textContent = r.hotel.label + " · 1박 " + won(r.hotel.def) + "원";
    el.cityName.textContent = city.ko;
    if (el.nightsLabel) el.nightsLabel.textContent = r.n + "박" + r.days + "일";

    /* bars + legend */
    var bar = "";
    var legend = "";
    for (var k in r.parts) {
      var pct = r.total ? (r.parts[k] / r.total) * 100 : 0;
      bar += '<i data-k="' + k + '" style="width:' + pct.toFixed(2) + '%"></i>';
      legend +=
        '<li data-k="' + k + '"><s></s><span>' + LABELS[k] + "</span>" +
        "<b>" + won(r.parts[k]) + "원</b><em>" + Math.round(pct) + "%</em></li>";
    }
    el.bar.innerHTML = bar;
    el.legend.innerHTML = legend;

    /* insight */
    var share = function (k) { return r.total ? r.parts[k] / r.total : 0; };
    var msg = "";
    if (share("hotel") >= 0.42 && state.tier !== "3") {
      var lower = state.tier === "5" ? "4" : "3";
      var save = r.parts.hotel - r.rooms * r.n * city.hotel[lower].def;
      msg = "숙소가 총액의 <b>" + Math.round(share("hotel") * 100) + "%</b>입니다. " +
        city.hotel[lower].label + "으로 한 단계 내리면 <b>" + won(save) + "원</b>이 줄어 1인당 " +
        won(save / r.p) + "원씩 가벼워집니다.";
    } else if (share("flight") >= 0.5) {
      msg = "항공이 총액의 <b>" + Math.round(share("flight") * 100) + "%</b>입니다. " +
        "이 도시는 숙소 등급보다 출발일·공항 선택이 총액을 더 크게 바꿉니다.";
    } else if (share("food") >= 0.2) {
      msg = "식비가 총액의 <b>" + Math.round(share("food") * 100) + "%</b>입니다. " +
        "하루 두 끼를 편의점·로컬 식당으로 바꾸면 1인당 " +
        won((city.food[state.food] - city.food.light) * r.days) + "원 정도 차이가 납니다.";
    } else {
      msg = "1인당 하루 <b>" + won(r.total / r.p / r.days) + "원</b>입니다. " +
        "이 중 숙소 " + Math.round(share("hotel") * 100) + "%, 항공 " + Math.round(share("flight") * 100) + "%.";
    }
    el.insight.innerHTML = msg;

    /* dates for links */
    var today = new Date();
    var ci = new Date(today.getTime() + 21 * 864e5);
    var co = new Date(ci.getTime() + r.n * 864e5);
    el.checkin.textContent = fmt(ci) + " 체크인";
    el.form.dataset.checkin = iso(ci);
    el.form.dataset.checkout = iso(co);

    /* example table */
    var rows = [
      { who: "혼자 · 2박 · 3성", p: 1, n: 2, tier: "3", food: "light" },
      { who: "2인 · 3박 · 4성", p: 2, n: 3, tier: "4", food: "normal" },
      { who: "4인 · 4박 · 5성", p: 4, n: 4, tier: "5", food: "foodie" }
    ];
    var html = "";
    rows.forEach(function (x) {
      var p = x.p, n = x.n, days = n + 1, rooms = Math.ceil(p / 2);
      var t = p * city.flight.def + rooms * n * city.hotel[x.tier].def +
        p * days * city.food[x.food] + p * days * city.local +
        p * city.ticket.def;
      html += "<tr><td>" + x.who + '</td><td class="n">' + won(t) + "</td>" +
        '<td class="n">' + won(t / p) + "</td></tr>";
    });
    el.table.innerHTML = html;
  }

  function fmt(d) { return (d.getMonth() + 1) + "월 " + d.getDate() + "일"; }
  function iso(d) {
    var m = ("0" + (d.getMonth() + 1)).slice(-2);
    var dd = ("0" + d.getDate()).slice(-2);
    return d.getFullYear() + "-" + m + "-" + dd;
  }

  /* ---------- controls ---------------------------------------------------- */
  function bindStepper(btnSel, key, min, max, suffix) {
    $$(btnSel).forEach(function (b) {
      b.addEventListener("click", function () {
        var d = b.dataset.d === "+" ? 1 : -1;
        state[key] = clamp(state[key] + d, min, max);
        syncInputs();
        render();
        writeState();
      });
    });
  }
  function syncInputs() {
    el.people.value = state.people;
    el.nights.value = state.nights;
    el.flight.value = won(state.flight);
    el.ticket.value = won(state.ticket);
    el.other.value = won(state.other);
    $$("#hotel-tier button").forEach(function (b) {
      b.setAttribute("aria-pressed", b.dataset.v === state.tier ? "true" : "false");
    });
    $$("#food-style button").forEach(function (b) {
      b.setAttribute("aria-pressed", b.dataset.v === state.food ? "true" : "false");
    });
  }

  function bindMoney(input, key) {
    input.addEventListener("input", function () {
      var raw = input.value.replace(/[^0-9]/g, "");
      state[key] = clamp(parseInt(raw || "0", 10), 0, 5000000);
      var pos = input.selectionStart === input.value.length;
      input.value = raw ? Number(raw).toLocaleString("ko-KR") : "";
      if (pos) input.setSelectionRange(input.value.length, input.value.length);
      render();
      writeState();
    });
    input.addEventListener("blur", function () {
      input.value = state[key] ? won(state[key]) : "0";
      render();
      writeState();
    });
  }

  /* ---------- share ------------------------------------------------------- */
  function link() { return location.origin + location.pathname + location.search; }

  function copyLink() {
    var text = link();
    var done = function () { flash(el.copy, "복사됨"); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, fallback);
    } else { fallback(); }
    function fallback() {
      var t = document.createElement("textarea");
      t.value = text; document.body.appendChild(t); t.select();
      try { document.execCommand("copy"); done(); } catch (e) { window.prompt("링크를 복사하세요", text); }
      document.body.removeChild(t);
    }
  }
  function flash(btn, msg) {
    var old = btn.textContent;
    btn.textContent = msg;
    setTimeout(function () { btn.textContent = old; }, 1400);
  }

  function saveImage() {
    document.fonts.ready.then(function () {
      drawCard();
    });
  }

  function drawCard() {
    var r = calc();
    var W = 1080, H = 1350;
    var cv = document.createElement("canvas");
    cv.width = W; cv.height = H;
    var g = cv.getContext("2d");
    var MONO = "'JetBrains Mono Web', monospace";
    var SANS = "'Pretendard Web', sans-serif";

    g.fillStyle = "#f7f6f2"; g.fillRect(0, 0, W, H);
    g.fillStyle = "#111110";
    g.font = "500 22px " + MONO;
    g.fillText("MONOGRID / TRIP BUDGET", 80, 104);
    g.fillStyle = "#6d6a61";
    g.font = "400 18px " + MONO;
    g.fillText(D.checked_at + " 기준 · 추정", 80, 136);

    g.fillStyle = "#111110";
    g.font = "600 62px " + SANS;
    g.fillText(city.ko + " " + r.n + "박" + r.days + "일", 80, 240);
    g.fillStyle = "#6d6a61";
    g.font = "400 26px " + SANS;
    g.fillText(r.p + "인 · 숙소 " + r.hotel.label + " · " + roomNote(r), 80, 286);

    g.fillStyle = "#6d6a61";
    g.font = "400 44px " + SANS;
    g.fillText("₩", 78, 448);
    g.fillStyle = "#111110";
    g.font = "500 112px " + MONO;
    g.fillText(won(r.total), 128, 452);

    g.fillStyle = "#35332e";
    g.font = "400 29px " + SANS;
    g.fillText("1인당 " + won(r.total / r.p) + "원 · 1일 " + won(r.total / r.p / r.days) + "원", 80, 512);

    var y = 596, x = 80, bw = W - 160, step = 86;
    for (var k in r.parts) {
      if (!r.parts[k]) continue;
      var pct = r.parts[k] / r.total;
      g.fillStyle = "#e4e1d6"; g.fillRect(x, y, bw, 10);
      g.fillStyle = colorFor(k); g.fillRect(x, y, bw * pct, 10);
      g.fillStyle = "#111110"; g.font = "400 27px " + SANS;
      g.fillText(LABELS[k], x, y + 48);
      g.textAlign = "right";
      g.font = "500 27px " + MONO;
      g.fillText(won(r.parts[k]) + "원", x + bw, y + 48);
      g.textAlign = "left";
      y += step;
    }

    var canon = document.querySelector('link[rel="canonical"]');
    var site = canon ? canon.href.replace(/^https?:\/\//, "").replace(/\/$/, "") : location.host + location.pathname;

    g.fillStyle = "#111110"; g.fillRect(0, H - 180, W, 180);
    g.fillStyle = "#f7f6f2";
    g.font = "500 25px " + MONO;
    g.fillText("내 조건으로 다시 계산", 80, H - 108);
    g.fillStyle = "#a9a69c";
    g.font = "400 21px " + SANS;
    g.fillText(site, 80, H - 66);

    cv.toBlob(function (blob) {
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "trip-budget-" + city.id + "-" + r.n + "n.png";
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    }, "image/png");
  }
  function roomNote(r) {
    return r.rooms === 1 ? "객실 1" : "객실 " + r.rooms;
  }
  function colorFor(k) {
    return { flight: "#111110", hotel: "#d94e28", food: "#8a8578", local: "#b6b0a1", ticket: "#d8d2c4", other: "#e6e1d5" }[k];
  }

  /* ---------- boot -------------------------------------------------------- */
  readState();
  if (el.cityName) el.cityName.textContent = city.ko;
  syncInputs();
  render();

  bindStepper("#people-step button", "people", 1, 8);
  bindStepper("#nights-step button", "nights", 1, 14);
  bindMoney(el.flight, "flight");
  bindMoney(el.ticket, "ticket");
  bindMoney(el.other, "other");

  $$("#hotel-tier button").forEach(function (b) {
    b.addEventListener("click", function () {
      state.tier = b.dataset.v; syncInputs(); render(); writeState();
    });
  });
  $$("#food-style button").forEach(function (b) {
    b.addEventListener("click", function () {
      state.food = b.dataset.v; syncInputs(); render(); writeState();
    });
  });

  if (el.fill) {
    el.fill.addEventListener("click", function () {
      state.flight = city.flight.def;
      state.ticket = city.ticket.def;
      syncInputs(); render(); writeState();
      flash(el.fill, "참고값 적용");
    });
  }
  if (el.copy) el.copy.addEventListener("click", copyLink);
  if (el.save) el.save.addEventListener("click", saveImage);

  /* 제휴 링크 자리: 실제 파라미터가 없으므로 클릭 시 안내만 한다. */
  $$("[data-aff]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      if (a.getAttribute("href") === "#") {
        e.preventDefault();
        flash(a.querySelector("small") || a, "준비 중");
      }
    });
  });
})();
