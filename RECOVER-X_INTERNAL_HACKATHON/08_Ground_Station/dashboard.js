"use strict";

const el = id => document.getElementById(id);
const canvas = el("chart");
const ctx = canvas.getContext("2d");
const labels = { primary: "PRIMARY_DESCENT", secondary: "SECONDARY_DESCENT" };
let samples = [];
let elapsed = 0;
let index = -1;
let playing = false;
let lastFrame = null;
const rate = 12;

// Independent display scenario. These assumptions are not source GNSS measurements.
const scenario = { originLat: 0, originLon: 0, windEastMps: 4.5, earthRadiusM: 6371000 };

function renderRecovery(complete, duration) {
  const fields = ["recovery-lat", "recovery-lon", "recovery-drift", "recovery-distance"];
  if (!complete) {
    fields.forEach(id => { el(id).textContent = "Unavailable"; });
    el("recovery-note").textContent = "Available at the end of playback. This illustrative location uses a fictional launch origin and assumed eastward wind.";
    return;
  }
  const drift = scenario.windEastMps * duration;
  const lon = scenario.originLon + drift / (scenario.earthRadiusM * Math.cos(scenario.originLat * Math.PI / 180)) * 180 / Math.PI;
  el("recovery-lat").textContent = scenario.originLat.toFixed(5) + "°";
  el("recovery-lon").textContent = lon.toFixed(5) + "°";
  el("recovery-drift").textContent = Math.round(drift) + " m east";
  el("recovery-distance").textContent = Math.round(drift) + " m";
  el("recovery-note").textContent = "SIMULATED GNSS scenario only. Fictional origin 0°, 0° and constant 4.5 m/s east wind over the model duration. The source model has no wind or GNSS data and ends above ground.";
}

function timestamp(seconds) {
  const cs = Math.round(seconds * 100);
  const minutes = Math.floor(cs / 6000);
  const secs = Math.floor((cs % 6000) / 100);
  return "T+" + String(minutes).padStart(2, "0") + ":" +
    String(secs).padStart(2, "0") + "." + String(cs % 100).padStart(2, "0");
}

function sampleIndex(t) {
  let lo = 0, hi = samples.length - 1;
  while (lo < hi) {
    const mid = Math.ceil((lo + hi) / 2);
    if (samples[mid].elapsed_s <= t) lo = mid;
    else hi = mid - 1;
  }
  return lo;
}

function drawChart() {
  const box = canvas.getBoundingClientRect();
  if (!ctx || !box.width || !box.height) return;
  const dpr = window.devicePixelRatio || 1;
  canvas.width = Math.round(box.width * dpr);
  canvas.height = Math.round(box.height * dpr);
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  const w = box.width, h = box.height;
  ctx.clearRect(0, 0, w, h);
  if (!samples.length) return;
  const left = 48, right = w - 15, top = 18, bottom = h - 34;
  const end = samples[samples.length - 1].elapsed_s;
  const maxAlt = Math.ceil(Math.max(...samples.map(s => s.altitude_agl_m)) / 250) * 250 || 250;
  const x = t => left + (right - left) * t / end;
  const y = a => bottom - (bottom - top) * a / maxAlt;
  ctx.font = "12px Segoe UI, Arial, sans-serif";
  ctx.lineWidth = 1;
  ctx.textAlign = "right";
  ctx.textBaseline = "middle";
  for (let i = 0; i <= 4; i++) {
    const value = maxAlt * i / 4, py = y(value);
    ctx.strokeStyle = "#dce6ec";
    ctx.beginPath(); ctx.moveTo(left, py); ctx.lineTo(right, py); ctx.stroke();
    ctx.fillStyle = "#50677a"; ctx.fillText(String(value), left - 8, py);
  }
  ctx.textAlign = "center"; ctx.textBaseline = "top";
  const ticks = w < 420 ? 3 : 5;
  for (let i = 0; i <= ticks; i++) {
    const t = end * i / ticks, px = x(t);
    ctx.fillText(String(Math.round(t)) + "s", px, bottom + 7);
  }
  ctx.textAlign = "left"; ctx.fillText("m AGL", left, 0);
  function pathTo(last, color, width) {
    ctx.beginPath();
    for (let i = 0; i <= last; i++) {
      const s = samples[i];
      if (i === 0) ctx.moveTo(x(s.elapsed_s), y(s.altitude_agl_m));
      else ctx.lineTo(x(s.elapsed_s), y(s.altitude_agl_m));
    }
    ctx.strokeStyle = color; ctx.lineWidth = width; ctx.lineJoin = "round"; ctx.stroke();
  }
  pathTo(samples.length - 1, "#b9d6d5", 2);
  if (index >= 0) {
    pathTo(index, "#007f79", 3);
    const s = samples[index];
    ctx.beginPath(); ctx.arc(x(s.elapsed_s), y(s.altitude_agl_m), 5, 0, Math.PI * 2);
    ctx.fillStyle = "#007f79"; ctx.fill();
  }
}

