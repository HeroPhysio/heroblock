# iOS kimliği: Android oyun dosyasından (index.html) yalnızca App Store paketinde kullanılan index-ios.html üretir.
# Android dosyası değişmez. Kullanım: python3 yama_ios.py index.html index-ios.html
import os
import sys

kaynak, hedef = sys.argv[1], sys.argv[2]
s = open(kaynak, encoding='utf-8').read()
BURADA = os.path.dirname(os.path.abspath(__file__))


def degis(eski, yeni, adet=1):
    global s
    n = s.count(eski)
    if n != adet:
        raise SystemExit('Eşleşme sayısı %d (beklenen %d): %r' % (n, adet, eski[:120]))
    s = s.replace(eski, yeni)


# ---------------------------------------------------------------- 1. Açılış: gece sınıfı, tema rengi, iOS stilleri
degis("document.documentElement.classList.add('arena');\n</script>",
      "document.documentElement.classList.add('arena');\n"
      "// iOS kimliği: varsayılan zemin Gece İndigosu; yalnızca Tema Vitrini'nde KLASİK MAVİ sabitlendiyse eski mavi arena\n"
      "(function () { var z = ''; try { z = localStorage.getItem('blokKahramani.iosZemin') || ''; } catch (e) { /* depolama kapalı */ }\n"
      "  if (z.indexOf('mavi') < 0) document.documentElement.classList.add('gece'); })();\n"
      "</script>")
degis('<meta name="theme-color" content="#1d4ed8">', '<meta name="theme-color" content="#0b0a1d">')
css = open(os.path.join(BURADA, 'ios_css.css'), encoding='utf-8').read()
degis('</head>', css + '</head>')

# ---------------------------------------------------------------- 2. Temalar: GECE İNDİGOSU varsayılan (0), KLASİK MAVİ ikinci zemin
ESKI_NEON = """    { name: 'NEON KAHRAMAN', blocks: null,
      bg: { base: '#050817', top: '#070b22', bottom: '#03050e', glowTop: '43,110,255', glowBottom: '255,165,40', glowL: '24,212,242', glowR: '110,112,255' },
      halo: '43,120,255', fill: '#0a1335', panel: ['#0f1c4b', '#070d28'], frame: ['95,215,255', '50,110,255', '255,197,49'],
      cell: [['#13224f', '#0c1738'], ['#111e4a', '#0a1433']], cellLine: '120,175,255', bracket: '#ffc531',
      stars: ['#a6cdff', '#ffd76a'], tray: ['16,30,80', '8,14,40'], trayLine: '92,160,255' },
"""
GECE = """    // iOS varsayılanı: GECE İNDİGOSU (obsidyen tahta, altın çerçeve; bloklar oyunun özgün parlak renkleri)
    { name: 'GECE İNDİGOSU', blocks: null, gece: true,
      bg: { base: '#0b0a1d', top: '#15112f', bottom: '#06050f', glowTop: '124,96,255', glowBottom: '232,182,84', glowL: '92,70,220', glowR: '232,182,84' },
      halo: '232,182,84', haloA: 0.34, fill: '#0e0c22', panel: ['#1a1636', '#0c0a1d'], frame: ['255,226,150', '214,160,60', '150,104,24'],
      cell: [['#1d1a3d', '#151231'], ['#1a1737', '#12102b']], cellLine: '232,190,110', cellLineA: 0.08, bracket: '#e8be64', bracketA: 0.7,
      stars: ['#d9cfff', '#ffe7a6'], tray: ['32,28,66', '14,12,30'], trayA: [0.62, 0.48], trayLine: '232,190,110', trayLineA: [0.34, 0.16] },
"""
degis(ESKI_NEON, GECE)
degis("  THEMES.forEach(t => { t.palette = t.blocks ? t.blocks.map(h => yumusat(deriveColor(h))) : PALETTE0; });\n",
      "  // iOS: KLASİK MAVİ = Android'deki varsayılan görünüm (NEON KAHRAMAN tahtası, mavi arena zemini). Tema Vitrini'nde tema 0'ın\n"
      "  // ikinci zemini olarak seçilir (sunucudaki tema numaraları değişmez). iosMavi: KLASİK MAVİ sabitli mi; geceAktif: gece kimliği\n"
      "  const THEME_MAVI = Object.assign({ name: 'KLASİK MAVİ', blocks: null, mavi: true,\n"
      "      onizle: { top: '#1d4ed8', base: '#2563eb', bottom: '#3b82f6', glowTop: '191,219,254' } },\n"
      "    { bg: { base: '#050817', top: '#070b22', bottom: '#03050e', glowTop: '43,110,255', glowBottom: '255,165,40', glowL: '24,212,242', glowR: '110,112,255' },\n"
      "      halo: '43,120,255', fill: '#0a1335', panel: ['#0f1c4b', '#070d28'], frame: ['95,215,255', '50,110,255', '255,197,49'],\n"
      "      cell: [['#13224f', '#0c1738'], ['#111e4a', '#0a1433']], cellLine: '120,175,255', bracket: '#ffc531',\n"
      "      stars: ['#a6cdff', '#ffd76a'], tray: ['16,30,80', '8,14,40'], trayLine: '92,160,255' });\n"
      "  var iosMavi, geceAktif = true;\n"
      "  THEMES.forEach(t => { t.palette = t.blocks ? t.blocks.map(h => yumusat(deriveColor(h))) : PALETTE0; });\n"
      "  THEME_MAVI.palette = PALETTE0;\n")
degis("const TEMA_EN = ['NEON HERO',", "const TEMA_EN = ['NIGHT INDIGO',")
degis("  const TH = k => (LIGHT ? THEMES_LIGHT : THEMES)[k];\n",
      "  // iOS gece zemini: üstte indigo, altta altın ışık\n"
      "  const GECE_ZEMIN = 'radial-gradient(120% 60% at 50% -10%, rgba(124, 96, 255, .34), transparent 62%), radial-gradient(90% 45% at 50% 112%, rgba(214, 160, 60, .22), transparent 64%),'\n"
      "    + ' radial-gradient(60% 40% at -10% 50%, rgba(88, 64, 210, .22), transparent 70%), radial-gradient(60% 40% at 110% 46%, rgba(214, 160, 60, .12), transparent 70%),'\n"
      "    + ' linear-gradient(170deg, #15112f 0%, #0d0b22 48%, #07060f 100%) #0b0a1d';\n"
      "  const TH = k => (k === 0 && iosMavi ? THEME_MAVI : (LIGHT ? THEMES_LIGHT : THEMES)[k]);\n"
      "  function temaAdiEtkin(k) { return k === 0 && iosMavi ? yaz('iosMaviAd') : temaAdi(k); }\n")
