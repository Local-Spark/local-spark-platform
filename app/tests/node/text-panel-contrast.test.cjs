const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

test('transparent backing needs a sufficiently dark panel behind the entire word', () => {
  const bounds = {left:10, right:50, top:15, bottom:30};
  const panel = {tagName:'svg', opacity:'1', zIndex:'8', getBoundingClientRect:()=>bounds};
  const video = {tagName:'VIDEO', opacity:'1', zIndex:'10', getBoundingClientRect:()=>({...bounds,left:80,right:100})};
  let glyphs = bounds;
  const word = {color:'rgb(255, 255, 255)', getBoundingClientRect:()=>({...bounds, right:60})};
  const layer = {element_id:'panel', color:'#392e28', shape:'rectangle'};
  const scene = {video_layout:{video_element_id:'video',brand_element_id:'logo',design:{layers:[layer]}}};
  const evaluate = vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../../assets/motion_video/text-panel-contrast.js'),'utf8')+'\nreadablePanel',
    {document:{createRange:()=>({selectNodeContents:node=>assert.equal(node,word), getBoundingClientRect:()=>glyphs}),getElementById:id=>({panel,video})[id]}, getComputedStyle:n=>({visibility:'visible', ...n})});
  assert.equal(evaluate(word,scene),true);
  glyphs = {...bounds, right:51};
  assert.equal(evaluate(word,scene),false);
  glyphs = bounds;
  layer.color = '#fafafa';
  assert.equal(evaluate(word,scene),false);
  layer.color = '#392e28';
  video.getBoundingClientRect = ()=>bounds;
  assert.equal(evaluate(word,scene),false);
});
