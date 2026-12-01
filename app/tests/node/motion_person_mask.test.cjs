'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs'), vm = require('node:vm'), path = require('node:path');
const filename = path.resolve('app/assets/motion_video/person-mask-v1.js');

function fixture({
  format = 'M02',
  region = {x: 0.2, y: 0.1, width: 0.6, height: 0.8},
  videoId = 'video',
  textIds = ['label'],
  top = 'video',
  opacity = '1',
  display = 'block',
  missingVideo = false,
  scenes,
} = {}) {
  const video = {
    style: {},
    contains(node) { return node === video || (node && node.id === 'child'); },
    getBoundingClientRect() {
      return {left: 0, top: 0, width: 360, height: 640, right: 360, bottom: 640};
    },
  };
  const text = {
    style: {pointerEvents: ''},
    getBoundingClientRect() {
      return {left: 100, top: 200, width: 80, height: 40, right: 180, bottom: 240};
    },
  };
  const nodes = {video, label: text};
  const window = {seek: async t => { window.time = t; }};
  const context = vm.createContext({
    window,
    document: {
      getElementById: id => {
        if (id == null) return null;
        if (missingVideo && id === 'video') return null;
        return nodes[id] || null;
      },
      elementFromPoint: () => (
        top === 'video' ? video : top === 'child' ? {id: 'child'} : top === 'other' ? {id: 'other'} : null
      ),
    },
    getComputedStyle: () => ({display, opacity}),
  });
  vm.runInContext(fs.readFileSync(filename, 'utf8'), context, {filename});
  context.installPersonMaskV1({
    matte: 'assets/person-matte.png',
    scenes: scenes || [{
      id: 's1', start_ms: 0, end_ms: 3000, format,
      video_element_id: videoId,
      text_element_ids: textIds,
      protected_region: region,
    }],
  }, () => {});
  return {window, video, text};
}

test('applies matte after prior seek on M02 including exact end', async () => {
  const {window, video} = fixture();
  await window.seek(1000);
  assert.match(video.style.maskImage, /person-matte/);
  assert.equal(video.style.maskMode, 'alpha');
  await window.seek(3000);
  assert.match(video.style.maskImage, /person-matte/);
  await window.seek(4000);
  assert.equal(video.style.maskImage, '');
});

test('skips matte for non-M02 scenes and missing video ids', async () => {
  const {window, video} = fixture({format: 'M01'});
  await window.seek(1000);
  assert.equal(video.style.maskImage || '', '');
  const blank = fixture({
    scenes: [{
      id: 's1', start_ms: 0, end_ms: 3000, format: 'M02',
      video_element_id: null, text_element_ids: [], protected_region: {x: 0, y: 0, width: 1, height: 1},
    }],
  });
  await blank.window.seek(1000);
  assert.equal(blank.video.style.maskImage || '', '');
});

test('fails closed on missing video, region or occlusion', async () => {
  await assert.rejects(() => fixture({missingVideo: true}).window.seek(1000), /VIDEO_MISSING/);
  await assert.rejects(() => fixture({region: null}).window.seek(1000), /REGION_MISSING/);
  await assert.rejects(() => fixture({top: 'other'}).window.seek(1000), /OCCLUSION/);
  await assert.rejects(() => fixture({top: null}).window.seek(1000), /OCCLUSION/);
  const nested = fixture({top: 'child'});
  await nested.window.seek(1000);
  assert.match(nested.video.style.maskImage, /person-matte/);
});

test('ignores hidden text and missing labels during occlusion proof', async () => {
  await fixture({display: 'none'}).window.seek(1000);
  await fixture({opacity: '0.5'}).window.seek(1000);
  const outside = fixture({textIds: ['label']});
  outside.text.getBoundingClientRect = () => ({left: 300, top: 10, width: 40, height: 20, right: 340, bottom: 30});
  await outside.window.seek(1000);
  await fixture({textIds: ['gone']}).window.seek(1000);
  const cleared = fixture({
    scenes: [
      {
        id: 'ghost', start_ms: 0, end_ms: 1, format: 'M01',
        video_element_id: 'missing', text_element_ids: [], protected_region: null,
      },
      {
        id: 's1', start_ms: 1, end_ms: 3000, format: 'M02',
        video_element_id: 'video', text_element_ids: [], protected_region: {x: 0.2, y: 0.1, width: 0.6, height: 0.8},
      },
    ],
  });
  await cleared.window.seek(1500);
  assert.match(cleared.video.style.maskImage, /person-matte/);
});

test('temporal matte follows source time across atlas boundaries and reverse seek', async () => {
  const draws = [], loaded = [];
  const video = {currentTime:0,style:{},getBoundingClientRect:()=>({left:0,top:0,width:180,height:320})};
  const canvas = {getContext:()=>({clearRect:()=>{},drawImage:(...args)=>draws.push(args)}),toDataURL:()=> 'data:image/png;base64,AA=='};
  const window = {seek:async ms=>{video.currentTime=ms/1000;}};
  class Image {async decode(){loaded.push(this.src);}}
  const context=vm.createContext({window,Image,document:{createElement:()=>canvas,getElementById:()=>video}});
  const filename=path.resolve('app/assets/motion_video/person-mask-v2.js');
  vm.runInContext(fs.readFileSync(filename,'utf8'),context);
  context.installPersonMaskV2({timeline:{fps:15,frame_count:130,width:180,height:320,columns:8,rows:8,
    sheets:['assets/a.png','assets/b.png','assets/c.png']},scenes:[{start_ms:0,end_ms:10000,format:'M02',
    video_element_id:'video',text_element_ids:[],protected_region:{x:0,y:0,width:1,height:1}}]},()=>{});
  await window.seek(4400); // source frame 66, second atlas, cell 2
  assert.deepEqual(draws.at(-1).slice(1,5),[360,0,180,320]);
  await window.seek(1000); // reverse seek, source frame 15, first atlas, cell 15
  assert.deepEqual(draws.at(-1).slice(1,5),[1260,320,180,320]);
  await window.seek(1000);
  assert.equal(loaded.length,2);
  assert.equal(video.style.maskSize,'cover');
  await window.seek(11000);
  assert.equal(video.style.maskImage,'');
});
