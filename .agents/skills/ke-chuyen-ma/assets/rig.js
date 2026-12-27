// Bộ diễn hoạt dùng chung. Mọi thứ là hàm của thời gian t nên xuất lần nào cũng giống nhau.
window.R = (() => {
  const $ = (id) => document.getElementById(id);
  const cl = (x) => Math.max(0, Math.min(1, x));
  const e = (t, a, d) => { const u = cl((t - a) / d); return u * u * (3 - 2 * u); };
  const back = (t, a, d) => { const u = cl((t - a) / d) - 1; return t < a ? 0 : 1 + 2.7 * u * u * u + 1.7 * u * u; };
  const set = (id, o) => { const n = $(id); if (n) for (const k in o) n.setAttribute(k, o[k]); };
  function scene(id, dur, draw) {
    const tl = gsap.timeline({ paused: true });
    const p = { _t: 0, get t() { return this._t; }, set t(v) { this._t = v; draw(v); } };
    tl.fromTo(p, { t: 0 }, { t: dur, duration: dur, ease: "none" }, 0);
    draw(0);
    window.__timelines = window.__timelines || {};
    window.__timelines[id] = tl;
    return tl;
  }
  // thẻ chữ: mờ dần vào 0,35s
  function card(id, t, a, b = 1e9) {
    const n = $(id); if (!n) return;
    const k = e(t, a, 0.35) * (1 - e(t, b, 0.3));
    n.style.opacity = k; n.style.transform = `translateY(${(1 - e(t, a, 0.35)) * 16}px)`;
  }
  function pop(id, t, a, b = 1e9) {
    const n = $(id); if (!n) return;
    n.style.opacity = t < a ? 0 : 1 - e(t, b, 0.2); n.style.transform = `scale(${0.4 + 0.6 * back(t, a, 0.28)})`;
  }
  // p: tiền tố nhân vật; talk: [mốc bắt đầu, chuỗi đóng mở miệng 12 nhịp/giây]; look: hướng nhìn
  function face(p, t, { talk, look = 0, seed = 0, brow = 0 } = {}) {
    const c = (t + seed * 1.7) % 3.4, bl = c < 0.14 ? Math.abs(c - 0.07) / 0.07 : 1;
    for (const s of ["l", "r"]) set(`${p}-e${s}`, { ry: 1 + 10 * bl, cx: (s === "l" ? -30 : 30) + look * 9 });
    let open = 0;
    if (talk) { const i = Math.floor((t - talk[0]) * 12); open = talk[1][i] && i % 3 !== 2 ? 1 : 0; }
    set(`${p}-mo`, { opacity: open }); set(`${p}-mc`, { opacity: 1 - open });
    set(`${p}-bl`, { transform: `rotate(${brow} -30 -34)` }); set(`${p}-br`, { transform: `rotate(${-brow} 30 -34)` });
    set(`${p}-hd`, { transform: `translate(0 ${Math.sin(t * 1.9 + seed) * 1.6}) rotate(${Math.sin(t * 1.1 + seed) * 1.2})` });
  }
  function waves(s, t, n, y0, gap, amp = 7) {
    for (let i = 0; i < n; i++) {
      let d = ""; const y = y0 + i * gap * (1 + i * 0.12);
      for (let x = -60; x <= 1980; x += 60) d += (d ? "L" : "M") + x + "," + (y + Math.sin(x / (110 + i * 14) + t * (0.9 + i * 0.12) + i * 2) * amp * (0.5 + i * 0.16)).toFixed(1);
      set(`${s}-w${i}`, { d });
    }
  }
  const flick = (t) => 0.9 + 0.05 * Math.sin(t * 7.3) + 0.04 * Math.sin(t * 12.7 + 1) + 0.03 * Math.sin(t * 3.1);
  const fog = (s, t) => { for (let i = 0; i < 3; i++) set(`${s}-f${i}`, { transform: `translate(${Math.sin(t * 0.16 + i * 2) * 120 + t * (i % 2 ? -14 : 14)} 0)` }); };
  const cam = (id, k, ox = 960, oy = 540, dx = 0, dy = 0) => set(id, { transform: `translate(${ox + dx} ${oy + dy}) scale(${k}) translate(${-ox} ${-oy})` });
  return { $, cl, e, back, set, scene, card, pop, face, waves, flick, fog, cam };
})();
