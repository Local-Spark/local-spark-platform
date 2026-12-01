function installCreativeGalleryV1(brief, plan) {
  const fail = () => { throw new Error('MOTION_CREATIVE_BRIEF_DRIFT'); };
  const palette = Object.values(brief.palette.roles).map(value => value.slice(0, 7).toLowerCase());
  const rgb = value => {
    const match = /^rgba?\(\s*(\d+)[, ]+\s*(\d+)[, ]+\s*(\d+)/.exec(value);
    return match ? '#' + match.slice(1).map(n => Number(n).toString(16).padStart(2, '0')).join('') : value.toLowerCase();
  };
  const fonts = [brief.typography.display, brief.typography.body];
  // Overlay glyphs are #FFFFFF (RGB≥240) by the readable-overlay contract.
  // Kit bg/ink/accent stay valid for chrome; other colors are still drift.
  const readableGlyph = hex => {
    const match = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/.exec(hex);
    return !!match && [1, 2, 3].every(i => parseInt(match[i], 16) >= 240);
  };
  const prior = window.seek;
  window.seek = async function(t) {
    await prior(t);
    const ms = t;
    for (const scene of plan.scenes) {
      if (ms < scene.start_ms || ms >= scene.end_ms) continue;
      for (const item of scene.elements) {
        if (item.role !== 'text') continue;
        const node = document.getElementById(item.id);
        if (!node) fail();
        const style = getComputedStyle(node);
        if (style.display === 'none' || Number(style.opacity) < 0.95) continue;
        const font = style.fontFamily.split(',')[0].trim().replace(/['"]/g, '');
        const color = rgb(style.color);
        if (!fonts.includes(font) || !(palette.includes(color) || readableGlyph(color))) fail();
        const scale = document.documentElement.clientWidth / 1080;
        if (parseFloat(style.fontSize) + 0.1 < brief.typography.min_readable_px * scale) fail();
      }
    }
  };
}