function renderLog() {
  const body = el("log");
  body.replaceChildren();
  for (let i = index; i >= Math.max(0, index - 7); i--) {
    const s = samples[i], tr = document.createElement("tr");
    const values = [timestamp(s.elapsed_s), labels[s.state] || "Unavailable",
      s.altitude_agl_m.toFixed(1), s.downward_speed_m_s.toFixed(1), "SIMULATED"];
    for (const value of values) {
      const td = document.createElement("td"); td.textContent = value; tr.appendChild(td);
    }
    body.appendChild(tr);
  }
}

function render() {
  const end = samples[samples.length - 1].elapsed_s;
  const current = sampleIndex(elapsed);
  if (current !== index) {
    index = current;
    const s = samples[index];
    el("state").textContent = labels[s.state] || "Unavailable";
    el("state").dataset.stage = s.state;
    el("altitude").textContent = s.altitude_agl_m.toFixed(1);
    renderLog(); drawChart();
  }
  el("clock").textContent = timestamp(elapsed);
  el("progress").value = end ? elapsed / end : 0;
  el("mission").textContent = elapsed >= end ? "Playback complete" : playing ? "Playback running" : "Playback paused";
  el("pause").textContent = playing ? "Pause" : "Play";
  renderRecovery(elapsed >= end, end);
}

function frame(now) {
  if (lastFrame !== null && playing && samples.length) {
    const dt = Math.min((now - lastFrame) / 1000, 0.25);
    const end = samples[samples.length - 1].elapsed_s;
    elapsed = Math.min(end, elapsed + dt * rate);
    if (elapsed >= end) playing = false;
    render();
  }
  lastFrame = now;
  requestAnimationFrame(frame);
}

el("pause").addEventListener("click", () => {
  if (!samples.length) return;
  if (elapsed >= samples[samples.length - 1].elapsed_s) elapsed = 0;
  playing = !playing;
  lastFrame = null;
  render();
});
el("restart").addEventListener("click", () => {
  if (!samples.length) return;
  elapsed = 0; playing = false; lastFrame = null; render();
});
if (typeof ResizeObserver !== "undefined") new ResizeObserver(drawChart).observe(canvas);
else window.addEventListener("resize", drawChart);

fetch("sample_telemetry.json").then(response => {
  if (!response.ok) throw new Error("Sample file unavailable");
  return response.json();
}).then(data => {
  if (data.data_source !== "SIMULATED" || !Array.isArray(data.samples) || data.samples.length < 2)
    throw new Error("Invalid simulated sample file");
  samples = data.samples;
  playing = false; lastFrame = null;
  if (new URLSearchParams(window.location.search).get("preview") === "complete") {
    elapsed = samples[samples.length - 1].elapsed_s;
  }
  el("pause").disabled = false; el("restart").disabled = false;
  render();
  requestAnimationFrame(frame);
}).catch(() => {
  el("mission").textContent = "Unavailable";
  el("error").hidden = false;
  el("error").textContent = "Simulated sample data could not be loaded. Run the local HTTP server from the dashboard folder as described in GROUND_STATION_DESIGN.md.";
});
