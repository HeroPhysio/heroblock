# Android uygulama simgesi (v1.5): iOS simgesinin (ikon.html) aynısından Android simgeleri.
#  • Uyarlanabilir simge (Android 8+): arka plan katmanı (indigo zemin ve ışınlar) ve ön katman (enerji çerçevesi, ateş, bloklar;
#    saydam). Ön katman, yuvarlak maskede çerçevenin köşeleri kesilmesin diye %86'ya küçülür (mipmap-anydpi-v26 › inset %16,7 aynı).
#  • Eski Android (7): ic_launcher (yuvarlatılmış kare) ve ic_launcher_round (daire) hazır biçimli.
#  • Google Play mağaza simgesi: 512x512, tam kare (Play köşeleri kendisi yuvarlar); isteğe bağlı ikinci argümanla yazılır.
# Kullanım (uygulama/ klasöründen):  python3 scripts/ios-kimlik/ikon/android.py [play-simgesi-512.png]
import os, sys, tempfile
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BURA = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(BURA, '..', '..', '..', 'android', 'app', 'src', 'main', 'res')
YOGUNLUK = {'ldpi': 36, 'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}   # eski simge boyu (48 dp)
KATMAN = 1.5      # uyarlanabilir katmanlar 72 dp'ye çizilir (inset %16,7 ile görünen alanın tamamı): eski boyun 1,5 katı
ON_OLCEK = 0.86   # ön katmanın küçülmesi (yuvarlak maskede çerçeve köşeleri içeride kalır)
GIZLE_ON = '#ates, .hale-kap, .cer, #bloklar { visibility: hidden !important; }'
GIZLE_ZEMIN = 'html, body { background: transparent !important; } #ikon { background: none !important; } #isin { display: none !important; }'

def ciz(css, saydam):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1024, 'height': 1024}, device_scale_factor=1)
        pg.goto('file://' + os.path.join(BURA, 'ikon.html'))
        pg.wait_for_function("document.body.dataset.hazir === '1'")
        if css:
            pg.add_style_tag(content=css)
        pg.wait_for_timeout(300)
        yol = os.path.join(tempfile.mkdtemp(), 'k.png')
        pg.screenshot(path=yol, clip={'x': 0, 'y': 0, 'width': 1024, 'height': 1024}, omit_background=saydam)
        b.close()
    return Image.open(yol).convert('RGBA' if saydam else 'RGB')

tam = ciz('', False)                 # iOS simgesinin aynısı
zemin = ciz(GIZLE_ON, False)         # arka plan katmanı
on = ciz(GIZLE_ZEMIN, True)          # ön katman (saydam)
k = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0))
o2 = on.resize((round(1024 * ON_OLCEK),) * 2, Image.LANCZOS)
k.alpha_composite(o2, ((1024 - o2.width) // 2, (1024 - o2.height) // 2))
on = k
birlesik = zemin.convert('RGBA'); birlesik.alpha_composite(on)

def maske(boy, daire):
    m = Image.new('L', (boy * 4, boy * 4), 0)
    d = ImageDraw.Draw(m)
    if daire: d.ellipse((0, 0, boy * 4 - 1, boy * 4 - 1), fill=255)
    else: d.rounded_rectangle((0, 0, boy * 4 - 1, boy * 4 - 1), radius=round(boy * 4 * 0.2), fill=255)
    return m.resize((boy, boy), Image.LANCZOS)

for ad, boy in YOGUNLUK.items():
    klas = os.path.join(RES, 'mipmap-' + ad)
    kb = round(boy * KATMAN)
    zemin.resize((kb, kb), Image.LANCZOS).save(os.path.join(klas, 'ic_launcher_background.png'), optimize=True)
    on.resize((kb, kb), Image.LANCZOS).save(os.path.join(klas, 'ic_launcher_foreground.png'), optimize=True)
    kare = tam.convert('RGBA').resize((boy, boy), Image.LANCZOS); kare.putalpha(maske(boy, False))
    kare.save(os.path.join(klas, 'ic_launcher.png'), optimize=True)
    yuv = birlesik.resize((boy, boy), Image.LANCZOS); yuv.putalpha(maske(boy, True))
    yuv.save(os.path.join(klas, 'ic_launcher_round.png'), optimize=True)
    print(ad, boy, 'katman', kb)
if len(sys.argv) > 1:
    tam.resize((512, 512), Image.LANCZOS).save(sys.argv[1], optimize=True)
    print('Google Play simgesi:', sys.argv[1])
