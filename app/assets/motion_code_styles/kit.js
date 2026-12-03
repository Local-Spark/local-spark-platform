// _kit/kit.js — kit comum dos estilos code-motion (M2 do plano de 28/09).
// Funções PURAS: nenhuma guarda estado entre quadros; tudo que varia no tempo é função
// explícita de t. Carregar DEPOIS de ../../engine/lib.js:
//   <script src="../_kit/kit.js"></script>
// Mata na origem as classes de defeito dos críticos: texto do CFG estourando (fitText),
// rótulo que some em tema trocado (theme, contraste WCAG ≥ 4,5), entrada nascendo em
// velocidade zero (enterCurve/enter), hold morto (pulse/pulsePx para micro-vida),
// texto em canvas com fonte garantida (loadFonts/canvasText) e fantasma de sub-amostra
// em pixel art (pixelClock).
(function (G) {
  "use strict";

  // ------------------------------------------------------------------ cor
  function hex2rgb(h) {
    h = h.replace("#", "");
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)];
  }
  function rgb2hex(c) {
    return "#" + c.map(function (v) {
      return Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, "0");
    }).join("");
  }
  function mix(a, b, u) {
    var A = hex2rgb(a), B = hex2rgb(b);
    return rgb2hex([A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, A[2] + (B[2] - A[2]) * u]);
  }
  // Luminância relativa WCAG 2.x e razão de contraste (1..21).
  function lum(h) {
    var s = hex2rgb(h).map(function (v) {
      v /= 255;
      return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * s[0] + 0.7152 * s[1] + 0.0722 * s[2];
  }
  function contrast(a, b) {
    var A = lum(a) + 0.05, B = lum(b) + 0.05;
    return A > B ? A / B : B / A;
  }
  // Caminha fg para preto ou branco (a direção com mais contraste sobre bg) até ≥ min.
  function ensureContrast(fg, bg, min) {
    min = min || 4.5;
    if (contrast(fg, bg) >= min) return fg;
    var target = contrast("#000000", bg) >= contrast("#ffffff", bg) ? "#000000" : "#ffffff";
    for (var u = 0.05; u <= 1.0001; u += 0.05) {
      var c = mix(fg, target, u);
      if (contrast(c, bg) >= min) return c;
    }
    return target;
  }
  // theme({paper, ink, accent}) -> todas as cores secundárias derivadas.
  // Garantias (WCAG ≥ 4,5, medido, não estimado):
  //   label    sobre paper   — texto principal de rótulo
  //   soft     sobre paper   — texto secundário (ações, tags, legendas)
  //   onAccent sobre accent  — numeral/texto dentro de chip de acento
  //   onCard   sobre card    — texto dentro de etiqueta/cartão
  // Sem garantia de contraste (não são texto): ghost (preenchimento fantasma),
  // rule (linhas/réguas), card (fundo de etiqueta: paper empurrado para longe da tinta).
  function theme(t) {
    var paper = t.paper, ink = t.ink, accent = t.accent;
    var away = lum(paper) >= lum(ink) ? "#fffdf8" : "#0a0806";
    var th = {
      paper: paper, ink: ink, accent: accent,
      label: ensureContrast(ink, paper, 4.5),
      soft: ensureContrast(mix(ink, paper, 0.34), paper, 4.5),
      ghost: mix(ink, paper, 0.88),
      rule: mix(ink, paper, 0.72),
      card: mix(paper, away, 0.6)
    };
    var pref = null;
    if (contrast(ink, accent) >= 4.5) pref = ink;
    else if (contrast(paper, accent) >= 4.5) pref = paper;
    th.onAccent = pref || ensureContrast(
      contrast("#000000", accent) >= contrast("#ffffff", accent) ? ink : paper, accent, 4.5);
    th.onCard = ensureContrast(ink, th.card, 4.5);
    return th;
  }

  // ------------------------------------------------------------------ texto
  // fitText(el|ctx, maxW, maxLines, minPx, opts) — ajusta por MEDIDA REAL, nunca por chute.
  // DOM:    fitText(el, 800, 2, 24) — busca binária no font-size (começa no computado ou
  //         opts.startPx); mede scrollWidth e conta as caixas de linha reais (Range).
  //         Deixa o el no maior px que cabe; retorna {px, lines, fits}.
  // Canvas: fitText(ctx, 1640, 1, 40, {text, font: "740 {px}px Archivo", startPx: 58,
  //         lineHeight: 1.12}) — quebra gulosa por palavra medida com ctx.measureText;
  //         deixa ctx.font no px escolhido; retorna {px, lines: [..], widest, fits}.
  // fits=false quando nem no minPx coube (ex.: palavra única maior que maxW).
  function countLines(el) {
    var r = document.createRange();
    r.selectNodeContents(el);
    var tops = [];
    Array.prototype.forEach.call(r.getClientRects(), function (rc) {
      if (rc.width > 0 && rc.height > 0 && !tops.some(function (tp) { return Math.abs(tp - rc.top) < rc.height * 0.5; })) {
        tops.push(rc.top);
      }
    });
    return tops.length || 1;
  }
  function fitText(target, maxW, maxLines, minPx, opts) {
    opts = opts || {};
    maxLines = maxLines || 1;
    if (target && target.canvas && target.measureText) {           // CanvasRenderingContext2D
      var ctx = target, text = String(opts.text || "");
      var tpl = opts.font || "{px}px sans-serif";
      var lh = opts.lineHeight || 1.12;
      var startPx = opts.startPx || 48;
      function wrapAt(px) {
        ctx.font = tpl.replace("{px}", px);
        var words = text.split(/\s+/).filter(Boolean), lines = [], cur = "";
        for (var i = 0; i < words.length; i++) {
          var cand = cur ? cur + " " + words[i] : words[i];
          if (ctx.measureText(cand).width <= maxW || !cur) cur = cand;
          else { lines.push(cur); cur = words[i]; }
        }
        if (cur) lines.push(cur);
        var widest = 0;
        lines.forEach(function (l) { widest = Math.max(widest, ctx.measureText(l).width); });
        return { lines: lines, widest: widest,
                 fits: lines.length <= maxLines && widest <= maxW + 0.5 };
      }
      var lo = minPx, hi = Math.max(minPx, startPx), best = null;
      if (wrapAt(hi).fits) best = hi;
      else {
        while (hi - lo > 0.5) {
          var mid = (lo + hi) / 2;
          if (wrapAt(mid).fits) lo = mid; else hi = mid;
        }
        best = Math.floor(lo);
      }
      var w = wrapAt(best);
      return { px: best, lines: w.lines, widest: w.widest, fits: w.fits,
               lineHeight: Math.round(best * lh) };
    }
    var el = target;                                               // elemento DOM
    var cs = getComputedStyle(el);
    var start = opts.startPx || parseFloat(cs.fontSize) || 32;
    function fitsAt(px) {
      el.style.fontSize = px + "px";
      return el.scrollWidth <= maxW + 0.5 && countLines(el) <= maxLines;
    }
    var lo2 = minPx, hi2 = Math.max(minPx, start), chosen;
    if (fitsAt(hi2)) chosen = hi2;
    else {
      while (hi2 - lo2 > 0.5) {
        var m2 = (lo2 + hi2) / 2;
        if (fitsAt(m2)) lo2 = m2; else hi2 = m2;
      }
      chosen = Math.floor(lo2);
    }
    var ok = fitsAt(chosen);
    return { px: chosen, lines: countLines(el), fits: ok };
  }

  // loadFonts(["660 42px Archivo", ...]) -> Promise; chamar UMA vez antes do primeiro
  // seek/desenho (setup), nunca dentro de seek. canvasText assume fonte já carregada.
  function loadFonts(specs) {
    return Promise.all((specs || []).map(function (s) { return document.fonts.load(s); }))
      .then(function () { return document.fonts.ready; });
  }
  // canvasText(ctx, texto, x, y, {font, color, align, baseline, tracking, maxW}) —
  // desenha e retorna a largura. tracking em em (ex.: 0.08); maxW opcional encolhe
  // horizontalmente via scale para nunca passar (último recurso; prefira fitText).
  function canvasText(ctx, text, x, y, o) {
    o = o || {};
    ctx.save();
    if (o.font) ctx.font = o.font;
    if (o.color) ctx.fillStyle = o.color;
    ctx.textAlign = "left";
    ctx.textBaseline = o.baseline || "alphabetic";
    var px = parseFloat(ctx.font) || 16;
    var track = (o.tracking || 0) * px;
    var chars = String(text).split("");
    var wsum = 0, widths = chars.map(function (ch) {
      var w = ctx.measureText(ch).width;
      wsum += w;
      return w;
    });
    var total = wsum + track * Math.max(0, chars.length - 1);
    var scale = o.maxW && total > o.maxW ? o.maxW / total : 1;
    var x0 = x;
    if ((o.align || "left") === "center") x0 = x - (total * scale) / 2;
    if (o.align === "right") x0 = x - total * scale;
    if (scale !== 1) { ctx.translate(x0, y); ctx.scale(scale, 1); x0 = 0; y = 0; }
    var cx = x0;
    for (var i = 0; i < chars.length; i++) {
      ctx.fillText(chars[i], cx, y);
      cx += widths[i] + track;
    }
    ctx.restore();
    return total * scale;
  }

  // ------------------------------------------------------------------ tempo
  // enterCurve(u): entrada que JÁ NASCE em velocidade (derivada 3 em u=0, assenta em 1).
  // Nunca usar easeInOut para entrada de elemento — nasce parado e cheira a template.
  function enterCurve(u) {
    u = Math.min(1, Math.max(0, u));
    return 1 - Math.pow(1 - u, 3);
  }
  // enter(t, t0, dur): progresso 0..1 da entrada começando em t0.
  function enter(t, t0, dur) {
    return enterCurve((t - t0) / Math.max(1e-6, dur));
  }
  // Holds de leitura: alvo 15–20 quadros (0,60–0,80 s a 25 fps). holdSpan devolve o
  // intervalo [t0, t0+q/fps] para agendar o próximo movimento SEM criar hold morto >20 q.
  var HOLD_MIN_Q = 15, HOLD_MAX_Q = 20;
  function holdSpan(t0, q, fps) {
    fps = fps || 25;
    q = Math.max(HOLD_MIN_Q, Math.min(HOLD_MAX_Q, q || HOLD_MAX_Q));
    return [t0, t0 + q / fps];
  }
  // Micro-vida para holds mais longos que 20 q (o hold segue calmo, mas nenhum par de
  // quadros fica idêntico): pulse dá um fator 0..1 (co-seno, período em s) para alfa,
  // e pulsePx um deslocamento senoidal em px para raio/posição. Fases complementares:
  // quando um está parado o outro está na velocidade máxima.
  function pulse(t, period, lo, hi) {
    period = period || 1.12;
    lo = lo === undefined ? 0.62 : lo;
    hi = hi === undefined ? 1 : hi;
    return lo + (hi - lo) * (0.5 + 0.5 * Math.cos(2 * Math.PI * t / period));
  }
  function pulsePx(t, amp, period) {
    period = period || 1.12;
    return (amp === undefined ? 10 : amp) * Math.sin(2 * Math.PI * t / period);
  }
  // pixelClock(t, fps): relógio quantizado ao quadro da ARTE (ex.: 12 fps "on twos").
  // As sub-amostras do obturador caem no mesmo tique -> pixel art sem fantasma de blur.
  function pixelClock(t, fps) {
    fps = fps || 12;
    return Math.floor(t * fps + 1e-6) / fps;
  }

  G.KIT = {
    hex2rgb: hex2rgb, rgb2hex: rgb2hex, mix: mix, lum: lum, contrast: contrast,
    ensureContrast: ensureContrast, theme: theme,
    fitText: fitText, loadFonts: loadFonts, canvasText: canvasText,
    enterCurve: enterCurve, enter: enter, holdSpan: holdSpan,
    pulse: pulse, pulsePx: pulsePx, pixelClock: pixelClock,
    HOLD_MIN_Q: HOLD_MIN_Q, HOLD_MAX_Q: HOLD_MAX_Q
  };
})(window);
