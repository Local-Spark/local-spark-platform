const assert = require("node:assert/strict");
const test = require("node:test");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");

test("draws on the owned SVG layer and restores the same mark on a backwards seek", () => {
  const mark = {style: {}};
  let stroke;
  const layer = {
    localName: "svg", firstElementChild: mark,
    querySelector: () => stroke, appendChild: child => { stroke = child; },
  };
  const document = {
    getElementById: () => layer,
    createElementNS: () => ({style: {}, setAttribute(key, value) { this[key] = value; }}),
  };
  const source = fs.readFileSync(path.join(__dirname, "../../assets/motion_code_styles/stroke-overlay.js"), "utf8");
  const draw = vm.runInNewContext(source + "\ndrawStroke", {document});
  const seek = ms => draw("mark", "M5 90 Q50 10 95 90", "#bd8956", 3, ms, 100, 500);
  seek(500);
  assert.equal(stroke["stroke-dashoffset"], "0");
  const same = stroke;
  seek(300);
  assert.equal(stroke["stroke-dashoffset"], "0.5");
  seek(50);
  assert.equal(stroke.style.visibility, "hidden");
  seek(500);
  assert.equal(stroke, same);
  assert.equal(stroke.style.visibility, "visible");
  assert.equal(mark.style.fillOpacity, "0");
});
