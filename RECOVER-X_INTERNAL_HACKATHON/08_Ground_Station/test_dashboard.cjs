// Exercise the display logic with the checked-in simulated dataset.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const data = JSON.parse(fs.readFileSync(path.join(__dirname, "sample_telemetry.json"), "utf8"));
const elements = new Map();
const context2d = new Proxy({}, { get: (_, key) => key === "canvas" ? null : () => {} });
function element(id) {
  if (!elements.has(id)) elements.set(id, {
    textContent: "", dataset: {}, handlers: {}, disabled: true,
    addEventListener(type, fn) { this.handlers[type] = fn; },
    replaceChildren() {}, appendChild() {},
    getContext() { return context2d; },
    getBoundingClientRect() { return { width: 800, height: 300 }; }
  });
  return elements.get(id);
}
let frameCallback;
const sandbox = {
  document: { getElementById: element, createElement: () => ({ textContent: "", appendChild() {} }) },
  window: { devicePixelRatio: 1, location: { search: "" }, addEventListener() {} },
  URLSearchParams, Math, Number, String,
  fetch: async () => ({ ok: true, json: async () => data }),
  requestAnimationFrame: fn => { frameCallback = fn; }
};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, "dashboard.js"), "utf8"), sandbox);
(async () => {
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(element("state").textContent, "PRIMARY_DESCENT");
  assert.equal(element("pause").textContent, "Play");
  element("pause").handlers.click();
  let secondarySeen = false;
  for (let i = 0; i < 100; i++) {
    const fn = frameCallback;
    fn(i * 250);
    secondarySeen ||= element("state").textContent === "SECONDARY_DESCENT";
  }
  assert.ok(secondarySeen, "secondary state appears during playback");
  assert.equal(element("mission").textContent, "Playback complete");
  assert.match(element("recovery-distance").textContent, / m$/);
  element("restart").handlers.click();
  assert.equal(element("state").textContent, "PRIMARY_DESCENT");
  assert.equal(element("recovery-distance").textContent, "Unavailable");
  assert.equal(element("pause").textContent, "Play");
  console.log("Dashboard playback, state change, recovery scenario and reset passed.");
})().catch(error => { console.error(error); process.exitCode = 1; });
