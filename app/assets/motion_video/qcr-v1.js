function installQCRV1(config) {
 const fail = () => { throw new Error('MOTION_VIDEO_QCR_TEXT'); };
 const prior=window.seek;
 window.seek=async function(ms) {
  await prior(ms);
  for(const item of config.text) {
   if(!item.holds.some(h=>h[0]<=ms&&ms<h[1]))continue;
   const node=document.getElementById(item.id);
   if(!node)fail();
   const style=getComputedStyle(node);
   if(style.display==='none'||Number(style.opacity)<0.95)continue;
   if(node.textContent.trim().replace(/\s+/g,' ')!==item.text.trim().replace(/\s+/g,' '))fail();
   const box=node.getBoundingClientRect(),sx=innerWidth/1080,sy=innerHeight/1920,m=config.margins;
   if(box.left<m.side*sx-1||box.right>innerWidth-m.side*sx+1||box.top<m.top*sy-1||box.bottom>innerHeight-m.bottom*sy+1)fail();
  }
 };
}
