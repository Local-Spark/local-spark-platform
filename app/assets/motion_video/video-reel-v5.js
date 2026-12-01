function installVideoReelV5(plan) {
  const original = window.seek;
  const fail = code => { throw new Error('MOTION_VIDEO_' + code); };
  const node = id => {
    const nodes = document.querySelectorAll(`[id="${id}"]`);
    if (nodes.length !== 1) fail('DOM_ID_INVALID');
    return nodes[0];
  };
  const fills = r => r.left <= .01 && r.top <= .01 && r.right >= innerWidth-.01 && r.bottom >= innerHeight-.01;
  const color = s => (s.match(/[\d.]+/g) || []).map(Number);
  const present = el => {
    for(let n=el;n;n=n.parentElement) {
      const s=getComputedStyle(n);
      if(s.display==='none'||s.visibility!=='visible'||Number(s.opacity)===0) return false;
    }
    return true;
  };
  const visible = (el, soft=false) => {
    for (let n=el;n;n=n.parentElement) {
      const s=getComputedStyle(n);
      const floor = soft && n===el ? .02 : .99;
      if (s.display==='none' || s.visibility!=='visible' || Number(s.opacity)<floor || s.filter!=='none' || s.maskImage!=='none' || s.clipPath!=='none' || s.mixBlendMode!=='normal') return false;
    }
    return true;
  };
  const onTop = (el, video) => {
    const old=el.style.pointerEvents, vOld=video.style.pointerEvents;
    el.style.pointerEvents='auto';video.style.pointerEvents='auto';
    const r=el.getBoundingClientRect(), top=document.elementFromPoint((r.left+r.right)/2,(r.top+r.bottom)/2);
    el.style.pointerEvents=old;video.style.pointerEvents=vOld;
    return top===el;
  };
  const contrastCanvas = document.createElement('canvas');
  contrastCanvas.width = 12;
  contrastCanvas.height = 4;
  const sampler = contrastCanvas.getContext('2d', {willReadFrequently:true});
  const luminance = ([r,g,b]) => {
    const linear = v => v <= 10.31475 ? v / 3294.6 : ((v / 255 + .055) / 1.055) ** 2.4;
    return .2126 * linear(r) + .7152 * linear(g) + .0722 * linear(b);
  };
  const contrasts = (a,b) => (Math.max(a,b)+.05)/(Math.min(a,b)+.05) >= 4.5;
  const covers = (r,box) => r.left <= box.left && r.top <= box.top && r.right >= box.right && r.bottom >= box.bottom;
  function mediaContrast(node, box, ink) {
    const s = getComputedStyle(node), r = node.getBoundingClientRect();
    const w = node.videoWidth || node.naturalWidth, h = node.videoHeight || node.naturalHeight;
    if (!w || !h || !covers(r,box) || s.objectFit !== 'cover' || s.filter !== 'none') return false;
    for (let ancestor=node.parentElement; ancestor; ancestor=ancestor.parentElement) {
      const clip = getComputedStyle(ancestor), bounds = ancestor.getBoundingClientRect();
      if (clip.overflowX !== 'visible' && (box.left < bounds.left || box.right > bounds.right)) return false;
      if (clip.overflowY !== 'visible' && (box.top < bounds.top || box.bottom > bounds.bottom)) return false;
    }
    const position = s.objectPosition.split(/\s+/);
    if (position.length !== 2 || !position.every(v => /^-?[\d.]+%$/.test(v))) return false;
    const scale = Math.max(r.width/w,r.height/h);
    const dx = (r.width-w*scale)*parseFloat(position[0])/100;
    const dy = (r.height-h*scale)*parseFloat(position[1])/100;
    sampler.clearRect(0,0,12,4);
    sampler.drawImage(node,(box.left-r.left-dx)/scale,(box.top-r.top-dy)/scale,
      box.width/scale,box.height/scale,0,0,12,4);
    const data = sampler.getImageData(0,0,12,4).data;
    for (let i=0;i<data.length;i+=4) {
      if (data[i+3] !== 255 || !contrasts(ink,luminance(data.subarray(i,i+3)))) return false;
    }
    return true;
  }
  function readableText(el,scene,style,backingStyle) {
    const glyph = color(style.color), bg = color(backingStyle.backgroundColor);
    if (style.webkitTextFillColor !== style.color || el.children.length || glyph.length < 3 || (glyph[3] ?? 1) !== 1 || bg.length < 3) return false;
    const ink = luminance(glyph);
    // Check a translucent surface against both extremes of the underlying footage.
    const alpha = bg[3] ?? 1;
    if (backingStyle.backgroundImage === 'none') {
      const low = luminance(bg.map(v=>v*alpha));
      const high = luminance(bg.map(v=>v*alpha+255*(1-alpha)));
      if ((ink < low && contrasts(ink,low)) || (ink > high && contrasts(ink,high))) return true;
    }
    // A fine, contrasting glyph edge can protect a phrase on mixed or moving media.
    const edge = color(style.webkitTextStrokeColor), width = parseFloat(style.webkitTextStrokeWidth);
    if (width >= 1 && width <= parseFloat(style.fontSize)/12 && edge.length >= 3 &&
        (edge[3] ?? 1) === 1 && contrasts(ink,luminance(edge))) return true;
    if (alpha !== 0 || backingStyle.backgroundImage !== 'none') return false;
    const layout = scene.video_layout;
    const surfaces = [
      ...layout.design.layers.map(layer=>({el:node(layer.element_id),layer})),
      {el:node(layout.video_element_id)}, {el:node(layout.brand_element_id)}
    ].filter(item=>present(item.el)).map(item=>({...item,style:getComputedStyle(item.el),rect:item.el.getBoundingClientRect()}))
      .sort((a,b)=>Number(b.style.zIndex)-Number(a.style.zIndex));
    const range = document.createRange();
    range.selectNodeContents(el);
    const lines = [...range.getClientRects()].filter(r=>r.width>0 && r.height>0);
    return lines.length>0 && lines.every(box=>{
      const hits = surfaces.filter(({rect:r})=>r.right>box.left && r.left<box.right && r.bottom>box.top && r.top<box.bottom);
      const top = hits[0];
      if (!top || !covers(top.rect,box) || Number(top.style.opacity)!==1 ||
          (hits[1] && hits[1].style.zIndex===top.style.zIndex)) return false;
      if (top.layer?.shape==='rectangle' && top.el.localName==='svg' && /^#[\da-f]{6}(ff)?$/i.test(top.layer.color)) {
        return contrasts(ink,luminance([1,3,5].map(i=>parseInt(top.layer.color.slice(i,i+2),16))));
      }
      return ['VIDEO','IMG'].includes(top.el.tagName) && mediaContrast(top.el,box,ink);
    });
  }
  window.seek = async function(ms) {
    await original.call(window, ms);
    const scene = [...plan.scenes].reverse().find(s=>s.start_ms<=ms && (ms<s.end_ms || ms===plan.duration_ms && s.end_ms===ms));
    if (!scene || Math.abs(innerWidth/innerHeight-9/16)>.001) fail('FULL_BLEED_REQUIRED');
    const layout=scene.video_layout, video=node(layout.video_element_id), vs=getComputedStyle(video);
    const edit=layout.edit, span=scene.end_ms-scene.start_ms, local=ms-scene.start_ms, edge=Math.min(500,span/4);
    const soft=!!edit&&(edit.transition==='dissolve'||edit.transition==='fade')&&(local<edge||local>span-edge)&&layout.design.layers.some(layer=>{
      if(Math.abs(layer.box.x)>1e-9||Math.abs(layer.box.y)>1e-9||Math.abs(layer.box.width-1)>1e-9||Math.abs(layer.box.height-1)>1e-9||layer.z_index>=10) return false;
      const el=document.getElementById(layer.element_id); if(!el) return false;
      const s=getComputedStyle(el), r=el.getBoundingClientRect();
      return present(el)&&Number(s.opacity)>=.95&&fills(r);
    });
    if (document.querySelectorAll('video').length!==1 || video.tagName!=='VIDEO' || video.readyState<2 || !video.videoWidth ||
        !new URL(video.currentSrc || video.src).pathname.endsWith('/assets/source.mp4') || vs.objectFit!=='cover' ||
        vs.borderRadius!=='0px' || (layout.mode==='cover'&&!fills(video.getBoundingClientRect())&&!soft) || !visible(video, soft)) fail('FULL_BLEED_REQUIRED');
    for(let n=video;n;n=n.parentElement) {
      const s=getComputedStyle(n),m=new DOMMatrixReadOnly(s.transform);
      if(['borderTopWidth','borderRightWidth','borderBottomWidth','borderLeftWidth'].some(k=>parseFloat(s[k])>0)||!m.is2D||m.a<=0||Math.abs(m.a-m.d)>.0001||Math.abs(m.b)>.0001||Math.abs(m.c)>.0001||
         ((s.overflowX!=='visible'||s.overflowY!=='visible')&&s.borderRadius!=='0px')) fail('FULL_BLEED_REQUIRED');
      if(layout.mode==='cover'&&(s.overflowX!=='visible'||s.overflowY!=='visible')&&!fills(n.getBoundingClientRect())) fail('FULL_BLEED_REQUIRED');
    }
    const logo=node(layout.brand_element_id), lr=logo.getBoundingClientRect();
    if(logo.tagName!=='IMG'||!logo.complete||!logo.naturalWidth||!new URL(logo.currentSrc||logo.src).pathname.endsWith('/assets/logo.png')||
       !visible(logo)||lr.width<12||lr.height<12||lr.width>innerWidth*.25||lr.height>innerHeight*.12||
       lr.left<0||lr.top<0||lr.right>innerWidth||lr.bottom>innerHeight||!onTop(logo,video)) fail('KIT_OVERLAY_REQUIRED');
    const allowed=new Set([video,logo]);
    for(const layer of layout.design.layers) {
      const el=node(layer.element_id),e=scene.elements.find(e=>e.id===layer.element_id);
      if((e.role==='image'&&(el.tagName!=='IMG'||!el.complete||!el.naturalWidth||!new URL(el.currentSrc||el.src).pathname.endsWith('/'+e.asset_id)))||
        (e.role==='graphic'&&(el.tagName.toLowerCase()!=='svg'||!el.children.length||el.textContent.trim()))) fail('LAYER_NOT_EXECUTED');
      allowed.add(el);
      for(const child of el.querySelectorAll('*')) allowed.add(child);
    }
    let overlayArea=0;
    for(const id of layout.text_element_ids) {
      const el=node(id), e=scene.elements.find(e=>e.id===id), s=getComputedStyle(el);
      const b=e.beats.find(b=>b.start_ms<=ms&&ms<=b.end_ms);
      if(!b) fail('TEXT_NOT_EXECUTED');
      const a=JSON.parse(b.start_state),z=JSON.parse(b.end_state),p=(ms-b.start_ms)/(b.end_ms-b.start_ms);
      const expected=k=>a[k]+(z[k]-a[k])*p,m=new DOMMatrixReadOnly(s.transform);
      if(!m.is2D||Math.abs(m.a-1)>.0001||Math.abs(m.d-1)>.0001||Math.abs(m.b)>.0001||Math.abs(m.c)>.0001||
         Math.abs(m.e-expected('x'))>.01||Math.abs(m.f-expected('y'))>.01||Math.abs(Number(s.opacity)-expected('opacity'))>.001) fail('TEXT_NOT_EXECUTED');
      const backing=el.parentElement, r=el.getBoundingClientRect(), br=backing.getBoundingClientRect(),bs=getComputedStyle(backing);
      allowed.add(el);allowed.add(backing);
      // Weight by planned opacity so idle/fading plates do not burn the readable budget.
      overlayArea+=br.width*br.height*expected('opacity');
      // Geometry/contrast gates apply to sustained copy, not enter/exit fades.
      if(expected('opacity')<0.95) continue;
      // Declared text may use inline spans; reject only empty or oversized copy.
      if(!onTop(el,video)||!el.textContent.trim()||el.textContent.trim().length>120||!visible(backing)||
         s.display==='none'||s.visibility!=='visible'||s.filter!=='none'||s.clipPath!=='none'||s.maskImage!=='none'||s.mixBlendMode!=='normal'||
         s.backgroundImage!=='none'||(color(s.backgroundColor)[3]??1)!==0||
         s.overflowX!=='visible'||s.overflowY!=='visible'||
         parseFloat(s.fontSize)<innerWidth*28/720||!readableText(el,scene,s,bs)||
         bs.boxShadow!=='none'||br.width>=innerWidth*.9||br.height>=innerHeight*.25||
         r.left<innerWidth*.04||r.right>innerWidth*.96||r.top<innerHeight*.12||r.bottom>innerHeight*.78||
         // Scrim inset is enforced when copy is settled; kinetic enter/exit may shift within the plate.
         (Math.hypot(expected('x'),expected('y'))<.01&&
          [r.left-br.left,r.top-br.top,br.right-r.right,br.bottom-r.bottom].some(v=>v<-.01||v>16.01))) fail('READABLE_ACTION_OVERLAY_REQUIRED');
      // Parent transforms must not cancel the declared text movement or clip its glyphs.
      for(let n=backing;n;n=n.parentElement) {
        const ns=getComputedStyle(n);
        if(ns.transform!=='none'||ns.overflowX!=='visible'||ns.overflowY!=='visible') fail('TEXT_NOT_EXECUTED');
      }
    }
    if(overlayArea>innerWidth*innerHeight*.35) fail('READABLE_ACTION_OVERLAY_REQUIRED');
    // Reject unplanned text/painted panels over the source, including pseudo-element posters.
    for(const el of [document.documentElement,document.body,...document.body.querySelectorAll('*')]) {
      if(['SCRIPT','STYLE'].includes(el.tagName)) continue;
      const s=getComputedStyle(el),r=el.getBoundingClientRect();
      if(!present(el)||!r.width||!r.height) continue;
      for(const pseudo of ['::before','::after']) {
        const ps=getComputedStyle(el,pseudo);
        if(!['none','normal'].includes(ps.content)) fail('UNPLANNED_OVERLAY');
      }
      if(allowed.has(el)||[...allowed].some(a=>a.contains&&a.contains(el))||el.contains(video)) continue;
      const bg=color(s.backgroundColor);
      if(el.textContent.trim()&&!layout.text_element_ids.some(id=>el.contains(node(id)))||
         s.backgroundImage!=='none'||(bg.length>=3&&(bg[3]??1)>0)||['IMG','SVG','CANVAS','VIDEO'].includes(el.tagName)||['borderTopWidth','borderRightWidth','borderBottomWidth','borderLeftWidth'].some(k=>parseFloat(s[k])>0)||s.boxShadow!=='none') fail('UNPLANNED_OVERLAY');
    }
  };
}