degis("    if (ARENA) return ARENA_ZEMIN;\n",
      "    if (ARENA && t === THEME_MAVI) return ARENA_ZEMIN;\n"
      "    if (ARENA && t === THEMES[0]) return GECE_ZEMIN;   // iOS: diğer temalar kendi koyu zeminleriyle\n")
degis("  const temaKaydet = () => store.set(K_TEMA, { sabit: TEMA.sabit, satin: Array.from(TEMA.satin).sort((a, b) => a - b), gorulen: TEMA.gorulen });\n",
      "  const K_IOS_ZEMIN = 'blokKahramani.iosZemin';   // iOS: 'mavi' yalnızca KLASİK MAVİ sabitliyken (açılıştaki ilk boyama da buna bakar)\n"
      "  const temaKaydet = () => {\n"
      "    store.set(K_TEMA, { sabit: TEMA.sabit, satin: Array.from(TEMA.satin).sort((a, b) => a - b), gorulen: TEMA.gorulen });\n"
      "    if (TEMA.sabit !== 0 && iosMavi) { iosMavi = false; themeIdx = -1; }   // KLASİK MAVİ bırakıldı: zemin (aynı numara olsa da) yeniden uygulanır\n"
      "    store.set(K_IOS_ZEMIN, iosMavi ? 'mavi' : 'gece');\n"
      "  };\n"
      "  iosMavi = TEMA.sabit === 0 && store.get(K_IOS_ZEMIN, 'gece') === 'mavi';\n")

# setTheme: gece sınıfı ve tarayıcı rengi
degis("    themeIdx = k;\n    const T = TH(k), anim = animated && !REDUCED;\n",
      "    themeIdx = k;\n    const T = TH(k), anim = animated && !REDUCED;\n"
      "    geceAktif = T !== THEME_MAVI;   // iOS: KLASİK MAVİ dışındaki her zeminde gece kimliği (menüler, üst panel, levha)\n"
      "    document.documentElement.classList.toggle('gece', geceAktif);\n")
degis("    if (metaTheme) metaTheme.setAttribute('content', ARENA ? '#1d4ed8' : T.bg.base);",
      "    if (metaTheme) metaTheme.setAttribute('content', ARENA && !geceAktif ? '#1d4ed8' : T.bg.base);")

# drawBg: gecede seyrek yıldızlar, koyu cam levha (temanın vurgu renginde ince kenar), koyu raf
degis("    const n = T.light || ARENA ? 0 : Math.round(clamp((L.W * L.H) / 9000, 40, 140)), hd = L.hud;",
      "    const n = T.light || (ARENA && !geceAktif) ? 0 : Math.round(clamp((L.W * L.H) / 9000, 40, 140) * (ARENA ? 0.5 : 1)), hd = L.hud;")
degis("      g.shadowColor = 'rgba(14, 34, 110, .38)';", "      g.shadowColor = geceAktif ? 'rgba(0, 0, 0, .55)' : 'rgba(14, 34, 110, .38)';")
degis("      g.fillStyle = 'rgba(255, 255, 255, .22)';\n      rr(g, px, py, ps, ps, pr); g.fill();",
      "      g.fillStyle = geceAktif ? 'rgba(9, 8, 24, .6)' : 'rgba(255, 255, 255, .22)';\n      rr(g, px, py, ps, ps, pr); g.fill();")
degis("      pg.addColorStop(0, 'rgba(255, 255, 255, .34)'); pg.addColorStop(1, 'rgba(255, 255, 255, .14)');",
      "      pg.addColorStop(0, geceAktif ? 'rgba(255, 255, 255, .08)' : 'rgba(255, 255, 255, .34)'); pg.addColorStop(1, geceAktif ? 'rgba(255, 255, 255, .015)' : 'rgba(255, 255, 255, .14)');")
degis("      g.lineWidth = Math.max(1.5, cs * 0.04); g.strokeStyle = 'rgba(255, 255, 255, .7)';",
      "      g.lineWidth = Math.max(1.5, cs * 0.04); g.strokeStyle = geceAktif ? rgbaOf(T.bracket, 0.38) : 'rgba(255, 255, 255, .7)';")
degis("    const tA = T.trayA || [0.42, 0.25], tL = ARENA ? [0.6, 0.35] : T.trayLineA || [0.14, 0.08], tC = ARENA ? ['255,255,255', '255,255,255'] : T.tray, tLn = ARENA ? '255,255,255' : T.trayLine;\n"
      "    gr.addColorStop(0, 'rgba(' + tC[0] + ',' + (ARENA ? 0.24 : tA[0]) + ')');\n"
      "    gr.addColorStop(1, 'rgba(' + tC[1] + ',' + (ARENA ? 0.1 : tA[1]) + ')');",
      "    const AR = ARENA && !geceAktif;   // iOS: gecede raf temanın koyu tonlarında\n"
      "    const tA = T.trayA || [0.42, 0.25], tL = AR ? [0.6, 0.35] : T.trayLineA || [0.14, 0.08], tC = AR ? ['255,255,255', '255,255,255'] : T.tray, tLn = AR ? '255,255,255' : T.trayLine;\n"
      "    gr.addColorStop(0, 'rgba(' + tC[0] + ',' + (AR ? 0.24 : tA[0]) + ')');\n"
      "    gr.addColorStop(1, 'rgba(' + tC[1] + ',' + (AR ? 0.1 : tA[1]) + ')');")

# ---------------------------------------------------------------- 3. Tema Vitrini: KLASİK MAVİ kartı
degis("    TM.kartlar = THEMES.map((T, k) => { const d = kart({ tm: k }, k > 0); l.appendChild(d); return d; });\n",
      "    TM.kartlar = THEMES.map((T, k) => { const d = kart({ tm: k }, k > 0); l.appendChild(d); return d; });\n"
      "    // iOS: GECE İNDİGOSU'nun hemen ardında KLASİK MAVİ (aynı tema numarası, ikinci zemin; her zaman açık)\n"
      "    TM.kartlar[0].dataset.zemin = 'gece';\n"
      "    TM.mavi = kart({ tm: 0, zemin: 'mavi' }, false);\n"
      "    l.insertBefore(TM.mavi, TM.kartlar[1]);\n")
degis("  function temaOnizle(cv, k) {\n    const css = 112, d = Math.min(window.devicePixelRatio || 1, 2), T = THEMES[k], n = 5,",
      "  function temaOnizle(cv, k, TT) {\n    const css = 112, d = Math.min(window.devicePixelRatio || 1, 2), T = TT || THEMES[k], B = T.onizle || T.bg, n = 5,")
