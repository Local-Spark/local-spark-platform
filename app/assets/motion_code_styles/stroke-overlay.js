// Use inside the scene's absolute seek, on a dedicated graphic layer above the video.
// The renderer owns the SVG and its first shape. The generated scene owns the stroke.
function drawStroke(layerId, curve, color, width, atMs, startMs, endMs) {
  const layer = document.getElementById(layerId);
  if (!layer || layer.localName !== "svg" || !layer.firstElementChild || endMs <= startMs) return;
  layer.firstElementChild.style.fillOpacity = "0";
  let path = layer.querySelector("path[data-gesture]");
  if (!path) {
    path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    path.setAttribute("data-gesture", "");
    layer.appendChild(path);
  }
  const phase = Math.max(0, Math.min(1, (atMs - startMs) / (endMs - startMs)));
  const eased = phase * phase * (3 - 2 * phase);
  path.setAttribute("d", curve);
  path.setAttribute("pathLength", "1");
  path.setAttribute("fill", "none");
  path.setAttribute("stroke", color);
  path.setAttribute("stroke-width", String(width));
  path.setAttribute("stroke-linecap", "round");
  path.setAttribute("stroke-dasharray", "1 1");
  path.setAttribute("stroke-dashoffset", String(1 - eased));
  path.style.visibility = phase ? "visible" : "hidden";
}
