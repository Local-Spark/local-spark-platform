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
  // Valor que muda de alvo várias vezes SEM reiniciar a mola: soma de uma mola por mudança, cada uma
  // a partir do seu instante. Contínuo, determinístico e sem simular quadros anteriores.
  // track(t, 0, [{t:1, to:300}, {t:1.4, to:120, preset:P.FAST}])  (preset = [w, z])
  function track(t, from, changes, preset) {
    let v = from, prev = from;
    for (const c of changes) {
      const p = c.preset || preset || [15, 0.84];
      v += (c.to - prev) * spring(t - c.t, p[0], p[1]); prev = c.to;
    }
    return v;
  }
  // Easing cúbico/quíntico para câmera e trilhos (sem overshoot).
  const easeInOut = (u) => (u < 0.5 ? 16 * u ** 5 : 1 - Math.pow(-2 * u + 2, 5) / 2);
  const easeOut = (u) => 1 - Math.pow(1 - u, 3);
  // Zoom em espaço log: velocidade percebida constante.
  const logLerp = (a, b, u) => Math.exp(lerp(Math.log(a), Math.log(b), u));
  // RNG determinístico por semente.
  function rand(seed) { let x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); }
  G.CM = { clamp, lerp, inv, spring, sp, P, track, easeInOut, easeOut, logLerp, rand };
})(window);
