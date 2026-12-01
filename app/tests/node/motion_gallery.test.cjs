'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs'), vm = require('node:vm'), path = require('node:path');
const filename = path.resolve('app/assets/motion_video/gallery-v1.js');
function fixture(style = {}, missing = false) {
  const window = {seek: async t => { window.time = t; }};
  const node = {};
  const context = vm.createContext({window,
    document: {documentElement: {clientWidth: 720}, getElementById: () => missing ? null : node},
    getComputedStyle: () => ({fontFamily: '"DejaVu Sans", sans-serif', color: 'rgb(36, 71, 57)',
      fontSize: '28px', display: 'block', opacity: '1', ...style})});
  vm.runInContext(fs.readFileSync(filename, 'utf8'), context, {filename});
  context.installCreativeGalleryV1({palette: {roles: {ink: '#244739'}},
    typography: {display: 'DejaVu Serif', body: 'DejaVu Sans', min_readable_px: 28}},
    {scenes: [{start_ms: 1000, end_ms: 2000, elements: [{id: 'logo', role: 'image'}, {id: 'label', role: 'text'}]}]});
  return window;
}
test('checks async millisecond seeks, boundaries, reverse seeks and valid kit styles', async () => {
  for (const style of [{}, {color: '#244739'}, {color: 'rgb(255, 255, 255)'}, {color: '#f0f0f0'},
    {display: 'none'}, {opacity: '0.5'}]) {
    const w = fixture(style);
    for (const t of [0, 1000, 1999, 2000, 1500, 0]) {
      await w.seek(t); assert.equal(w.time, t);
    }
  }
});
test('rejects executed font/color/size drift and missing planned text', async () => {
  for (const [style, missing] of [[{fontFamily: 'Cormorant'}, false], [{color: 'rgb(255, 0, 0)'}, false],
    [{color: 'rgb(239, 239, 239)'}, false],
    [{fontSize: '10px'}, false], [{}, true]]) {
    await assert.rejects(fixture(style, missing).seek(1000), /MOTION_CREATIVE_BRIEF_DRIFT/);
  }
});
