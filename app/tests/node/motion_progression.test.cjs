const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const filename=path.resolve('app/assets/motion_video/progression-v1.js');
function setup({version=1,step=56, count=2, executed=true, useStagger=true, changed=false, words='pausa', missing=false}={}) {
 const window={},nodes={a:{textContent:words,style:{}},b:{textContent:'suave',style:{}}};
 let hide=false;
 const document={getElementById:id=>hide?null:nodes[id]};
 const ctx=vm.createContext({window,document});
 vm.runInContext(fs.readFileSync('app/assets/motion_html_renderer/movement-v3.js','utf8'),ctx);
 const source=path.resolve('app/assets/motion_video/progression-v'+version+'.js');
 vm.runInContext(fs.readFileSync(source,'utf8'),ctx,{filename:source});
 ctx['executeProgressionV'+version]({step_ms:56,scenes:[{start_ms:0,end_ms:1000,ids:count===1?['a']:['a','b']}]},api=>{
  let tracks=['a','b'].slice(0,count).map(id=>({id,initial:{opacity:0},beats:[{start_ms:0,end_ms:320,to:{opacity:1}}]}));
  if(useStagger)tracks=api.stagger(tracks,step);
  if(changed)tracks[0].beats[0].end_ms++;
  const tl=api.timeline(tracks);
  window.seek=async ms=>{if(executed)tl.seek(ms);};
 });
 hide=missing;
 return window;
}
test('executes stagger tracks including reverse seeks and permits a single word',async()=>{
 const w=setup(); for(const ms of [0,56,200,900,1000,2000,0])await w.seek(ms);
 await setup({count:1}).seek(100);
 await setup({count:1,words:''}).seek(100);
});
test('rejects cosmetic stagger, changed tracks, wrong step, whole phrase and missing DOM',async()=>{
 for(const opt of [{step:40},{executed:false},{useStagger:false},{changed:true},{count:1,words:'uma frase'},{missing:true}])
  await assert.rejects(setup(opt).seek(100),/PROGRESSION_NOT_EXECUTED/);
});
test('accepts Café-style body after window.MotionV1 shadow is stripped',async()=>{
 const window={},nodes={a:{textContent:'pausa',style:{}},b:{textContent:'suave',style:{}}};
 const document={getElementById:id=>nodes[id]};
 const ctx=vm.createContext({window,document});
 vm.runInContext(fs.readFileSync('app/assets/motion_html_renderer/movement-v3.js','utf8'),ctx);
 vm.runInContext(fs.readFileSync(filename,'utf8'),ctx,{filename});
 // After progression_scene_init strips `const MotionV1=window.MotionV1`, the IIFE uses closure MotionV1.
 ctx.executeProgressionV1({step_ms:40,scenes:[{start_ms:0,end_ms:1000,ids:['a','b']}]},function(MotionV1){
  (function(){
   const tracks=MotionV1.stagger(['a','b'].map(id=>({id,initial:{opacity:0},beats:[{start_ms:0,end_ms:320,to:{opacity:1}}]})),40);
   const tl=MotionV1.timeline(tracks);
   window.seek=async ms=>{tl.seek(ms);};
  })();
 });
 for(const ms of [0,40,200])await window.seek(ms);
});

test('grouped copy permits a phrase while independent elements still execute their stagger',async()=>{
 await setup({version:2,count:1,words:'Uma frase inteira',useStagger:false}).seek(200);
 const many=setup({version:2});
 for(const ms of [150,800,0,1000]) await many.seek(ms);
 await assert.rejects(setup({version:2,useStagger:false}).seek(200),/PROGRESSION_NOT_EXECUTED/);
});
