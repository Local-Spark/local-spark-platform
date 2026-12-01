const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const filename=path.resolve('app/assets/motion_video/qcr-v1.js');
function setup({text='Pausa suave',missing=false,display='block',opacity='1',box={left:96,right:984,top:264,bottom:1560}}={}) {
 const window={seek:async()=>{}},node={textContent:text,getBoundingClientRect:()=>box};
 const ctx=vm.createContext({window,document:{getElementById:()=>missing?null:node},getComputedStyle:()=>({display,opacity}),innerWidth:1080,innerHeight:1920});
 vm.runInContext(fs.readFileSync(filename,'utf8'),ctx,{filename});
 ctx.installQCRV1({text:[{id:'label',text:'Pausa suave',holds:[[320,2000]]}],margins:{side:96,top:264,bottom:360}});
 return window;
}
test('QCR binds exact visible text to safe margins and supports reverse seeks',async()=>{
 for(const ms of [0,320,1000,2000,320])await setup({text:'  Pausa   suave '}).seek(ms);
 await setup({display:'none'}).seek(320);
 await setup({opacity:'0.3'}).seek(320);
});
test('QCR rejects missing or altered text and each unsafe edge',async()=>{
 for(const options of [{missing:true},{text:'another'},{box:{left:0,right:984,top:264,bottom:1560}},{box:{left:96,right:1080,top:264,bottom:1560}},{box:{left:96,right:984,top:0,bottom:1560}},{box:{left:96,right:984,top:264,bottom:1920}}])await assert.rejects(setup(options).seek(500),/QCR_TEXT/);
});
