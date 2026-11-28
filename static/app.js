// Hopnato datová dílna — klient. Vše přes /api, žádná data v HTML.
const $ = s => document.querySelector(s);
const state = { table: null, page: 1, size: 100, q: "", sort: null, dir: "asc", pages: 1, timer: null };

const fmt = v => v === null || v === undefined || v === "" ? "—" : String(v);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

async function api(path) {
  const r = await fetch(path, { headers: { "Accept": "application/json" } });
  if (!r.ok) throw new Error(`${r.status} ${r.statusText}`);
  return r.json();
}

function pill(text, kind = "mut") { return `<span class="pill ${kind}">${esc(text)}</span>`; }

async function loadHealth() {
  try {
    const h = await api("/api/health");
    const c = h.counts, f = h.freshness;
    const items = [
      ["Produkty", c.produkt, "katalog"],
      ["Objednávky", c.objednavka, "celá historie"],
      ["Položky", c.polozka, "řádků objednávek"],
      ["Kontrola webu", c.web_check, "URL"],
      ["Snímky skladu", c.sklad_snapshot, f.snapshot_date || ""],
      ["Staženo", (f.built_at || "").slice(0, 16).replace("T", " "), "UTC"],
    ];
    $("#kpis").innerHTML = items.map(([l, v, h2]) =>
      `<div class="kpi"><div class="label">${l}</div><div class="val">${fmt(v)}</div><div class="hint">${esc(h2)}</div></div>`).join("");
    $("#sub").textContent = `Data z databáze ${f.db_path}, poslední ingest ${f.built_at || "?"} UTC.`;
    $("#fresh").textContent = f.db_mtime ? `DB ${f.db_mtime.slice(0, 16).replace("T", " ")} UTC` : "DB nenalezena";
    $("#fresh").className = "pill " + (f.db_mtime ? "ok" : "warn");
  } catch (e) {
    $("#sub").textContent = "Data nejsou dostupná: " + e.message;
    $("#fresh").textContent = "chyba";
    $("#fresh").className = "pill fail";
  }
}

async function loadChecks() {
  const { checks } = await api("/api/checks");
  const warn = checks.filter(c => c.status !== "ok").length;
  $("#checks-hint").textContent = `${checks.length - warn} v pořádku · ${warn} k dořešení`;
  $("#checks thead").innerHTML = "<tr><th>kontrola</th><th class='r'>hodnota</th><th class='r'>čekáno</th><th>stav</th><th>co to znamená</th></tr>";
  $("#checks tbody").innerHTML = checks.map(c =>
    `<tr><td>${esc(c.check_name)}</td><td class="r">${fmt(c.value)}</td><td class="r">${fmt(c.expected)}</td>` +
    `<td>${pill(c.status, c.status === "ok" ? "ok" : "warn")}</td><td>${esc(c.note || "")}</td></tr>`).join("");
}

async function loadMeta() {
  const m = await api("/api/meta");
  $("#tabs").innerHTML = m.tables.map((t, i) =>
    `<button class="tab${i === 0 ? " on" : ""}" data-t="${t.name}">${esc(t.title)}</button>`).join("");
  document.querySelectorAll(".tab").forEach(b => b.onclick = () => {
    document.querySelectorAll(".tab").forEach(x => x.classList.remove("on"));
    b.classList.add("on");
    state.table = b.dataset.t; state.page = 1; state.sort = null; $("#q").value = "";
    loadTable();
  });
  state.table = m.tables[0]?.name || null;
  if (state.table) loadTable();
}

async function loadTable() {
  if (!state.table) return;
  const p = new URLSearchParams({ page: state.page, size: state.size });
  if (state.q) p.set("q", state.q);
  if (state.sort) { p.set("sort", state.sort); p.set("direction", state.dir); }
  const d = await api(`/api/tables/${state.table}?${p}`);
  state.pages = d.pages;
  $("#grid thead").innerHTML = "<tr>" + d.columns.map(c =>
    `<th class="${c.align}" data-k="${c.key}">${esc(c.label)}${state.sort === c.key ? (state.dir === "asc" ? " ↑" : " ↓") : ""}</th>`).join("") + "</tr>";
  $("#grid tbody").innerHTML = d.rows.map(r => "<tr>" + d.columns.map(c => {
    const v = fmt(r[c.key]);
    return `<td class="${c.align}" title="${esc(v)}">${esc(v)}</td>`;
  }).join("") + "</tr>").join("");
  $("#meta").textContent = `${d.total} řádků`;
  $("#pager").textContent = `strana ${d.page} / ${d.pages}`;
  document.querySelectorAll("#grid thead th").forEach(th => th.onclick = () => {
    const k = th.dataset.k;
    if (state.sort === k) state.dir = state.dir === "asc" ? "desc" : "asc";
    else { state.sort = k; state.dir = "asc"; }
    state.page = 1; loadTable();
  });
}

let qTimer;
$("#q").oninput = e => { clearTimeout(qTimer); qTimer = setTimeout(() => { state.q = e.target.value; state.page = 1; loadTable(); }, 250); };
$("#size").onchange = e => { state.size = +e.target.value; state.page = 1; loadTable(); };
$("#prev").onclick = () => { if (state.page > 1) { state.page--; loadTable(); } };
$("#next").onclick = () => { if (state.page < state.pages) { state.page++; loadTable(); } };
$("#reload").onclick = () => boot();

async function boot() {
  await Promise.all([loadHealth(), loadChecks()]);
  if (!state.table) await loadMeta();
  else await loadTable();
}

boot();
setInterval(loadHealth, 30000);
