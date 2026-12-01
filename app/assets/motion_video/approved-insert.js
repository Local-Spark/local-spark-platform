function installApprovedInsert(asset, start, end, blend) {
  const baseSeek = window.seek;
  const clip = document.createElement('video');
  clip.preload = 'auto';
  clip.muted = true;
  clip.playsInline = true;
  const loaded = new Promise((resolve, reject) => {
    clip.addEventListener('loadeddata', resolve, {once:true});
    clip.addEventListener('error', () => reject(new Error('MOTION_INSERT_MEDIA_INVALID')), {once:true});
  });
  clip.src = asset;
  const surface = document.createElement('canvas');
  surface.width = innerWidth;
  surface.height = innerHeight;
  surface.style.cssText = 'position:fixed;inset:0;z-index:2147483647;pointer-events:none;';
  const ctx = surface.getContext('2d');
  window.seek = async function(ms) {
    surface.remove();
    await baseSeek(ms);
    const frame = Math.round(ms * 30 / 1000);
    if (frame < start || frame >= end) return;
    await loaded;
    if (clip.videoWidth !== surface.width || clip.videoHeight !== surface.height || clip.duration * 30 + .01 < end-start)
      throw new Error('MOTION_INSERT_MEDIA_INVALID');
    const t = (frame-start+.1)/30;
    if (Math.abs(clip.currentTime-t) > .0001) {
      const seeked = new Promise(resolve => clip.addEventListener('seeked', resolve, {once:true}));
      clip.currentTime = t;
      await seeked;
    }
    ctx.drawImage(clip,0,0);
    surface.style.opacity = String(blend ? Math.min(1,(end-frame)/blend) : 1);
    document.body.appendChild(surface);
  };
}