degis("    gr.addColorStop(0, T.bg.top); gr.addColorStop(0.55, T.bg.base); gr.addColorStop(1, T.bg.bottom);\n    g.fillStyle = gr; g.fillRect(0, 0, css, css);\n    gr = g.createRadialGradient(css / 2, -css * 0.1, 0, css / 2, -css * 0.1, css * 0.9);\n"
      "    gr.addColorStop(0, 'rgba(' + T.bg.glowTop + ',0.5)'); gr.addColorStop(1, 'rgba(' + T.bg.glowTop + ',0)');",
      "    gr.addColorStop(0, B.top); gr.addColorStop(0.55, B.base); gr.addColorStop(1, B.bottom);\n    g.fillStyle = gr; g.fillRect(0, 0, css, css);\n    gr = g.createRadialGradient(css / 2, -css * 0.1, 0, css / 2, -css * 0.1, css * 0.9);\n"
      "    gr.addColorStop(0, 'rgba(' + B.glowTop + ',0.5)'); gr.addColorStop(1, 'rgba(' + B.glowTop + ',0)');")
degis("    TM.kartlar.forEach((d, k) => temaOnizle(d.querySelector('canvas'), k));\n",
      "    TM.kartlar.forEach((d, k) => temaOnizle(d.querySelector('canvas'), k));\n"
      "    if (TM.mavi) temaOnizle(TM.mavi.querySelector('canvas'), 0, THEME_MAVI);\n")
degis("    $('tmOtoAlt').textContent = oto ? yaz('tmOtoAcik') : yaz('tmOtoKapali', temaAdi(sabit));",
      "    $('tmOtoAlt').textContent = oto ? yaz('tmOtoAcik') : yaz('tmOtoKapali', temaAdiEtkin(sabit));")
degis("      const acik = temaAcik(k), secili = !oto && sabit === k, durum = secili ? 'secili' : acik ? 'acik' : 'kilitli';",
      "      const acik = temaAcik(k), secili = !oto && sabit === k && !(k === 0 && iosMavi), durum = secili ? 'secili' : acik ? 'acik' : 'kilitli';")
degis("    TM.bloklar.forEach(d => {\n      const id = d.dataset.bt, acik = blokAcik(id), secili = blokTema === id;",
      "    if (TM.mavi) {\n"
      "      const d = TM.mavi, secili = !oto && sabit === 0 && !!iosMavi, ad = yaz('iosMaviAd');\n"
      "      d.dataset.durum = secili ? 'secili' : 'acik';\n"
      "      d.querySelector('.tm-ad').textContent = ad;\n"
      "      d.querySelector('.tm-kosul').textContent = secili ? yaz('tmSecili') : yaz('tmSec');\n"
      "      d.querySelector('.tm-kilit').hidden = true;\n"
      "      d.querySelector('.tm-tik').hidden = !secili;\n"
      "      d.querySelector('.tm-yeni').hidden = true;\n"
      "      d.querySelector('.tm-onizle').setAttribute('aria-label', yaz('tmKartAria', ad, secili ? yaz('tmDurumSecili') : yaz('tmDurumAcik')));\n"
      "    }\n"
      "    TM.bloklar.forEach(d => {\n      const id = d.dataset.bt, acik = blokAcik(id), secili = blokTema === id;")
degis("  function temaSabitle(k) {\n",
      "  // iOS: GECE İNDİGOSU ile KLASİK MAVİ aynı tema numarasının (0) iki zemini; dokunulan sabitlenir\n"
      "  function iosZeminSec(mavi) {\n"
      "    if (temaSabit() === 0 && !!iosMavi === mavi) return;\n"
      "    iosMavi = mavi;\n"
      "    TEMA.sabit = 0;\n"
      "    temaKaydet();\n"
      "    themeIdx = -1;   // aynı tema numarası: zemin zorla yeniden uygulanır\n"
      "    temaUygula();\n"
      "    Sound.pick();\n"
      "    temaPencereCiz();\n"
      "    announce(yaz('tmSecildi', temaAdiEtkin(0)));\n"
      "  }\n"
      "  function temaSabitle(k) {\n")
degis("    const kart = e.target.closest && e.target.closest('.tm-kart');\n    if (!kart) return;\n    const k = +kart.dataset.tm;\n",
      "    const kart = e.target.closest && e.target.closest('.tm-kart');\n    if (!kart) return;\n"
      "    if (kart.dataset.zemin) { iosZeminSec(kart.dataset.zemin === 'mavi'); return; }\n"
      "    const k = +kart.dataset.tm;\n")

# ---------------------------------------------------------------- 4. Ana menü: MACERA büyük birincil; altında DÜELLO ve KLASİK
i0 = s.index('    <button id="btnStart" class="btn btn-primary btn-ico" type="button">')
i1 = s.index('    <div class="mc-sira">', i0)
i2 = s.index('    <div class="dl-sira">', i1)
i3 = s.index('    <div class="menu-cift">', i2)
start, macera, duello = s[i0:i1], s[i1:i2], s[i2:i3]
assert start.count('\n') == 1 and 'btnStartYazi' in start, start
assert 'btnMacera' in macera and 'btnDuello' in duello and 'dlKuralBtn' in duello
duello = duello.replace('<span data-t="duelloBaslat">DÜELLO BAŞLAT</span>', '<span data-t="iosDuello">DÜELLO</span>')
assert 'iosDuello' in duello
s = s[:i0] + macera + '    <div class="ios-ikili">\n' + duello + start + '    </div>\n' + s[i3:]
degis('<span id="btnStartYazi">KLASİK OYNA</span>', '<span id="btnStartYazi">KLASİK</span>')
degis("    r.textContent = n ? yaz('mcBolum', n) : yaz('maceraBitti');", "    r.textContent = n ? yaz('iosBolum', n) : yaz('maceraBitti');")

# ---------------------------------------------------------------- 5. Üst panel (HUD)
KALKAN = ('<svg viewBox="0 0 24 26" aria-hidden="true"><path class="lr-dis" d="M12 1.2 2.6 4.6v7c0 5.8 3.9 10.8 9.4 12.2 5.5-1.4 9.4-6.4 9.4-12.2v-7z"/>'
          '<path class="lr-ic" d="M12 4 5.4 6.4v5.3c0 4.3 2.8 8.1 6.6 9.3 3.8-1.2 6.6-5 6.6-9.3V6.4z"/>'
          '<path class="lr-yildiz" d="m12 7.6 1.6 3.3 3.6.5-2.6 2.5.6 3.6-3.2-1.7-3.2 1.7.6-3.6-2.6-2.5 3.6-.5z"/></svg>')
