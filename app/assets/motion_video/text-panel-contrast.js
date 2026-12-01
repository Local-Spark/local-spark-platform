function readablePanel(el, scene) {
  const range = document.createRange();
  range.selectNodeContents(el);
  const word = range.getBoundingClientRect();
  if (word.right <= word.left || word.bottom <= word.top) return false;
  const layout = scene.video_layout;
  const surfaces = layout.design.layers.map(layer => ({node: document.getElementById(layer.element_id), layer}));
  surfaces.push({node: document.getElementById(layout.video_element_id)}, {node: document.getElementById(layout.brand_element_id)});
  const visible = surfaces.filter(({node}) => {
    if (!node) return false;
    const s = getComputedStyle(node), r = node.getBoundingClientRect();
    return Number(s.opacity) > 0 && s.display !== 'none' && s.visibility === 'visible' &&
      r.right > word.left && r.left < word.right && r.bottom > word.top && r.top < word.bottom;
  }).sort((a,b) => Number(getComputedStyle(b.node).zIndex) - Number(getComputedStyle(a.node).zIndex));
  const top = visible[0];
  if (!top || top.node.tagName.toLowerCase() !== 'svg' || top.layer.shape !== 'rectangle' ||
      !/^#[0-9a-f]{6}(ff)?$/i.test(top.layer.color) || Number(getComputedStyle(top.node).opacity) !== 1 ||
      (visible[1] && getComputedStyle(top.node).zIndex === getComputedStyle(visible[1].node).zIndex)) return false;
  const r = top.node.getBoundingClientRect();
  if (r.left > word.left || r.right < word.right || r.top > word.top || r.bottom < word.bottom) return false;
  const luminance = rgb => {
    const linear = rgb.map(channel => channel / 255).map(v => v <= .04045 ? v/12.92 : ((v+.055)/1.055)**2.4);
    return .2126*linear[0]+.7152*linear[1]+.0722*linear[2];
  };
  const background = [1,3,5].map(i => parseInt(top.layer.color.slice(i,i+2),16));
  const glyph = getComputedStyle(el).color.match(/[\d.]+/g).slice(0,3).map(Number);
  return (luminance(glyph)+.05)/(luminance(background)+.05) >= 4.5;
}
