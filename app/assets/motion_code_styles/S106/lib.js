// Primitivas de tempo do protocolo code-motion-graphic (docs/code-motion-graphics.md).
// Tudo é função pura de t (segundos). Nada de estado entre quadros, nada de Math.random().
(function (G) {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, u) => a + (b - a) * u;
  const inv = (a, b, x) => clamp((x - a) / (b - a));
  // Mola amortecida em forma fechada (resposta ao degrau), 0 -> 1. w = rad/s, z = amortecimento.
  function spring(t, w = 15, z = 0.84) {
    if (t <= 0) return 0;
    if (z >= 1) { return 1 - Math.exp(-w * t) * (1 + w * t); }
    const wd = w * Math.sqrt(1 - z * z);
    return 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + (z * w / wd) * Math.sin(wd * t));
  }
  const P = { MORPH: [15, 0.84], FAST: [27, 0.86], SLOW: [12.5, 0.9], SOFT: [10, 0.95], CAM: [7.5, 1] };
  const sp = (t, t0, preset = P.MORPH) => spring(t - t0, preset[0], preset[1]);
  // Easing cúbico/quíntico para câmera e trilhos (sem overshoot).
  const easeInOut = (u) => (u < 0.5 ? 16 * u ** 5 : 1 - Math.pow(-2 * u + 2, 5) / 2);
  const easeOut = (u) => 1 - Math.pow(1 - u, 3);
  // Zoom em espaço log: velocidade percebida constante.
  const logLerp = (a, b, u) => Math.exp(lerp(Math.log(a), Math.log(b), u));
  // RNG determinístico por semente.
  function rand(seed) { let x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); }
  G.CM = { clamp, lerp, inv, spring, sp, P, easeInOut, easeOut, logLerp, rand };
})(window);