assert KALKAN in s
ALEV = ('<svg class="ios-alev" viewBox="0 0 24 24" aria-hidden="true"><path d="M12.6 2.4c.5 3.1-1 4.9-2.6 6.6-1.6 1.7-3.3 3.5-3.3 6.4A5.3 5.3 0 0 0 12 20.6a5.3 5.3 0 0 0 5.3-5.2c0-2.3-1.1-3.7-2-4.9.1 1.5-.4 2.6-1.4 3.2.6-3.8-.4-8.1-1.3-11.3z" fill="currentColor"/>'
        '<path d="M12.2 11.2c.2 1.6-.6 2.5-1.4 3.4-.7.8-1.3 1.6-1.3 2.8a2.6 2.6 0 0 0 5.2 0c0-1.2-.6-2-1.2-2.7 0 .7-.3 1.2-.8 1.5.2-1.9-.1-3.5-.5-5z" fill="#fff3c4" opacity=".6"/></svg>')
degis('<div id="hud">\n  <div class="hud-title" aria-hidden="true">',
      '<div id="hud">\n'
      '  <div id="iosPanel" aria-hidden="true"></div>\n'
      '  <div id="iosProfil" class="ios-profil" data-lig="0" aria-hidden="true"><span id="iosRozet" class="lig-rozet" data-lig="0">' + KALKAN + '</span>'
      '<span class="ios-kim"><b id="iosAd">OYUNCU</b><small id="iosLig">BRONZ</small></span></div>\n'
      '  <div id="iosCoin" class="ios-coin" aria-hidden="true"><i class="coin-ikon"></i><b id="iosCoinSayi">—</b></div>\n'
      '  <div id="iosCubuk" class="ios-cubuk" data-tur="sarj" aria-hidden="true">' + ALEV + '<span id="iosCubukEtiket" class="ios-etiket">ATEŞ</span>'
      '<span class="ios-iz"></span><b id="iosCubukSayi" class="ios-sayi">0/4</b></div>\n'
      '  <div class="hud-title" aria-hidden="true">')
# REKOR etiketinde taç yok (rekor ortada, sade)
degis('    <div class="hud-label"><svg viewBox="-11 -9 22 16" aria-hidden="true"><path d="M-9 6L-10 -5L-4 0L0 -8L4 0L10 -5L9 6Z"/></svg><span data-t="rekor">REKOR</span></div>',
      '    <div class="hud-label"><span data-t="rekor">REKOR</span></div>')
degis("const FP = 0.026, HUD_K = 0.255, G1 = 0.045,", "const FP = 0.026, HUD_K = 0.31, G1 = 0.06,")
degis("""  function hudRows() {
    const u = L.bs, h = L.hud;
    const off = Math.max(0, (h.h - u * HUD_K) / 2);
    return { a: h.y + off + u * 0.06, b: h.y + off + u * 0.18 };
  }""", """  // iOS üst paneli için gereken yükseklik (tahta boyu b): düğme sırası, skor etiketi, skor (en az b × 0,078) ve çubuk
  function hudGerek(b) {
    const bsz = Math.round(clamp(b * 0.105, 36, 50)), fe = Math.max(9.5, b * 0.029), ch = Math.max(6, b * 0.02);
    return 3 + bsz + Math.max(4, b * 0.016) + fe + 3 + Math.max(3.5, b * 0.012) + ch + 2 + b * 0.078;
  }
  function hudKat(b) { return Math.max(HUD_K, hudGerek(b) / Math.max(1, b)); }
  function hudRows() {
    const u = L.bs, h = L.hud, bsz = Math.round(clamp(u * 0.105, 36, 50));
    // iOS üst paneli: a düğmeler, lig rozeti ve coin; altında solda skor etiketi (e) ve skor (v), ortada rekor ve sağda kombo (b);
    // en altta ateş/kombo çubuğu (c). İçerik panelin yüksekliğine ortalanır; skor yazısı sığacak kadar (b × 0,078-0,092)
    const H = L.mode === 'col' ? h.h : Math.min(h.h, Math.max(u * HUD_K, hudGerek(u)));
    const off = Math.max(0, (h.h - H) / 2), ust = h.y + off;
    const fe = Math.max(9.5, u * 0.029), ch = Math.max(6, u * 0.02), g1 = Math.max(4, u * 0.016), g2 = Math.max(3.5, u * 0.012);
    const sabit = 3 + bsz + g1 + fe + 3 + g2 + ch + 2, fs = clamp(H - sabit, u * 0.078, u * 0.092), bos = Math.max(0, H - sabit - fs) / 2;
    const a = ust + bos + 3 + bsz / 2, e = a + bsz / 2 + g1 + fe / 2, v = e + fe / 2 + 3 + fs / 2, c = v + fs / 2 + g2 + ch / 2;
    return { a, b: (e - fe / 2 + v + fs / 2) / 2, e, v, c, fs, ust, alt: Math.max(ust + H, c + ch / 2 + 2 + bos) };
  }""")
degis("""    const KOL = HUD_K + G1 + outerK + G2 + TRAY_K + JK_G;
    const jkPx = Math.round(clamp(Math.min(aw / outerK, ah / (KOL + JK_K), MAX_B) * JK_K, JK_MIN, JK_MAX));
    const Bcol = Math.min(aw / outerK, (ah - jkPx) / KOL, MAX_B);
""", """    // iOS: küçük tahtada üst panel en az gereken yükseklikte (tahta o kadar küçülür; birkaç adımda oturur)
    let hk = HUD_K, KOL, jkPx, Bcol;
    for (let i = 0; i < 4; i++) {
      KOL = hk + G1 + outerK + G2 + TRAY_K + JK_G;
      jkPx = Math.round(clamp(Math.min(aw / outerK, ah / (KOL + JK_K), MAX_B) * JK_K, JK_MIN, JK_MAX));
      Bcol = Math.min(aw / outerK, (ah - jkPx) / KOL, MAX_B);
      const k2 = hudKat(Math.max(12, Math.floor(Bcol / N)) * N);
      if (k2 <= hk + 1e-6) break;
      hk = k2;
    }
""")
degis("      const hudH = bs * HUD_K, g1 = bs * G1,", "      const hudH = Math.max(bs * HUD_K, hudGerek(bs)), g1 = bs * G1,")
degis("""  function fitScore() {
    const base = L.bs * 0.13;
    hudScoreBox.style.fontSize = base + 'px';
    const side = Math.max(hudBestBox.offsetWidth, hudComboBox.offsetWidth);
    const avail = L.hud.w - 2 * (L.bs * 0.015) - 2 * side - 16;""", """  function fitScore() {
    // iOS: skor solda, ortadaki rekor kutusuna kadar sığar (yazı boyu üst panelin satırlarıyla aynı)
    const base = hudRows().fs;
    hudScoreBox.style.fontSize = base + 'px';
    const avail = L.hud.w / 2 - hudBestBox.offsetWidth / 2 - L.bs * 0.015 - 12;""")
