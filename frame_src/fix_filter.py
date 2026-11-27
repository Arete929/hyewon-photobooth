import os, re
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '1127', 'index.html')
s = open(P, encoding='utf8').read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)

helper = r"""
  // 캔버스 filter 를 못 쓰는 브라우저(아이폰·아이패드 사파리 등)용 대체: 픽셀을 직접 계산한다
  const NATIVE_FILTER = (() => {
    try {
      const c = document.createElement('canvas'); c.width = c.height = 1; const g = c.getContext('2d');
      if (!('filter' in g)) return false;
      g.filter = 'grayscale(1)'; g.fillStyle = '#f00'; g.fillRect(0, 0, 1, 1);
      const d = g.getImageData(0, 0, 1, 1).data; return Math.abs(d[0] - d[1]) < 12;
    } catch (e) { return false; }
  })();
  function filterPixels(g, w, h, css) {
    if (NATIVE_FILTER || !css || css === 'none') return;
    const ops = [...css.matchAll(/([a-z-]+)\(([-0-9.]+)(deg)?\)/g)].map((m) => [m[1], parseFloat(m[2])]);
    const im = g.getImageData(0, 0, w, h), d = im.data, cl = (v) => (v < 0 ? 0 : v > 255 ? 255 : v);
    for (let i = 0; i < d.length; i += 4) {
      let r = d[i], gg = d[i + 1], b = d[i + 2];
      for (const [op, a] of ops) {
        if (op === 'grayscale' || op === 'sepia' || op === 'saturate' || op === 'hue-rotate') {
          let m;
          if (op === 'grayscale') { const k = 1 - Math.min(1, a); m = [.2126 + .7874 * k, .7152 - .7152 * k, .0722 - .0722 * k, .2126 - .2126 * k, .7152 + .2848 * k, .0722 - .0722 * k, .2126 - .2126 * k, .7152 - .7152 * k, .0722 + .9278 * k]; }
          else if (op === 'sepia') { const k = 1 - Math.min(1, a); m = [.393 + .607 * k, .769 - .769 * k, .189 - .189 * k, .349 - .349 * k, .686 + .314 * k, .168 - .168 * k, .272 - .272 * k, .534 - .534 * k, .131 + .869 * k]; }
          else if (op === 'saturate') { m = [.213 + .787 * a, .715 - .715 * a, .072 - .072 * a, .213 - .213 * a, .715 + .285 * a, .072 - .072 * a, .213 - .213 * a, .715 - .715 * a, .072 + .928 * a]; }
          else { const t = a * Math.PI / 180, c = Math.cos(t), n = Math.sin(t); m = [.213 + c * .787 - n * .213, .715 - c * .715 - n * .715, .072 - c * .072 + n * .928, .213 - c * .213 + n * .143, .715 + c * .285 + n * .140, .072 - c * .072 - n * .283, .213 - c * .213 - n * .787, .715 - c * .715 + n * .715, .072 + c * .928 + n * .072]; }
          const nr = m[0] * r + m[1] * gg + m[2] * b, ng = m[3] * r + m[4] * gg + m[5] * b, nb = m[6] * r + m[7] * gg + m[8] * b;
          r = cl(nr); gg = cl(ng); b = cl(nb);
        } else if (op === 'brightness') { r = cl(r * a); gg = cl(gg * a); b = cl(b * a); }
        else if (op === 'contrast') { r = cl((r - 127.5) * a + 127.5); gg = cl((gg - 127.5) * a + 127.5); b = cl((b - 127.5) * a + 127.5); }
      }
      d[i] = r; d[i + 1] = gg; d[i + 2] = b;
    }
    g.putImageData(im, 0, 0);
  }
"""
rep("  // ---------- camera ----------\n", helper + "\n  // ---------- camera ----------\n")
rep("    c.drawImage(video, (w - dw) / 2, (h - dh) / 2, dw, dh);\n    c.restore();\n",
    "    c.drawImage(video, (w - dw) / 2, (h - dh) / 2, dw, dh);\n    c.restore();\n    filterPixels(c, w, h, fcss);\n")
rep("filter: 'none',", "filter: '기본',")
open(P, 'w', encoding='utf8').write(s)
print('ok')
