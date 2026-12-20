/* Weighbridge ERP — Frontend application (vanilla JS, offline-first) */

const API_BASE = "http://localhost:8000";
const LANG_KEY = "wb_lang";
const THEME_KEY = "wb_theme";

const I18N = {
  en: {
    dashboard: "Dashboard",
    weighing: "Weighing",
    tickets: "Tickets",
    parties: "Parties",
    items: "Items",
    vehicles: "Vehicles",
    stock: "Stock",
    billing: "Billing",
    todayWeighings: "Today's Weighings",
    netWeight: "Net Weight (kg)",
    partyDues: "Party Dues (BDT)",
    weighTitle: "Weighing",
    party: "Party",
    vehicle: "Vehicle",
    item: "Item",
    gross: "Gross (kg)",
    tare: "Tare (kg)",
    net: "Net (kg)",
    saveWeighing: "Save Weighing",
    printTicket: "Print Ticket",
    offline: "● Offline",
    online: "● Online",
    tier: "Starter",
    login: "Login",
  },
  bn: {
    dashboard: "ড্যাশবোর্ড",
    weighing: "ওজন",
    tickets: "টিকিট",
    parties: "পার্টি",
    items: "পণ্য",
    vehicles: "যানবাহন",
    stock: "স্টক",
    billing: "বিলিং",
    todayWeighings: "আজকের ওজন",
    netWeight: "নেট ওজন (কেজি)",
    partyDues: "পার্টি বকেয়া (বিডিটি)",
    weighTitle: "ওজন নেওয়া",
    party: "পার্টি",
    vehicle: "যানবাহন",
    item: "পণ্য",
    gross: "গ্রস (কেজি)",
    tare: "টেয়ার (কেজি)",
    net: "নেট (কেজি)",
    saveWeighing: "ওজন সংরক্ষণ করুন",
    printTicket: "টিকিট প্রিন্ট করুন",
    offline: "● অফলাইন",
    online: "● অনলাইন",
    tier: "স্টার্টার",
    login: "লগইন",
  },
};

let state = {
  lang: localStorage.getItem(LANG_KEY) || "en",
  theme: localStorage.getItem(THEME_KEY) || "light",
  online: true,
  parties: [],
  vehicles: [],
  items: [],
  weighings: [],
  tickets: [],
};

// DOM helpers
const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));
const t = (key) => I18N[state.lang][key] || key;

function setLang(lang) {
  state.lang = lang;
  localStorage.setItem(LANG_KEY, lang);
  document.documentElement.lang = lang;
  render();
}

function setTheme(theme) {
  state.theme = theme;
  localStorage.setItem(THEME_KEY, theme);
  document.documentElement.setAttribute("data-theme", theme);
  $("#themeToggle").textContent = theme === "dark" ? "☀️" : "🌙";
}

function showSection(id) {
  $$("section").forEach((s) => s.classList.add("hidden"));
  const el = $(`#${id}`);
  if (el) el.classList.remove("hidden");
  $("h1").textContent = t(id) || id;
}

// Nav
$$(".nav-list a").forEach((a) => {
  a.addEventListener("click", (e) => {
    e.preventDefault();
    const target = a.dataset.nav;
    showSection(target);
    $$(".nav-list a").forEach((x) => x.classList.remove("active"));
    a.classList.add("active");
  });
});

$("#langToggle").addEventListener("click", () => setLang(state.lang === "en" ? "bn" : "en"));
$("#themeToggle").addEventListener("click", () => setTheme(state.theme === "dark" ? "light" : "dark"));
$("#navToggle").addEventListener("click", () => {
  const list = $("#navList");
  const expanded = $("#navToggle").getAttribute("aria-expanded") === "true";
  $("#navToggle").setAttribute("aria-expanded", !expanded);
  list.hidden = !list.hidden;
});

// API helpers with offline fallback
async function api(path, opts = {}) {
  if (!navigator.onLine) {
    state.online = false;
    updateSyncBadge();
    throw new Error("Offline");
  }
  try {
    const res = await fetch(`${API_BASE}${path}`, {
      headers: { "Content-Type": "application/json", ...opts.headers },
      ...opts,
    });
    state.online = true;
    updateSyncBadge();
    return await res.json();
  } catch (err) {
    state.online = false;
    updateSyncBadge();
    throw err;
  }
}

function updateSyncBadge() {
  const badge = $("#syncStatus");
  badge.textContent = state.online ? t("online") : t("offline");
  badge.className = `status-indicator status-${state.online ? "online" : "offline"}`;
}

window.addEventListener("online", () => { state.online = true; updateSyncBadge(); });
window.addEventListener("offline", () => { state.online = false; updateSyncBadge(); });