degis("""  function baslikSigdir() {
    const el = hudTitleText.parentElement;
    el.style.fontSize = '';
    el.classList.remove('dar');
""", """  function baslikSigdir() {
    const el = hudTitleText.parentElement;
    el.style.fontSize = '';
    el.classList.remove('dar');
    if (el) return;   // iOS: başlık skorun küçük etiketi; uzunsa üç noktayla kısalır (CSS)
""")
degis("    const tt = duel ? yaz('duelloBaslik') : kip === 'gunluk' ? yaz('gunlukBaslik') : mt ? yaz('mcHudBaslik', macera.n) : 'HERO BLOCK';",
      "    const tt = duel ? yaz('duelloBaslik') : kip === 'gunluk' ? yaz('gunlukBaslik') : mt ? yaz('mcHudBaslik', macera.n) : yaz('iosSkor');")
degis("    if (sidesChanged && scoreText) fitScore();\n    atesCiz();\n  }\n",
      "    if (sidesChanged && scoreText) fitScore();\n    atesCiz();\n    iosCubukCiz();\n    x2Ciz();\n  }\n")
degis("    atesSayac.style.left = (h.x + h.w / 2) + 'px';\n    atesSayac.style.top = R.a + 'px';\n",
      "    atesSayac.style.left = (h.x + h.w / 2) + 'px';\n    atesSayac.style.top = R.a + 'px';\n    iosPanelYerlestir();\n")
degis("    b.setAttribute('aria-label', yaz('profilAria', ad, fmt(l.kupa), ligAdi(l.no)));\n    duelloDugmeCiz();\n",
      "    b.setAttribute('aria-label', yaz('profilAria', ad, fmt(l.kupa), ligAdi(l.no)));\n    iosProfilCiz(l, ad);\n    duelloDugmeCiz();\n")
degis("      if (b) b.setAttribute('aria-label', yaz('ustCoinAria', metin));\n    }\n",
      "      if (b) b.setAttribute('aria-label', yaz('ustCoinAria', metin));\n    }\n    iosCoinCiz(metin);\n")
degis("    atesSonKalan = on ? ates.kalan : 0;\n    atesLevhaGuncelle();\n  }\n",
      "    atesSonKalan = on ? ates.kalan : 0;\n    atesLevhaGuncelle();\n    iosCubukCiz();\n  }\n")

