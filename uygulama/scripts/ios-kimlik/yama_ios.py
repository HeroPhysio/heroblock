# iOS kimliği (v1.5'ten beri ortak): Gece İndigosu görünümü, yeni ana menü, üst panel, kristal bloklar, ×2 bonus hücresi ve
# App Store ürünü (reklamsiz.heropuzzle) artık doğrudan ortak oyun dosyasında (www/index.html); Android paketi de aynı dosyayla
# çıkar. Platfoma özgü kısımlar dosyanın içinde koşullu: ürün kimliği iOS'ta reklamsiz.heropuzzle, Android'de reklamsiz.
#
# Bu betik iOS derlemesi (GitHub Actions › iOS · App Store Connect'e yükle) için yalnızca denetler ve kopyalar: kaynak dosyada
# iOS kimliğinin işaretleri yoksa durur, varsa dosyayı değiştirmeden hedefe yazar. www-ios/index.html, www/index.html'in aynısı
# olmalı; oyun dosyası değişince yeniden üret:
#   python3 scripts/ios-kimlik/yama_ios.py www/index.html www-ios/index.html
import sys

kaynak, hedef = sys.argv[1], sys.argv[2]
s = open(kaynak, encoding='utf-8').read()
ISARET = {
    'üst panel': 'id="iosPanel"',
    'Gece İndigosu teması': "name: 'GECE İNDİGOSU'",
    'App Store ürünü': "const IOS_REKLAMSIZ = 'reklamsiz.heropuzzle'",
    'ürün seçimi (iOS / Android)': "urun: ios ? IOS_REKLAMSIZ : 'reklamsiz'",
}
eksik = [ad for ad, isaret in ISARET.items() if isaret not in s]
if eksik:
    raise SystemExit('Oyun dosyasında iOS kimliği eksik: ' + ', '.join(eksik))
open(hedef, 'w', encoding='utf-8').write(s)
print('iOS dosyası yazıldı:', hedef, len(s), 'karakter (ortak oyun dosyasının aynısı)')
