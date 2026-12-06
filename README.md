# Hero Block

**Hero Uygulama Yazılım Teknolojileri Limited Şirketi** uygulamasıdır.
Kurucu: Baran Yavuz · İletişim: [iletisim@herouygulama.com.tr](mailto:iletisim@herouygulama.com.tr) · Web: [herouygulama.com.tr](https://herouygulama.com.tr)

8x8 tahtada oynanan blok bulmaca oyunu. Oyun App Store ve Google Play uygulamalarında oynanır.

## Site: https://heroblock.herouygulama.com.tr/

Bu deponun kökü GitHub Pages ile yayınlanan **tanıtım ve indirme sayfasıdır**; sitede oyun oynanmaz.

| Dosya | Ne |
|---|---|
| `index.html` | Tanıtım sayfası (1.5'in Gece İndigosu ve Altın görünümü): oyun modları, 10 bölgelik macera haritası, ekran görüntüleri, App Store ve Google Play düğmeleri |
| `gizlilik.html` | [Gizlilik Politikası ve KVKK Aydınlatma Metni](https://heroblock.herouygulama.com.tr/gizlilik.html) (mağazalarda kayıtlı adres) |
| `kosullar.html` | [Kullanım Koşulları](https://heroblock.herouygulama.com.tr/kosullar.html) (mağazalarda kayıtlı adres) |
| `destek.html` | [Destek](https://heroblock.herouygulama.com.tr/destek.html) |
| `veri-silme.html` | [Hesap ve veri silme](https://heroblock.herouygulama.com.tr/veri-silme.html) |
| `img/` | 1.5 oyun ekranları (`menu`, `macera`, `ates`, `bonus`, `duello`, `temalar`, `gunluk`, `market`; 540 ve 1080 genişlikte WebP, 540'ta JPEG) ve el yazısı logo (`logo-560`, `logo-1120`; WebP ve PNG) |
| `og.jpg` | Bağlantı paylaşılınca görünen önizleme görseli (1200x630; Play öne çıkan görseliyle aynı kurgu) |
| `sw.js` | Sitenin eski hâlinin tarayıcıya kaydettiği çevrimdışı oyun kopyasını siler ve kendini kaldırır |
| `.well-known/assetlinks.json` | Android App Links (uygulamanın 1.0.11–1.1 sürümleri için): sitenin bağlantılarını Hero Block uygulamasına bağlar (paket adı ve imza sertifikalarının SHA-256 parmak izleri) |
| `app-ads.txt` | Google AdMob yetkili satıcılar dosyası (app-ads.txt): uygulamanın reklam yayıncı kimliği (`pub-1035107027510605`); AdMob mağazadaki geliştirici sitesinin kökünde arar |
| `fonts/` | Russo One ve Rajdhani (SIL Open Font License) |

**Mağaza bağlantıları:** mağaza adresleri `index.html`'in başındaki iki satırdadır:
`const PLAY_URL = 'https://play.google.com/store/apps/details?id=tr.com.herouygulama.heroblock';` ve
`const APPSTORE_URL = 'https://apps.apple.com/app/id6843172279';` (ülke kodu yok: Apple ziyaretçiyi kendi ülkesinin mağazasına götürür).
Ziyaretçinin telefonuna uygun mağazanın düğmesi öne geçer ve altın olur (iPhone ve iPad'de App Store, Android'de Google Play);
masaüstünde iki düğme eşittir. Adresi boş bırakılan mağazanın düğmesi "Yakında" yazar ve tıklanmaz.

Uygulamanın eski sürümlerinin paylaştığı düello (`?duel=`) ve meydan okuma (`?challenge=`) bağlantıları bu sayfayı açar;
sayfa ziyaretçiye düelloların artık uygulamada gerçek zamanlı oynandığını söyler ve telefonuna uygun mağazayı önerir. 1.0.11–1.1 sürümü yüklü Android cihazlarda bu
bağlantılar tarayıcı yerine uygulamada açılır (`.well-known/assetlinks.json`); 1.2'de App Links kaldırıldı.

## Uygulama: `uygulama/`

Google Play ve App Store uygulamasının (Capacitor) kaynağı; oyunun kendisi `uygulama/www/index.html`.
Derleme ve yayın adımları: [`uygulama/README.md`](uygulama/README.md).
