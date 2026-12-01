function installPersonMaskV2(payload, boot) {
  const fail = (code) => { throw new Error('MOTION_PERSON_MASK_' + code); };
  const images = new Map();
  const canvas = document.createElement('canvas');
  canvas.width = payload.timeline.width;
  canvas.height = payload.timeline.height;
  const apply = async (video, on) => {
    if (!video) return;
    if (on) {
      const t = payload.timeline;
      const index = Math.min(t.frame_count - 1, Math.max(0, Math.floor(video.currentTime * t.fps)));
      const ordinal = Math.floor(index / (t.columns * t.rows));
      const url = '/' + t.sheets[ordinal];
      if (!images.has(url)) {
        const image = new Image(); image.src = url;
        await image.decode(); images.set(url, image);
      }
      const slot = index % (t.columns * t.rows);
      const ctx = canvas.getContext('2d');
      ctx.clearRect(0, 0, t.width, t.height);
      ctx.drawImage(images.get(url), (slot % t.columns) * t.width,
        Math.floor(slot / t.columns) * t.height, t.width, t.height, 0, 0, t.width, t.height);
      video.style.maskImage = 'url("' + canvas.toDataURL('image/png') + '")';
      video.style.webkitMaskImage = video.style.maskImage;
      video.style.maskMode = 'alpha';
      video.style.webkitMaskMode = 'alpha';
      video.style.maskSize = 'cover';
      video.style.maskPosition = 'center';
      video.style.webkitMaskSize = '100% 100%';
    } else {
      video.style.maskImage = '';
      video.style.webkitMaskImage = '';
      video.style.maskMode = '';
      video.style.webkitMaskMode = '';
      video.style.maskSize = '';
      video.style.webkitMaskSize = '';
    }
  };
  const clearAll = () => {
    for (const scene of payload.scenes) {
      if (!scene.video_element_id) continue;
      apply(document.getElementById(scene.video_element_id), false);
    }
  };
  boot();
  const prior = window.seek;
  window.seek = async function(ms) {
    clearAll();
    await prior(ms);
    const scene = payload.scenes.find(s => ms >= s.start_ms && ms < s.end_ms)
      || payload.scenes.find(s => ms === s.end_ms);
    if (!scene || scene.format !== 'M02' || !scene.video_element_id) return;
    const video = document.getElementById(scene.video_element_id);
    if (!video) fail('VIDEO_MISSING');
    await apply(video, true);
    const region = scene.protected_region;
    if (!region) fail('REGION_MISSING');
    const vr = video.getBoundingClientRect();
    const cx = vr.left + (region.x + region.width / 2) * vr.width;
    const cy = vr.top + (region.y + region.height / 2) * vr.height;
    for (const id of scene.text_element_ids) {
      const node = document.getElementById(id);
      if (!node) continue;
      const style = getComputedStyle(node);
      if (style.display === 'none' || Number(style.opacity) < 0.95) continue;
      const tr = node.getBoundingClientRect();
      const tx = (tr.left + tr.right) / 2;
      const ty = (tr.top + tr.bottom) / 2;
      const inside = tx >= vr.left + region.x * vr.width
        && tx <= vr.left + (region.x + region.width) * vr.width
        && ty >= vr.top + region.y * vr.height
        && ty <= vr.top + (region.y + region.height) * vr.height;
      if (!inside) continue;
      const old = node.style.pointerEvents;
      const vold = video.style.pointerEvents;
      node.style.pointerEvents = 'none';
      video.style.pointerEvents = 'auto';
      const top = document.elementFromPoint(cx, cy);
      node.style.pointerEvents = old;
      video.style.pointerEvents = vold;
      if (top !== video && !video.contains(top)) fail('OCCLUSION');
    }
  };
}