IOS_JS = r"""  /* ================= iOS: üst panel (lig rozeti ve adı, Hero Coin, ateş/kombo çubuğu) =================
     Panel tahta levhasıyla aynı genişlikte (levhanın taşma payı kadar dışa taşar). Klasik oyunda çubuk Ateşli Seri'ye ilerlemeyi
     gösterir (kombo ×4'te ateş: dört dilim); ateşteyken kalan ateş hamlesi (beş dilim, alev renginde); macera, günlük bulmaca ve
     düelloda kombonun bozulmasına kalan hamle. Ateşte ve düelloda lig rozeti ile coin gizlenir (yerlerinde ateş sayacı ya da rakip). */
  var iosProfilKey = '', iosCubukKey = '';
  function iosPanelYerlestir() {
    const h = L.hud, R = hudRows(), bsz = Math.round(clamp(L.bs * 0.105, 36, 50)), ara = Math.round(bsz * 0.22);
    const pad = Math.max(6, L.fp * 0.95), pv = Math.max(4, pad * 0.5), hs = hud.style, ps = $('iosPanel').style;
    hs.setProperty('--bsz', bsz + 'px');
    hs.setProperty('--ye', (R.e - h.y) + 'px');
    hs.setProperty('--yv', (R.v - h.y) + 'px');
    hs.setProperty('--yc', (R.c - h.y) + 'px');
    ps.left = -pad + 'px';
    ps.width = (h.w + 2 * pad) + 'px';
    ps.top = (R.ust - h.y - pv) + 'px';
    ps.height = (R.alt - R.ust + 2 * pv) + 'px';
    ps.borderRadius = Math.round(L.fp * 1.5 + pad) + 'px';   // tahta levhasının köşesiyle aynı
    $('iosProfil').style.left = (2 * bsz + 2 * ara) + 'px';
    $('iosCoin').style.right = (bsz + ara) + 'px';
    iosProfilSigdir();
  }
  // Lig kapsülü, yeniden başlat düğmesi ile coin arasına sığar (uzun ad üç noktayla kısalır)
  function iosProfilSigdir() {
    const h = L.hud;
    if (!h || !h.w) return;
    const bsz = Math.round(clamp(L.bs * 0.105, 36, 50)), ara = Math.round(bsz * 0.22);
    const bos = Math.max(0, h.w - 3 * bsz - 4 * ara - $('iosCoin').offsetWidth), p = $('iosProfil');
    p.style.maxWidth = bos + 'px';
    p.classList.toggle('dar', bos < bsz * 2.4);   // çok dar ekranda yalnızca lig rozeti (ad ve lig yazısı sığmaz)
  }
  function iosProfilCiz(l, ad) {
    const k = l.no + '|' + ad + '|' + DIL;
    if (k === iosProfilKey) return;
    iosProfilKey = k;
    $('iosRozet').dataset.lig = l.no;
    $('iosProfil').dataset.lig = l.no;
    $('iosAd').textContent = upTR(ad);
    $('iosLig').textContent = ligAdi(l.no);
  }
  function iosCoinCiz(metin) {
    const b = $('iosCoinSayi');
    if (b.textContent === metin) return;
    b.textContent = metin;
    iosProfilSigdir();
  }
  function iosCubukCiz() {
    const oyunda = gameState === 'play' || gameState === 'wait', ateste = atesAktif() && oyunda, klasik = kip === 'klasik' && !duel;
    let tur, n, dolu, etiket, sayi;
    if (ateste) { tur = 'ates'; n = ATES.hamle; dolu = ates.kalan; etiket = yaz('iosAtesSeri'); sayi = yaz('iosHamle', ates.kalan); }
    else if (klasik) { tur = 'sarj'; n = ATES.kombo; dolu = combo % ATES.kombo; etiket = yaz('iosAtes'); sayi = dolu + '/' + n; }
    else { tur = 'kombo'; n = MODE.combo; dolu = combo > 0 ? comboMoves : 0; etiket = yaz('iosKombo'); sayi = combo > 0 ? yaz('iosHamle', comboMoves) : '—'; }
    const k = [tur, n, dolu, etiket, sayi].join('|');
    if (k === iosCubukKey) return;
    iosCubukKey = k;
    const c = $('iosCubuk'), iz = c.querySelector('.ios-iz');
    c.dataset.tur = tur;
    if (iz.childElementCount !== n) iz.innerHTML = '<i></i>'.repeat(n);
    for (let i = 0; i < n; i++) iz.children[i].classList.toggle('on', i < dolu);
    $('iosCubukEtiket').textContent = etiket;
    $('iosCubukSayi').textContent = sayi;
  }

  /* ================= iOS: ×2 Bonus Hücresi (yalnızca klasik oyun) =================
     Oyunun ilk patlatmasında ve kombo ×2, ×5, ×8...'de boş bir karede altın ×2 hücresi belirir (satırı ya da sütunu dolmaya yakın
     kareler daha olası). 6 hamle durur; bu kareden geçen bir satır ya da sütun patlatılırsa o patlatmanın çizgi puanı 2 kat olur.
     Ek puan, sunucunun skor doğrulamasındaki üst sınırı (480 × en iyi kombo × çizgi; oyun ölçeğinde × PUAN_KAT) aşmayacak şekilde
     sınırlanır (1-3 çizgide tam 2 kat). Aynı anda tek hücre; oyun kaydıyla saklanır. Hücrenin yeri Math.random ile seçilir: tohumlu
     parça sırası (meydan okuma bağlantısı) değişmez. */
  var x2Hucre, x2Key = '';   // { i: kare, kalan: hamle, yeni: bu hamlede belirdi, t0: görüneceği an }
  function x2Uygun() { return kip === 'klasik' && !duel; }
  // Otomatik testlerde (#test) kendiliğinden belirmez: puan denetimleri rastgele bonusla bozulmasın; #test&x2 ile açılır
  function x2OtoAcik() { return !HASHQ.has('test') || HASHQ.has('x2'); }
  function x2Dogur(gec) {
    if (x2Hucre || !x2Uygun()) return false;
    const bos = [], w = [];
    let top = 0;
    for (let i = 0; i < N * N; i++) {
      if (board[i] >= 0) continue;
      const r = (i / N) | 0, c = i % N;
      let a = 0, b = 0;
      for (let k = 0; k < N; k++) { if (board[r * N + k] >= 0) a++; if (board[k * N + c] >= 0) b++; }
      const v = 1 + a * a + b * b;
      bos.push(i); w.push(v); top += v;
    }
    if (!bos.length) return false;
    let x = Math.random() * top, sec = bos[bos.length - 1];
    for (let k = 0; k < bos.length; k++) { x -= w[k]; if (x <= 0) { sec = bos[k]; break; } }
    const gecikme = (gec || 0) + 420;   // patlama efekti bitince belirir
    x2Hucre = { i: sec, kalan: 6, yeni: true, t0: performance.now() + gecikme };
    setTimeout(() => {
      x2Key = '';
      x2Ciz();
      if (!x2Hucre || x2Hucre.i !== sec) return;
      const r = (sec / N) | 0, c = sec % N;
      spawnFloat(yaz('bonusBelirdi'), L.bx + (c + 0.5) * L.cs, L.by + (r + 0.5) * L.cs - L.cs * 0.85, 'bonus', 0, 1200);
      Sound.joker();
    }, gecikme);
    return true;
  }
  // Patlayan çizgide bonus hücresi var mı: varsa ek puan (sunucu sınırında) ve kutlama
  function x2Tuket(set, lines, pts, gec) {
    const h = x2Hucre;
    if (!h || !x2Uygun() || !set.has(h.i)) return 0;
    x2Hucre = null;
    const tavan = 480 * PUAN_KAT * maxCombo * lines;
    const ek = Math.max(0, Math.min(pts, tavan - pts));
    // Kutlama hücrede: altın kare patlar; ×2 BONUS yazısı hücrenin bir sıra altında (alt iki sırada üstünde), patlayan çizgideki
    // övgü ve puan yazılarıyla üst üste binmesin
    const r = (h.i / N) | 0, c = h.i % N, yy = r >= N - 2 ? r - 0.6 : r + 1.6;
    const yazi = () => spawnFloat(yaz('bonusKazandi'), L.bx + (c + 0.5) * L.cs, L.by + yy * L.cs, 'bonus', 60, 1100);
    if (gec > 0) setTimeout(yazi, gec); else yazi();
    const el = $('x2Hucre');
    if (el && !REDUCED) {
      const p = el.cloneNode(true);
      p.removeAttribute('id');
      p.className = 'x2-patla';
      const goster = () => { el.parentNode.insertBefore(p, el.nextSibling); setTimeout(() => p.remove(), 700); };
      if (gec > 0) setTimeout(goster, gec); else goster();
    }
    buzz([12, 30, 12]);
    return ek;
  }
  function x2Hamle() {
    const h = x2Hucre;
    if (!h) return;
    if (!x2Uygun()) { x2Hucre = null; return; }
    if (h.yeni) { h.yeni = false; return; }
    if (--h.kalan <= 0) x2Hucre = null;
  }
  function x2Ciz() {
    const el = $('x2Hucre');
    if (!el) return;
    const h = x2Hucre;
    const gor = !!h && x2Uygun() && (gameState === 'play' || gameState === 'wait') && performance.now() >= (h.t0 || 0) && L.cs > 0;
    const key = gor ? [h.i, h.kalan, L.bx, L.by, L.cs, board[h.i] >= 0].join('|') : '';
    if (key === x2Key) return;
    x2Key = key;
    el.classList.toggle('on', gor);
    if (!gor) return;
    const r = (h.i / N) | 0, c = h.i % N, st = el.style;
    st.left = (L.bx + c * L.cs) + 'px';
    st.top = (L.by + r * L.cs) + 'px';
    st.width = st.height = L.cs + 'px';
    st.setProperty('--x2k', (h.kalan / 6).toFixed(3));
    el.classList.toggle('az', h.kalan <= 2);
    el.classList.toggle('dolu', board[h.i] >= 0);
  }

"""
degis("  function baslikSigdir() {\n", IOS_JS + "  function baslikSigdir() {\n")