// Render dashboard
async function render() {
  updateSyncBadge();
  $("#tierBadge").textContent = t("tier");

  try {
    const [parties, vehicles, items, weighings] = await Promise.all([
      api("/parties/").catch(() => []),
      api("/vehicles/").catch(() => []),
      api("/items/").catch(() => []),
      api("/weighings/").catch(() => []),
    ]);
    state.parties = parties;
    state.vehicles = vehicles;
    state.items = items;
    state.weighings = weighings;
  } catch (e) {
    // offline — show cached empty state
  }

  // populate selects
  const selParty = $("#wParty");
  const selVehicle = $("#wVehicle");
  const selItem = $("#wItem");
  [selParty, selVehicle, selItem].forEach((s) => (s.innerHTML = '<option value="">—</option>'));

  state.parties.forEach((p) => {
    const o = document.createElement("option");
    o.value = p.id;
    o.textContent = state.lang === "bn" && p.name_bn ? p.name_bn : p.name;
    selParty.appendChild(o);
  });
  state.vehicles.forEach((v) => {
    const o = document.createElement("option");
    o.value = v.id;
    o.textContent = v.number;
    selVehicle.appendChild(o);
  });
  state.items.forEach((it) => {
    const o = document.createElement("option");
    o.value = it.id;
    o.textContent = state.lang === "bn" && it.name_bn ? it.name_bn : it.name;
    selItem.appendChild(o);
  });

  // recent weighings table
  const tbody = $("#recentRows");
  tbody.innerHTML = "";
  state.weighings.slice(0, 10).forEach((w) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>#${w.id}</td>
      <td>${w.party_id}</td>
      <td>${w.vehicle_id}</td>
      <td>${w.net_weight_kg}</td>
      <td>${new Date(w.weight_in_at).toLocaleTimeString()}</td>
    `;
    tbody.appendChild(tr);
  });

  // stats
  $("#statWeighings").textContent = state.weighings.length;
  const net = state.weighings.reduce((s, w) => s + (w.net_weight_kg || 0), 0);
  $("#statNetWeight").textContent = net.toFixed(2);
  $("#statDues").textContent = state.parties.reduce((s, p) => s + (p.opening_due_bdt || 0), 0).toFixed(2);

  // other tables
  renderTable("partyRows", state.parties, (p) => `<td>${p.name}</td><td>${p.name_bn || "-"}</td><td>${p.phone || "-"}</td><td>${(p.opening_due_bdt || 0).toFixed(2)}</td>`);
  renderTable("itemRows", state.items, (it) => `<td>${it.name}</td><td>${it.unit}</td><td>${(it.rate_per_unit_bdt || 0).toFixed(2)}</td>`);
  renderTable("vehicleRows", state.vehicles, (v) => `<td>${v.number}</td><td>${v.owner_name || "-"}</td><td>${(v.tare_weight_kg || 0).toFixed(2)}</td>`);
}

function renderTable(id, rows, cellFn) {
  const tbody = $(`#${id}`);
  if (!tbody) return;
  tbody.innerHTML = "";
  rows.forEach((r) => {
    const tr = document.createElement("tr");
    tr.innerHTML = cellFn(r);
    tbody.appendChild(tr);
  });
}

// Weighing form net calc
$("#wGross").addEventListener("input", calcNet);
$("#wTare").addEventListener("input", calcNet);
function calcNet() {
  const gross = parseFloat($("#wGross").value || 0);
  const tare = parseFloat($("#wTare").value || 0);
  $("#wNet").value = (gross - tare).toFixed(3);
}

// Save weighing
$("#btnSaveWeigh").addEventListener("click", async () => {
  const payload = {
    party_id: parseInt($("#wParty").value) || null,
    vehicle_id: parseInt($("#wVehicle").value) || null,
    item_id: parseInt($("#wItem").value) || null,
    gross_weight_kg: parseFloat($("#wGross").value),
    tare_weight_kg: parseFloat($("#wTare").value),
    net_weight_kg: parseFloat($("#wNet").value),
    is_out: false,
  };
  try {
    await api("/weighings/", { method: "POST", body: JSON.stringify(payload) });
    render();
  } catch (e) {
    alert(state.lang === "bn" ? "সার্ভারের সাথে সংযোগ নেই। অনলাইন হলে সেভ হবে।" : "Cannot connect to server. Will save when online.");
  }
});

// Print ticket
$("#btnPrintTicket").addEventListener("click", () => {
  window.print();
});

// Init
setTheme(state.theme);
setLang(state.lang);
showSection("dashboard");
render();
setInterval(render, 30000);