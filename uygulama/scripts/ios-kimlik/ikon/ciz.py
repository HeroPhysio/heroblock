# iOS uygulama ikonunu (ikon.html) 1024x1024 çizer ve alfa kanalı olmadan kaydeder (App Store şartı: RGB, saydamlıksız).
# Kullanım (uygulama/ klasöründen):  python3 scripts/ios-kimlik/ikon/ciz.py [çıktı.png]
# Çıktı verilmezse Xcode'daki ikonun üzerine yazar: ios/App/App/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png
# Bloklar oyunun kendi çizimiyle (www/index.html › spriteCiz, iOS kristal yansıması) tuvalde çizilir; ayarlar ikon.html › SON.
import os, sys, tempfile
from playwright.sync_api import sync_playwright
from PIL import Image

BURA = os.path.dirname(os.path.abspath(__file__))
HEDEF = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BURA, '..', '..', '..', 'ios', 'App', 'App', 'Assets.xcassets', 'AppIcon.appiconset', 'AppIcon-512@2x.png')
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1024, 'height': 1024}, device_scale_factor=1)
    pg.goto('file://' + os.path.join(BURA, 'ikon.html'))
    pg.wait_for_function("document.body.dataset.hazir === '1'")
    pg.wait_for_timeout(250)
    ham = os.path.join(tempfile.mkdtemp(), 'ham.png')
    pg.screenshot(path=ham, clip={'x': 0, 'y': 0, 'width': 1024, 'height': 1024})
    b.close()
im = Image.open(ham).convert('RGB')
im.save(HEDEF, optimize=True)
print('ikon yazıldı:', os.path.normpath(HEDEF), im.size, im.mode)