# Dil değişince lig adı ve çubuk yazıları (V12_OLAY bu satırdan önce tanımlanır; daha önce dinleyici eklenirse sıfırlanırdı)
degis("  v12Dinle('dil', () => cuzdanCiz());",
      "  v12Dinle('dil', () => { iosProfilKey = ''; iosCubukKey = ''; hesapCiz(); iosCubukCiz(); });   // iOS üst paneli\n"
      "  v12Dinle('dil', () => cuzdanCiz());")

# ×2 bonus: işaret (tahtanın üstünde, önizleme ve efektlerin altında), puan, hamle sayacı, kayıt
degis('  <canvas id="cells" class="region" aria-hidden="true"></canvas>\n',
      '  <canvas id="cells" class="region" aria-hidden="true"></canvas>\n'
      '  <div id="x2Hucre" aria-hidden="true"><b>×2</b><i></i></div>\n')
degis("    let pts = clearPoints(set.size, lines, combo);\n    if (combo > maxCombo) maxCombo = combo;\n",
      "    let pts = clearPoints(set.size, lines, combo);\n    if (combo > maxCombo) maxCombo = combo;\n"
      "    const x2 = x2Tuket(set, lines, pts, gec);   // iOS ×2 Bonus Hücresi: patlayan çizgideyse çizgi puanı 2 kat (sunucu sınırında)\n"
      "    pts += x2;\n")
degis("    if (gec > 0) setTimeout(sunum, gec); else sunum();\n    announce((perfect ? yaz('tamTemizlikDuyuru', fmt(bonus)) + ' ' : '') + yaz('patlamaDuyuru', lines, fmt(pts), combo, fmt(score)));\n",
      "    if (gec > 0) setTimeout(sunum, gec); else sunum();\n"
      "    // iOS: oyunun ilk patlatmasında ve kombo ×2, ×5, ×8...'de yeni ×2 bonus hücresi\n"
      "    const x2Yeni = x2Uygun() && x2OtoAcik() && (patlatma === 1 || combo % 3 === 2) && x2Dogur(gec + (atesYeniSok ? 1500 : 0));   // ateş şoku sürerken beklenir\n"
      "    announce((perfect ? yaz('tamTemizlikDuyuru', fmt(bonus)) + ' ' : '') + yaz('patlamaDuyuru', lines, fmt(pts), combo, fmt(score))\n"
      "      + (x2 ? ' ' + yaz('bonusKazandiDuyuru', fmt(x2)) : '') + (x2Yeni ? ' ' + yaz('bonusDuyuru') : ''));\n")
degis("    if (kip === 'klasik' && !duel) atesHamle(atesli, cizgi, gec);\n",
      "    x2Hamle();   // iOS: bonus hücresinin kalan hamlesi (belirdiği hamle sayılmaz)\n"
      "    if (kip === 'klasik' && !duel) atesHamle(atesli, cizgi, gec);\n")
degis("      ates: [ates.kalan, ates.coin, ates.hamle], ok: oyunKimlik\n    };",
      "      ates: [ates.kalan, ates.coin, ates.hamle], ok: oyunKimlik,\n      x2: x2Hucre ? [x2Hucre.i, x2Hucre.kalan] : null\n    };")
degis("      ates = { kalan: clamp(a[0] | 0, 0, ATES.hamle), coin: clamp(a[1] | 0, 0, 1000), hamle: clamp(a[2] | 0, 0, moves) };\n",
      "      ates = { kalan: clamp(a[0] | 0, 0, ATES.hamle), coin: clamp(a[1] | 0, 0, 1000), hamle: clamp(a[2] | 0, 0, moves) };\n"
      "      const x2 = Array.isArray(s.x2) ? s.x2 : null;   // iOS ×2 bonus hücresi\n"
      "      x2Hucre = x2 && Number.isInteger(x2[0]) && x2[0] >= 0 && x2[0] < N * N && (x2[1] | 0) > 0 ? { i: x2[0], kalan: Math.min(6, x2[1] | 0), yeni: false, t0: 0 } : null;\n"
      "      x2Key = '';\n")
degis("    ates = { kalan: 0, coin: 0, hamle: 0 };\n    oyunKimlik = yeniOyunKimlik();\n",
      "    ates = { kalan: 0, coin: 0, hamle: 0 };\n    x2Hucre = null;\n    oyunKimlik = yeniOyunKimlik();\n")

# ---------------------------------------------------------------- 6. Blok: kristal kalkan yansıması (varsayılan çizim)
degis("""    if (!col.noGlow) {
      g.fillStyle = 'rgba(255,255,255,0.6)';""", """    // iOS: kristal kalkan yansıması: yüzün üstünde çapraz ince çift ışık şeridi ve sol üstten sönen iç kenar parıltısı
    if (!col.noGlow) {
      g.save();
      rr(g, fx, fy, fs, fs, fr); g.clip();
      gr = g.createLinearGradient(fx, fy, fx + fs, fy + fs);
      gr.addColorStop(0, 'rgba(255,255,255,0)');
      gr.addColorStop(0.17, 'rgba(255,255,255,0)');
      gr.addColorStop(0.23, 'rgba(255,255,255,0.22)');
      gr.addColorStop(0.33, 'rgba(255,255,255,0.22)');
      gr.addColorStop(0.39, 'rgba(255,255,255,0)');
      gr.addColorStop(0.44, 'rgba(255,255,255,0)');
      gr.addColorStop(0.465, 'rgba(255,255,255,0.32)');
      gr.addColorStop(0.49, 'rgba(255,255,255,0)');
      gr.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = gr; g.fillRect(fx, fy, fs, fs);
      g.restore();
      const kl = Math.max(0.8, cs * 0.022);
      gr = g.createLinearGradient(fx, fy, fx + fs, fy + fs);
      gr.addColorStop(0, 'rgba(255,255,255,0.55)'); gr.addColorStop(0.45, 'rgba(255,255,255,0.1)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
      g.lineWidth = kl; g.strokeStyle = gr;
      rr(g, fx + kl / 2, fy + kl / 2, fs - kl, fs - kl, Math.max(0, fr - kl / 2)); g.stroke();
    }
    if (!col.noGlow) {
      g.fillStyle = 'rgba(255,255,255,0.6)';""")

# ---------------------------------------------------------------- 7. Sözlük (Türkçe ve İngilizce)
degis("    klasikOyna: 'KLASİK OYNA',\n",
      "    klasikOyna: 'KLASİK',\n"
      "    iosSkor: 'SKOR',\n"
      "    iosBolum: n => 'BÖLÜM ' + n + '/' + MACERA.sayi,\n"
      "    iosAtes: 'ATEŞ',\n"
      "    iosAtesSeri: 'ATEŞLİ SERİ',\n"
      "    iosKombo: 'KOMBO',\n"
      "    iosHamle: n => n + ' HAMLE',\n"
      "    iosMaviAd: 'KLASİK MAVİ',\n"
      "    bonusBelirdi: '×2 BONUS!',\n"
      "    bonusKazandi: '×2 BONUS',\n"
      "    bonusDuyuru: 'Tahtada ×2 bonus hücresi belirdi. Bu kareden geçen satırı ya da sütunu 6 hamle içinde patlatırsan o patlatmanın puanı 2 kat olur.',\n"
      "    bonusKazandiDuyuru: n => '×2 bonus: bu patlatmaya ' + n + ' puan eklendi.',\n")
degis("    klasikOyna: 'CLASSIC',\n",
      "    klasikOyna: 'CLASSIC',\n"
      "    iosSkor: 'SCORE',\n"
      "    iosBolum: n => 'LEVEL ' + n + '/' + MACERA.sayi,\n"
      "    iosAtes: 'FIRE',\n"
      "    iosAtesSeri: 'ON FIRE',\n"
      "    iosKombo: 'COMBO',\n"
      "    iosHamle: n => n + coklu(n, ' MOVE', ' MOVES'),\n"
      "    iosMaviAd: 'CLASSIC BLUE',\n"
      "    iosDuello: 'DUEL',\n"
      "    bonusBelirdi: '×2 BONUS!',\n"
      "    bonusKazandi: '×2 BONUS',\n"
      "    bonusDuyuru: 'A ×2 bonus cell appeared on the board. Clear a row or column through it within 6 moves to double that clear\\'s points.',\n"
      "    bonusKazandiDuyuru: n => '×2 bonus: ' + n + ' points added to this clear.',\n")

# ---------------------------------------------------------------- 8. Test kancaları
degis("    window.__test = {\n      puanKat: PUAN_KAT,\n",
      "    window.__test = {\n      puanKat: PUAN_KAT,\n"
      "      ios: {\n"
      "        x2: () => (x2Hucre ? { i: x2Hucre.i, kalan: x2Hucre.kalan, gorunur: $('x2Hucre').classList.contains('on') } : null),\n"
      "        x2Kur: (i, kalan) => { x2Hucre = { i, kalan: kalan || 6, yeni: false, t0: 0 }; x2Key = ''; updateHud(); },\n"
      "        x2Sil: () => { x2Hucre = null; x2Key = ''; updateHud(); },\n"
      "        x2Dogur: () => { const ok = x2Dogur(0); if (x2Hucre) x2Hucre.t0 = 0; x2Key = ''; updateHud(); return ok; },\n"
      "        cubuk: () => ({ tur: $('iosCubuk').dataset.tur, dolu: $('iosCubuk').querySelectorAll('.ios-iz i.on').length, n: $('iosCubuk').querySelectorAll('.ios-iz i').length,\n"
      "          etiket: $('iosCubukEtiket').textContent, sayi: $('iosCubukSayi').textContent }),\n"
      "        zemin: () => ({ gece: document.documentElement.classList.contains('gece'), mavi: !!iosMavi, tema: themeIdx, ad: TH(Math.max(0, themeIdx)).name, sabit: TEMA.sabit }),\n"
      "        satir: () => hudRows(),\n"
      "        profil: () => ({ ad: $('iosAd').textContent, lig: $('iosLig').textContent, coin: $('iosCoinSayi').textContent }),\n"
      "        yerlesim: () => ({ bx: L.bx, by: L.by, bs: L.bs, cs: L.cs, fp: L.fp, mode: L.mode, hud: Object.assign({}, L.hud), pad: Math.max(6, L.fp * 0.95) }),\n"
      "        // Kristal yansıma: yüzün aynı yüksekliğinde (parlama ve yüz rengi eşit) ışık şeridindeki ve şeritler arasındaki parlaklık\n"
      "        yansima: () => {\n"
      "          const cs = 60, sp = spriteCiz(PALETTE[0], cs, Math.ceil(cs * 0.42)), d = L.dpr, pad = Math.ceil(cs * 0.42);\n"
      "          const gap = Math.max(1, cs * 0.05), s0 = cs - gap * 2, b = s0 * 0.13, fx = pad + gap + b, fy = pad + gap + b, fs = s0 - 2 * b;\n"
      "          const g = sp.cv.getContext('2d'), px = (x, y) => Array.from(g.getImageData(Math.round(x * d), Math.round(y * d), 1, 1).data);\n"
      "          const parlak = c => 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];\n"
      "          const serit = px(fx + 0.26 * fs, fy + 0.3 * fs), ara = px(fx + 0.53 * fs, fy + 0.3 * fs);\n"
      "          freeCanvas(sp.cv);\n"
      "          return { serit, ara, fark: parlak(serit) - parlak(ara) };\n"
      "        }\n"
      "      },\n")

# ---------------------------------------------------------------- 9. App Store: REKLAMSIZ ürününün iOS kimliği
# Yeni App Store kaydının (tr.com.herouygulama.heropuzzle) kendi ürünü: reklamsiz.heropuzzle (Tüketilmeyen). Android ürünü ve yönetim
# panelindeki ürün alanı (Google Play) değişmez. Satın alma denetimi "reklamsiz" ile başlayan her ürünü tanır (geri yükleme dahil).
degis("    const k0 = store.get(K_REKLAMSIZ, null);\n    const D = {\n      ayar: satisAyari(null),",
      "    const IOS_REKLAMSIZ = 'reklamsiz.heropuzzle';   // iOS: App Store Connect'teki ürün kimliği (panelin ürün alanı Android içindir)\n"
      "    const k0 = store.get(K_REKLAMSIZ, null);\n    const D = {\n      ayar: satisAyari(null),")
# Varsayılan ürün iOS'ta baştan reklamsiz.heropuzzle (açılışın ilk mağaza sorgusu dahil); sunucunun ürün alanı iOS'ta okunmaz.
degis("      const a = { acik: true, pencere: true, urun: 'reklamsiz', ad:",
      "      const a = { acik: true, pencere: true, urun: ios ? IOS_REKLAMSIZ : 'reklamsiz', ad:")
degis("      if (typeof s.urun === 'string' && /^reklamsiz[a-z0-9._]{0,30}$/.test(s.urun)) a.urun = s.urun;",
      "      if (!ios && typeof s.urun === 'string' && /^reklamsiz[a-z0-9._]{0,30}$/.test(s.urun)) a.urun = s.urun;")


open(hedef, 'w', encoding='utf-8').write(s)
print('iOS dosyası yazıldı:', hedef, len(s), 'karakter')
