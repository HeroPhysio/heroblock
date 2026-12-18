# Hero Block · Google Play ve App Store uygulaması

Bu klasör, Hero Block oyununun telefon uygulamasıdır. Oyun aynı oyun; [Capacitor](https://capacitorjs.com) ile Android ve iOS uygulamasına sarılır.

- Android paket kimliği: `tr.com.herouygulama.heroblock` · iOS Bundle ID: `tr.com.herouygulama.heropuzzle` (App Store kaydı ayrı)
- Uygulama adı (telefonda): **Hero Block**
- Android: en düşük Android 7 (API 24), hedef API 36 · iOS: en düşük iOS 15

## Klasörler

| Klasör / dosya | Ne var |
| --- | --- |
| `capacitor.config.json` | Uygulama kimliği `tr.com.herouygulama.heroblock`, adı **Hero Block**, web klasörü `www` |
| `admob.config.json` | **Bütün Google AdMob kimlikleri** (tek dosya; Android ve iOS'ta gerçek kimlikler) |
| `www/` | Oyunun uygulama sürümü (yazı tipleri ve menü müziği içinde; internetsiz açılır) |
| `android/` | Android Studio projesi (Google Play için `.aab`) |
| `ios/` | Xcode projesi (App Store için) |
| `assets/` | Simge ve açılış ekranı kaynakları |
| `scripts/admob-ayarla.mjs` | `npx cap sync` sonrası reklam kimliklerini denetleyip iOS'a ve oyuna dağıtır |
| `www-ios/index.html` | iOS derlemesinin kullandığı kopya. **1.5'ten beri `www/index.html`'in birebir aynısı** (Android ve iOS ortak oyun dosyası) |
| `scripts/ios-kimlik/` | `yama_ios.py`: ortak dosyada iOS'un ihtiyaç duyduğu parçaların (üst panel, Gece İndigosu, App Store ürünü) olduğunu denetler ve `www-ios/index.html`'e kopyalar. `ikon/`: uygulama simgesinin kaynağı (`ikon.html`); `ciz.py` iOS, `android.py` Android simgelerini (ve 512 px Play simgesini) üretir |

Oyun güncellenince `www/index.html` yenilenir, sonra paketlenir. Ardından iOS kopyası da yeniden yazılır (iOS derlemesi bunu denetler;
eskiyse durur):

```bash
python3 scripts/ios-kimlik/yama_ios.py www/index.html www-ios/index.html
```

### Ortak kimlik (1.5'ten beri Android ve iOS aynı)

1.4'te yalnızca App Store paketindeki görünüm 1.5'te Android'e de geçti. Android'in paket adı (`tr.com.herouygulama.heroblock`), Google Play
kaydı ve Android AdMob kimlikleri değişmedi; simge de iOS simgesinin aynısı (uyarlanabilir simge katmanları `scripts/ios-kimlik/ikon/android.py` ile).

- **Varsayılan tema GECE İNDİGOSU:** obsidyen tahta, altın çerçeve, indigo zemin; menüler, pencere perdesi ve açılış da bu renklerde
  (açılış görseli ve WebView zemini `#0B0A1D`). Eski mavi görünüm Tema Vitrini'nde **KLASİK MAVİ** kartıyla seçilir (tema 0'ın ikinci zemini;
  sunucudaki tema numaraları aynı).
- **Üst panel:** lig rozeti ve oyuncu adı, Hero Coin, solda skor, ortada rekor, sağda kombo; altta ateş/kombo çubuğu (klasikte Ateşli
  Seri'ye ilerleme ve kalan ateş hamlesi; macera, günlük bulmaca ve düelloda kombonun bozulmasına kalan hamle).
- **Kristal bloklar:** bloğun yüzünde çapraz ışık şeridi ve iç kenar parıltısı.
- **×2 Bonus Hücresi (klasik):** oyunun ilk patlatmasında ve kombo ×2, ×5, ×8...'de boş bir karede belirir, 6 hamle durur; bu kareden
  geçen çizgi patlarsa o patlatmanın çizgi puanı 2 kat olur (sunucunun skor doğrulama sınırını aşmayacak kadar).
- **Ana menü:** en büyük düğme MACERA (BÖLÜM n/100); altında yan yana DÜELLO ve KLASİK.

### 1.5'te değişenler

- **Oyun sonunda ANA MENÜ:** KAYBETTİN penceresinde TEKRAR OYNA'nın yanında **ANA MENÜ** (macera kartında da). Geçiş reklamı TEKRAR OYNA
  ile aynı kurala bağlı (sırası geldiyse önce reklam, sonra menü).
- **Macera 100 bölüm, 10 bölge** (Başlangıç Vadisi … Zirve; her 10. bölüm taçlı engel bölümü). İlk 15 bölüm elle ayarlı ve kolay, sonra
  zorluk yumuşak bir eğriyle artar. Bölüm sayısı `MACERA.sayi` ile büyür (bölümler tohumdan üretilir; yeni bölge adı ve rengi eklenir).
  **Temizle bölümleri:** başlangıçtaki **yıldızlı** bloklar patlayınca bölüm biter (1.4'te tahtanın tamamen boşalması gerekiyordu; oyuncuların
  çoğu 2. bölümde kalıyordu). Engel bölümlerinde ve ileri temizle bölümlerinde hamle sınırı var (bölüm üretilirken örnek oyuncunun çözdüğü hamle sayısının 1,3-2,6 katı ve birkaç ek hamle).
- **Hız:** bırakma, yerleşme, patlama ve yeni parça animasyonları kısaldı; parça hedef kareye daha kolay oturur (yakalama 0,9 kare).
- **Ateşli Seri:** üst üste patlatmalarla dolan **şarj** (5, sonra 6, 7, 8 patlatma) ya da tek hamlede 4+ çizgi ile başlar; 5 hamle sürer,
  süre uzamaz, bitince 10 hamle soğur (çubukta SOĞUYOR). Blokların parıltısı ve açılış parlaması kısıldı.
- **Blok renkleri:** mavi, nane yeşili, altın, yakut, orkide (en yakın iki rengin algısal farkı ΔE2000 34; 1.4'te 15).
- **iOS reklamları Android kuralıyla:** geçiş reklamı en az 2 oyun ve 90 sn arayla (ön yükleme, eskiyen reklamın yenilenmesi aynı).
- **Skor sunucusu 9.2:** yönetim paneli › Ekonomi › **Macera bölüm sayısı** (varsayılan 100). Uygulama sunucunun sınırından yüksek bölümün
  ödülünü göndermez, sırada tutar; sınır artınca gönderir.
- **iOS'ta Hero Coin paketleri** (App Store, tüketilebilir; skor sunucusu 9.3 doğrular). Ayrıntı: Reklamsız oyun › App Store Connect.

### 1.6'da değişenler (skor sunucusu 9.5 gerekir)

- **iOS reklamları:** iOS da Android'in sağlam akışını kullanır: reklam altyapısı açılışta kurulur, ödüllü ve geçiş reklamı önceden
  yüklenir, yüklenemezse 3, 6, 12… sn arayla yeniden denenir, takılan istek 30 sn'de bırakılır. 1.5'te izin (UMP) bilgisi alınamayınca
  altyapı hiç kurulmuyordu (takip izni de sorulmuyordu). Artık izin bilgisi alınamazsa önceki oturumun izniyle (Google'ın önerisi) ya da
  üç denemeden sonra kurulur. Takip izni penceresi açılış animasyonu bitince çıkar. AdMob'daki Avrupa izin mesajına iOS uygulaması eklendi.
- **Yedek ödüllü reklam:** ödüllü reklam art arda yüklenemezse `admob.config.json` › `rewardedInterstitial` (Ödüllü geçiş biçimli birim)
  yüklenir ve oyuncu ödül düğmesine dokununca o gösterilir. Diğer kimlikler değişmedi; geçiş reklamı kuralı (2 oyun VE 90 sn) aynı.
- **Reklam sağlığı:** oyuncuya görünen bir tanılama ekranı yok. Uygulama her oturumda kimliksiz reklam sayaçlarını (yükleme, gösterim,
  hata kodu, izin ve takip izni durumu) sunucuya gönderir; yönetim paneli › Gelir › **Reklam sağlığı** (günlük toplamlar, 30 gün).
- **Hero Coin ekonomisi:** kazançlar azaldı (macera +3, her 10. bölüm +15; görev +4; düello galibiyeti +3; Ateşli Seri oyun başına 3;
  sandık 10-50). **Reklam İzle & Kazan** Market'in en üstünde: günde 5 kez +10.
- **Jokerler:** yeni **SATIR/SÜTUN TEMİZLE** (çubukta TEMİZLE; 50 coin): dokunulan karenin satırını ya da sütununu (ipucundaki ↔/↕ ile)
  temizler. Her oyunda yalnızca **1 ücretsiz DÖNDÜR**; diğer haklar stoktan ya da reklamla (oyun başına her jokerden bir kez), sonrası Market.
  DÖNDÜR 15 coin; 4'lü paket 95.
- **Kupa Kalkanı:** düelloyu kaybeden 20 coinle kupasını korur (günde 3; reklamla korumanın yanında).
- **Profil çerçeveleri:** BRONZ 300 … TAÇ 3.000 coin; profilde alınır, lig rozetinin çevresinde profilde, lig sıralamasında, arkadaş
  listesinde ve düelloda görünür.
- **Temalar:** KAHVE kaldırıldı (ödenen coin sunucuda iade edildi). Mağazada 10 tahta teması (400 / 750 / 1.200 / 2.000 coin);
  satıştan kalkan temalar sahiplerinde kalır. Rekorla ücretsiz açılma kalktı (1.5'te açılanlar korunur).

### 1.6.1'de değişenler (takılma ve ısınma, düello; rövanş için skor sunucusu 9.6.2)

Oyun ekranında tahtada hiçbir şey kıpırdamazken bile 26 animasyon sürekli oynuyordu. Ekran saniyede 60 kez yeniden birleştiriliyordu,
telefon ısınıp kendini yavaşlatınca oyun takılıyordu. 1.6.1'de ilk hamleden sonra oyun ekranında süren animasyon kalmaz.

- **Yıldızlar:** arka plandaki küçük yıldızlar yanıp sönmez, her biri kendi parlaklığında sabit durur.
- **Gizli ateş animasyonları:** Ateşli Seri kapalıyken görünmez halde oynayan 8 animasyon durur. Duraklatma kuralını, ateş
  katmanlarının kendi `animation` tanımları eziyordu (`!important` ile giderildi).
- **Kombo halkası ve ×2 karesi:** görünmezken atma animasyonları durur (halka kombo ×2'de açılınca yine atar).
- **Raf:** raftaki parçaların tuvali en çok 2x çözünürlükte çizilir (yeni parça girişinde ve parça kalkarken sık yeniden çizilir).
  Tahta, önizleme ve sürüklenen parça tam çözünürlükte kalır.
- **Ana menü:** dönen ışın katmanı yalnızca görünen daire kadar (240vmax yerine 112vmax; maske aynı yarıçapta biter). Görüntü aynı,
  katman ~%78 küçük.
- **Şampiyon rozeti:** parıltısı sabit (süzgeç animasyonu rozeti her karede yeniden boyuyordu; lig sıralamasında ve düelloda takılma).
- **Rövanş (sunucu 9.6.2):** maç sonunda TEKRAR DÜELLO (dostlukta TEKRAR DAVET ET) aynı rakibe teklif gönderir; rakip teklifi maç
  sonu penceresinde ya da menüde görür (maç bitince 2 dakika boyunca nabız 2,5-4 sn). İkisi aynı anda basarsa maç hemen kurulur
  (önceden ikisi de "yanıt bekleniyor"da kalıyor, davet 30 sn sonra düşüyordu). Dereceli maçın rövanşı kupalıdır; aynı iki oyuncu
  arasında günde 3 kupalı maçtan sonrası kupasız (pencerede ve maç sonu rozetinde yazar). Teklif beklenirken YENİ RAKİP ile rastgele
  rakip aranır; rakip müsait değilse (çıktı, başka maçta, rakip arıyor) dereceli maçta kendiliğinden yeni rakip aranır. Yapay zekâ
  rakipte aynı rakiple yeni maç. Dereceli maçta geçiş reklamı kuralı TEKRAR'da aynen işler. Sunucu 9.6.1'de TEKRAR eskisi gibidir
  (dereceli: yeni rakip; dostluk: davet) ve aynı anda gönderilen davetleri oyun kendisi eşleştirir (etiketi küçük olan kabul eder).
- **Davet:** maç sonu penceresindeyken de gelir; kabul edilince açık pencereler (Market, Temalar, Profil...) kapanır. Maç bitince
  açık kalan "düellodan çık" onayı kapanır. Maç sonunda rakip arkadaşlık isteği gönderirse düğme İSTEĞİ KABUL ET olur.
- **Arkadaşlar penceresi:** iPhone'da arama kutusuna dokununca sayfa yakınlaşıyor, pencere ekrana sığmıyordu (yazı 15 → 16 piksel,
  sayfada `maximum-scale=1`). Arama yapınca klavye kapanır; klavye kapanınca kayan sayfa yerine döner. Kart üstten sabit: arama
  sonucu ya da istek gelince yukarı zıplamaz. 320 piksel genişlikte satır taşması giderildi.
- Reklam kimlikleri ve kuralları (2 oyun VE 90 sn, ön yükleme, yeniden deneme, UMP) değişmedi. Reklam sağlığı raporunda sürüm `1.6.1`.

### 1.6.2'de değişenler (yalnızca iOS: Firebase ile indirme ölçümü)

Google Ads'in iPhone kampanyası (App kampanyası) reklamdan gelen indirmeleri ancak uygulamadaki bir ölçüm kütüphanesiyle sayabiliyor
(Android'de bunu Google Play kendisi yapar). 1.6.2'de iOS uygulamasına **Google Analytics for Firebase** eklendi; oyun dosyası,
Android ve reklam kuralları değişmedi.

- **Firebase projesi:** `hero-block` (Google Analytics bağlı), iOS uygulaması `tr.com.herouygulama.heropuzzle` (App Store kimliği
  6843172279). Ayar dosyası `ios/App/App/GoogleService-Info.plist` (Firebase'e göre gizli bilgi değildir; uygulamanın içinde de durur).
- **Kütüphane:** Xcode projesine Swift Package olarak `firebase-ios-sdk` 13.3.0 › `FirebaseAnalytics` (Xcode 26.2+ ister; derleme
  makinesinde 26.6 var). Firebase'in isteğiyle uygulama hedefinde `-ObjC` bağlayıcı seçeneği açık.
- **Başlatma:** `AppDelegate` açılışta `FirebaseApp.configure()` çağırır; ayar dosyası pakette yoksa başlatmaz (uygulama çökmez).
  iOS derlemesi dosyanın pakette olduğunu ve paket kimliğinin doğru olduğunu denetler.
- **Toplanan:** Firebase'in kendiliğinden topladıkları (ilk açılış = indirme, oturum, kullanım süresi, cihaz/iOS sürümü, ülke). Oyun
  kodu Firebase'e olay göndermez. Reklam kimliği (IDFA) yalnızca oyuncu takip iznini verdiyse kullanılır. Gizlilik politikası
  (12 Aralık 2026) buna göre güncellendi.
- **Google Ads:** Firebase › Proje ayarları › Entegrasyonlar › Google Ads bağlantısı; `first_open` (iOS) Google Ads'te indirme
  dönüşümü olarak içe aktarılır, iPhone kampanyası bu dönüşümle optimize edilir. Kişiselleştirilmiş reklam (yeniden pazarlama) kapalı.
- Oyun dosyası değişmediği için reklam sağlığı raporunda iOS 1.6.2 de `1.6.1` görünür.

### Skor sunucusu 9.9 (oyun değişmedi: yönetim panelinde Toplam kazanç)

- Genel bakışın başında ve Gelir sekmesinde **Toplam kazanç**: şimdiye kadar, bu ay, reklam, mağaza satışları; Gelir'de ay ay
  tablo, oyuncuların ödediği (brüt) ve kaynakların durumu. Tutarlar eline geçen (tahmini): reklam AdMob'un tahmini kazancı
  (geçen ay ve bu ay günlük rapordan, öncesi AdMob API'nin `MONTH` raporundan); Google Play, Play Console'un tahmini satış raporu
  (`sales/salesreport_YYYYMM.zip`, rapor kovasından; vergisiz fiyatın %85'i, iadeler düşülür; bağlı hesabın "Finansal verileri
  görüntüle" izni gerekir); App Store, App Store Connect günlük satış raporundaki uygulama içi satın almaların geliri (ürün
  kimliği `reklamsiz…` ya da `….heropuzzle`). Türk lirası dışındaki satışlar çevrilmeden ayrıca yazılır. Başlangıç 1 Eylül 2026.
- App Store günlük raporu artık satın almaları da okur; 9.9'dan önce okunmuş günler panel açılışlarında süre bütçesiyle bir kez
  yeniden alınır (satın almalar `apple-satis.json`'da süresiz). Google Play satışları `play-satis.json`'da (kapanmış aylar bir kez).
- Deneme: sahte Google/Apple sunucusuyla 21 denetim (AdMob ay ay, ZIP içinde UTF-16/UTF-8 satış raporu, iade ve kısmi iade,
  başka paket ve uygulama, App Store iadesi, kartlar ve tablo, önbellek, 403 uyarısı, eski günlerin yeniden alınması). Canlıda
  (19 Aralık 2026): reklam ₺117,17 + App Store 2 satış ₺134,56 = ₺251,73; Google Play'de henüz sipariş yok.

### 1.6.7'de değişenler (Android sürüm kodu 27 ve iOS 1.6.7: mağazanın puan penceresi)

- **Puan penceresi:** oyunu sevdiği belli olan oyuncuya mutlu bir anda (macerada bölüm bitti, günlük bulmaca çözüldü, düello
  kazanıldı, klasikte önceki rekor geçildi) mağazanın **kendi** puan penceresi açtırılır; yıldızlar uygulamadan çıkmadan verilir.
  Eklenti `@capacitor-community/in-app-review` 8.0.0 (Android: Google Play In-App Review 2.0.2; iOS: `AppStore.requestReview`).
  Öncesinde soru sorulmaz, düğme ve ödül yoktur (Google ve Apple kuralları; Apple uygulamanın kendi puan isteğini yasaklar).
- **Seyrek:** en az 8 bitmiş oyun ve 2 ayrı gün (1.6.7'den önce oynamış oyuncu 5 oyun, 1 gün sayılır); iki istek arasında en az 20
  gün, 365 günde en çok 3; sonuç kartı hâlâ en üstteyken (oyuncu oyuna döndüyse istenmez); reklam, reklam izni ya da satın alma
  sürerken ve reklam az önce kapandıysa değil; mağaza hata verirse (ör. Google Play dışından kurulmuş) sayılmaz, 3 gün sonra yeniden.
  Pencerenin gerçekten çıkıp çıkmayacağına mağaza karar verir. Uzaktan ayarda `puan: { acik: false }` gelirse hiç istenmez
  (sunucu bu alanı henüz göndermiyor: açık). Sitede hiç istenmez. Cihazda `blokKahramani.puan`.
- **Reklam kuralları değişmedi:** AdMob kimlikleri, 2 oyun + 90 sn, ön yükleme, yeniden deneme, UMP izin akışı aynı; puan penceresi
  AdManager'a yalnızca "reklam açık mı / az önce kapandı mı" diye sorar.
- **iOS:** yalnızca Capacitor'ın yönettiği `ios/App/CapApp-SPM/Package.swift`'e eklenti satırı girdi (bulut derlemesi `npx cap sync
  ios` ile zaten yeniden yazar); Info.plist, Xcode projesi ve Swift kodu değişmedi. `www-ios` `yama_ios.py` ile yeniden üretildi.
  App Store'un puan penceresi TestFlight'ta çıkmaz, yalnızca App Store'dan kurulan uygulamada.
- **Android:** paket aynı yükleme anahtarıyla imzalı (1.6.6 ile aynı parmak izi), pakette Firebase yok, reklam kimlikleri gerçek.
  Google Play'in puan penceresi yalnızca Google Play'den kurulan uygulamada çıkar.
- Deneme: uygulama taklidiyle 26 denetim (site, yeni ve eski oyuncu, eşikler, 20 gün, yıllık sınır, uzaktan kapatma, kart kapandı,
  mağaza hatası, klasik rekor, günlük bulmaca, düello galibiyeti, iOS); 1.6.6 denemesi yeni dosyayla 35/36 (tek fark sürüm yazısı).

### Skor sunucusu 9.8 (oyun değişmedi: duyurunun hedefi)

- Yönetim paneli › LiveOps › Uzaktan ayar › DUYURU › **Kimlere gösterilsin**: herkese (önceki davranış) ya da yalnızca Android
  uygulaması, iPhone/iPad uygulaması ya da site. Platform isteğin kökeninden ve tarayıcı kimliğinden anlaşılır (9.6'daki
  `istemci_platform`: Android `https://localhost` ya da WebView kimliği, iOS `capacitor://localhost`). Hedef dışındaki oyunculara
  `?a=config` duyurusuz döner, oyun kartı gizler; bu yüzden `?a=config` artık `Cache-Control: private` ve `Vary: Origin, User-Agent`.
  Önceki sürümün açık kalmış panel sayfasından kaydedilen ayar hedefi değiştirmez; hedef değişince duyurunun kimliği aynı kalır.
- İlk kullanım (19 Aralık 2026): yalnızca Android'de Google Play'de puan ve yorum isteği (ödülsüz: Google ödül karşılığı puan
  istemeyi yasaklar), bağlantı oyunun Google Play sayfası, son gün 4 Ocak 2027. App Store kuralları uygulama içinde özel puan
  isteğine izin vermediği için iPhone/iPad'e ve siteye gösterilmez.
- Deneme: yerel sunucu 9.8 ile 81 denetim (dört hedef × altı istemci, eski panel sayfası, geçersiz hedef, kapalı duyuru, başlıklar);
  canlı sunucuda Android, iOS ve site istekleri ayrı ayrı denetlendi (reklam sıklığı ayarı değişmedi).

### 1.6.6'da değişenler (Android sürüm kodu 26 ve iOS 1.6.6; skor sunucusu 9.7 gerekir: Hero Coin'e değer)

- **KAYBETTİN ekranı:** ödüllü reklamın altında **"60 HERO COIN İLE DEVAM ET"**: tahta temizlenir, oyun sürer (reklamdaki ikinci
  şansla aynı; oyun başına bir kez, reklamla ya da coinle). Ödüllü reklam sunulamasa da görünür. Coin yetmezse Market'in coin
  bölümü açılır: eksik miktar yazılır, Reklam İzle & Kazan (+10) parlar.
- **Macera:** hamle sınırlı bölümde hamle bitince **"+5 HAMLE"**: ödüllü reklam ya da 40 Hero Coin (bölüm denemesi başına bir kez;
  tahta ve skor olduğu gibi kalır; raftaki parçalardan biri hâlâ sığıyorsa sunulur).
- **Market:** coin yetmeyince uyarı reklamla kazanmayı da söyler ve Reklam İzle & Kazan düğmesi birkaç saniye parlar.
- **Yanlışlıkla reklam tıklaması:** AdMob raporunda Android 1.6.1'in tıklama oranı yüksekti (son 7 gün: şerit %8, geçiş %13).
  Şerit reklamla en alttaki düğmeler (jokerler) arasındaki boşluk 6 → 16 px; geçiş reklamı (uygulamada) REKLAM ARASI penceresi
  0,6 sn göründükten sonra açılır (düğmeye hızlı ikinci dokunuş reklama gelmez). 2 oyun + 90 sn kuralı, ön yükleme, yeniden
  deneme ve izin akışı değişmedi.
- **Sunucu 9.7** (`yamala97.py`): cüzdanda yeni işlem `harca` (`urun: devam | hamle`, istek kimliğiyle bir kez); coin sunucuda düşülür,
  bakiye yetmezse `yetersiz`. Fiyatlar yönetim panelinde (OYUN EKONOMİSİ: "Kaybedince devam", "Macera +5 hamle"; 0: coin seçeneği
  kapalı, yalnızca reklam). Panelde son 24 saatin devam / +5 hamle sayısı ve harcanan coin. Sunucu 9.7 değilse oyun coin
  seçeneğini göstermez (yalnızca reklam; eski davranış). Eski oyun sürümleri yeni sunucudan etkilenmez.
- Deneme: yerel sunucu 9.7 ile 36 denetim: devam, coin yetmeyince Market, macera +5 hamle, eski sunucu, fiyat 0, İngilizce.
- iOS 1.6.6: `www-ios` `yama_ios.py` ile yeniden üretildi (ortak oyun dosyasının aynısı); iOS yapılandırmasına dokunulmadı.

### 1.6.5'te değişenler (yalnızca Android, sürüm kodu 25: acil düzeltme, reklamlar)

- **Firebase Android'den çıkarıldı.** 1.6.3-1.6.4'te (Google Analytics for Firebase, firebase-bom 35.3.0) Android'de reklam yükleme
  başarısı belirgin düştü (oyunun reklam sağlığı raporu, 18 Aralık 2026: oyun arası 1.6.1'de %69, 1.6.3'te %27, 1.6.4'te %3;
  ödüllü %58 → %22 → %3; hatalar çoğunlukla "0 iç hata" ve "3 doldurulamadı"). İki sürümde reklamı etkileyebilecek tek yerel
  değişiklik Firebase'di; `android/app/build.gradle` 1.6.1'deki haline döndü (Capacitor'ın standart google-services bloğu),
  `google-services.json` `android/firebase-ayar/`'a taşındı (app/ klasöründe olmadığı için eklenti uygulanmaz). Bulut derlemesi
  artık pakette Firebase olmadığını denetler. Firebase'i yeniden eklemeden önce gerçek cihazda reklam yüklemesi sınanmalı.
- Oyun dosyasında yalnızca sürüm (`OYUN_SURUM` 1.6.5, reklam sağlığı raporunda 1.6.4'ten ayrılsın diye). iOS'a dokunulmadı:
  iOS'ta reklam yükleme %97; `www-ios` bir sonraki iOS derlemesinden önce `yama_ios.py` ile yeniden üretilmeli (yalnızca sürüm yazısı farklı).
- Sunucuda oyun arası reklam sıklığı 18 Aralık'ta 3 → 2 "TEKRAR OYNA"da bir (ilk 3 oyun reklamsız; uygulamanın 2 oyun ve 90 sn kuralı aynı).

### 1.6.4'te değişenler (Android sürüm kodu 24 ve iOS 1.6.4: oyun telefonun diliyle açılır)

- **Dil (oyun dosyası `www/index.html`):** oyuncu dil seçmediyse oyun artık telefonun dil ayarıyla açılır: telefonun dil
  listesindeki (`navigator.languages`) ilk Türkçe ya da İngilizce dil; ikisi de yoksa İngilizce. Telefonun dili değişirse oyun da
  sonraki açılışta ona uyar. Ana menüden (ya da takma ad penceresinden) dil seçilirse seçim `blokKahramani.dil`'de saklanır ve
  telefonun dili ne olursa olsun hep o kullanılır (eskiden olduğu gibi). Önceden oyun ilk açılışta her zaman Türkçeydi; dil
  seçmemiş eski oyuncularda telefonu İngilizce olanlar güncellemeyle İngilizce görür. Reklam sağlığı raporunda sürüm `1.6.4`.
- **iOS (17 Aralık 2026, izinle):** `www-ios/index.html` `yama_ios.py` ile yeniden üretildi (yine `www/index.html`'in aynısı);
  böylece iOS'a 1.6.3'ün takma ad değişikliği de geçti (iOS oyun dosyası 1.6.1'deydi). iOS'ta WKWebView'in `navigator.language`'ı
  uygulamanın dilidir: telefonun dil listesi uygulamanın dilleriyle (`CFBundleLocalizations`: tr, en) eşleştirilir, eşleşme
  yoksa `CFBundleDevelopmentRegion` kullanılır. Türkçe ya da İngilizce olmayan iPhone'larda da oyun İngilizce açılsın diye
  `ios/App/App/Info.plist`'te `CFBundleDevelopmentRegion` `tr` → `en` yapıldı (Android'deki kuralın aynısı; takip izni
  açıklaması da bu telefonlarda İngilizce görünür). iPhone'da Ayarlar › Hero Block › Dil'den uygulama dili ayrıca seçilebilir.
- Play mağazasının İngilizce (en-GB) sayfasına 17 Aralık 2026'da İngilizce ekran görüntüleri (8 telefon, 8 tablet) eklendi.
- AdMob kimlikleri ve reklam kuralları (2 oyun VE 90 sn, ön yükleme, yeniden deneme, UMP) değişmedi.

### 1.6.3'te değişenler (yalnızca Android, sürüm kodu 23: takma ad ilk oyundan sonra, Firebase ile indirme ölçümü)

Reklamdan gelen yeni oyuncuların çoğu ilk açılıştaki zorunlu **TAKMA ADINI BELİRLE** penceresinde kalıyordu (geçme düğmesi yoktu;
16 Aralık'ta son 8 saatte açılan en az 20 cihaz hâlâ `Oyuncu_XXXX` adında ve hoş geldin bakiyesindeydi). Ayrıca Google Play'in
saydığı "kurulum"ların çoğu uygulamayı hiç açmıyordu (Play Console, 28 gün: 457 cihaz edinme, 111 ilk açılış).

- **Takma ad (oyun dosyası `www/index.html`):** yeni oyuncu ilk açılışta doğrudan oynar. Pencere ancak en az bir oyun (klasik,
  günlük, macera bölümü ya da düello) bittikten sonraki ana menüde çıkar; **ŞİMDİLİK GEÇ** hep görünür (Android'de geri tuşu da
  geçer) ve geçilirse uygulama yeniden açılana dek sorulmaz. Ad seçmeyen oyuncu sunucunun verdiği `Oyuncu_XXXX` adıyla oynar (skor
  tablosu ve düello açık). Kullanım Koşulları ve 13 yaş onayı ad seçilirken alınır (değişmedi). Cihazda yeni anahtar:
  `blokKahramani.oynadi`. Reklam sağlığı raporunda sürüm `1.6.3`.
- **iOS değişmedi:** iOS oyun dosyası `www-ios/index.html` ayrı ve dokunulmadı. iOS derlemesi `www-ios`'un güncel olmasını denetler;
  bu değişiklik iOS'a geçirilecekse önce `python3 scripts/ios-kimlik/yama_ios.py www/index.html www-ios/index.html`.
- **Firebase (Android):** `hero-block` projesine Android uygulaması `tr.com.herouygulama.heroblock` ("Hero Block Android",
  `1:196912923098:android:fb38f8c20efedd85e900e3`) eklendi. Ayar dosyası `android/app/google-services.json` (gizli bilgi değildir).
  `app/build.gradle`: `firebase-bom` 35.3.0 › `firebase-analytics`; google-services eklentisi artık zorunlu (dosya yoksa ya da başka
  paketinse derleme durur). Bulut derlemesi dosyayı ve pakette Firebase Analytics'in olduğunu denetler. Oyun kodu Firebase'e olay
  göndermez; Firebase'in kendiliğinden topladıkları (ilk açılış, oturum, kullanım süresi, cihaz/Android sürümü, ülke, reklam kimliği).
  Gizlilik politikası ve destek sayfası 16 Aralık 2026'da buna göre güncellendi; Play Console › Veri güvenliği formu da güncellenmeli.
- **Google Ads:** Android `first_open` (Firebase) Google Ads'te dönüşüm olarak içe aktarılınca Android kampanyası "kurulum" yerine
  "ilk açılış"a göre optimize edilebilir (uygulamayı hiç açmayan kurulumlar sayılmaz).
- AdMob kimlikleri ve reklam kuralları (2 oyun VE 90 sn, ön yükleme, yeniden deneme, UMP) değişmedi.

## Derleme (bilgisayar gerekmez)

İkisi de GitHub'da, **Actions** sekmesinden **Run workflow** ile çalışır:

- **Android · Google Play paketi (AAB)**: imzalı `.aab` üretir. Çalıştırma bitince sayfanın altındaki **Artifacts** bölümünden indirilir, Play Console'a yüklenir. Her yüklemede **sürüm kodu** bir öncekinden büyük olmalı (ilk paket 1 idi; sonraki 2, 3...).
- **iOS · App Store Connect'e yükle**: GitHub'ın Mac sunucusunda (macOS 26, Xcode 26) derler, Apple'ın bulut imzasıyla imzalar ve App Store Connect'e (TestFlight) gönderir; Mac gerekmez, sertifika ya da profil dosyası hazırlanmaz. Sürüm çalıştırırken yazılır (ör. 1.5), derleme numarası kendiliğinden artar. **yukle** kutusu işaretsizken yalnızca derleme denemesi yapılır (yükleme yok; Apple hesabı ve gizli bilgi gerekmez). Arşiv imzasız alınır (Google kütüphanelerinin eski imzaları kaldırılır), dağıtım imzasını Apple'ın bulut imzası atar: hesapta kayıtlı cihaz, sertifika ya da profil dosyası gerekmez. `admob.config.json` › `ios` bölümünde Google'ın test kimlikleri varken yükleme yapılmaz.

### Gerekli gizli bilgiler

GitHub › Settings › Secrets and variables › Actions › **New repository secret**

| Ad | Ne |
| --- | --- |
| `ANDROID_KEYSTORE_BASE64` | Yükleme anahtarı dosyasının (`heroblock-yukleme-anahtari.jks`) base64 hâli |
| `ANDROID_KEYSTORE_PASSWORD` | Yükleme anahtarının şifresi |
| `APPLE_TEAM_ID` | Apple geliştirici takım kimliği (10 karakter; developer.apple.com › Account › Membership details) |
| `APPSTORE_API_KEY_ID` | App Store Connect API anahtarının Key ID'si (App Store Connect › Kullanıcılar ve Erişim › Entegrasyonlar › App Store Connect API › Takım Anahtarları › **+**; erişim **Admin**, bulut imzası için gerekli) |
| `APPSTORE_API_ISSUER_ID` | App Store Connect API Issuer ID (aynı sayfanın üstünde) |
| `APPSTORE_API_PRIVATE_KEY` | İndirilen `AuthKey_XXXX.p8` dosyasının içeriğinin tamamı (BEGIN/END satırları dahil; dosya yalnızca bir kez indirilebilir) |

> Yükleme anahtarı, şifreler ve `.p8` dosyası **hiçbir zaman** bu depoya konmaz (`.gitignore` bunları dışarıda tutar).
> Yükleme anahtarını kaybetmemek için iki ayrı yerde sakla.

## Android Studio ile AAB (App Bundle)

Bir kez, bu klasörde (`uygulama/`):

```bash
npm ci                     # Capacitor ve AdMob paketleri (node_modules)
npx cap sync android       # oyun dosyaları ve reklam ayarları Android projesine kopyalanır
npx cap open android       # Android Studio açılır (ya da Android Studio'da uygulama/android klasörünü aç)
```

Android Studio'da **Build › Generate Signed App Bundle or APK › Android App Bundle**'ı seç, yükleme anahtarını (`heroblock-yukleme-anahtari.jks`, takma ad `upload`) ve şifresini gir, **release**'i seç. Çıkan dosya: `android/app/release/app-release.aab`. Sürüm `android/app/build.gradle` içinde: şu an **1.0.11, sürüm kodu 12**. Her Google Play yüklemesinde sürüm kodu bir öncekinden büyük olmalı (bulut derlemesinde `-PhbSurumKodu=` ile verilir).

Oyun ya da reklam kimlikleri değişince yeniden `npx cap sync android` çalıştır.

## Elle derleme (komut satırı, isteğe bağlı)

```bash
npm ci
npx cap sync
# Android (android/keystore.properties dosyası ya da HB_STORE_* ortam değişkenleriyle imzalanır)
cd android && ./gradlew bundleRelease   # build.gradle'daki sürüm (1.2, kod 14); başka sürüm için: -PhbSurum=1.2.1 -PhbSurumKodu=15
# iOS: Mac'te ios/App/App.xcodeproj dosyasını Xcode ile aç › Product › Archive
```

`android/keystore.properties` örneği (depoya girmez):

```properties
storeFile=/tam/yol/heroblock-yukleme-anahtari.jks
storePassword=ŞİFRE
keyAlias=upload
keyPassword=ŞİFRE
```

## Uygulama görünümü ve geri tuşu

- **Başlık çubuğu yok, kenardan kenara:** oyun durum ve gezinme çubuklarının arkasına uzanır (koyu zemin, açık simgeler). `MainActivity` önce Capacitor'un temasını (`AppTheme.NoActionBar`) kurar, kenardan kenara görünümü **sonra** açar; sıra ters olursa Android 12 ve sonrasında üstte "Hero Block" yazan bir başlık çubuğu çıkar. Pencere zemini oyunun koyu rengi (`@color/hbArkaPlan`, `#050817`).
- **Web sitesi gibi değil:** sayfa kaymaz, esnemez; oyunun altındaki şirket bilgisi şeridi uygulamada yok (bilgiler ve gizlilik, koşullar, destek bağlantıları ana menüde). Skor tabloları (**EN YÜKSEK SKORLAR** ve **LİG SIRALAMASI**) ana menüde **SIRALAMA** düğmesiyle açılır; ana menü tek ekrana sığar (360×740'ta da, altta reklam şeridiyle).
- **ANA MENÜ düğmesi (⌂):** üst bilgide solda, yanında yeniden başlat. Oyunu duraklatır: ana menü kartının üstünde **DURAKLATILDI**, **DEVAM ET** ile kaldığın yerden sürer. Düelloda bu düğme çıkışı sorar (çıkan hükmen kaybeder); günlük bulmacadan çıkış da bu düğmeyle (oynanmışsa önce sorar).
- **Açılış:** ana menüden önce görünmez bir kalem el yazısıyla "Hero Block" yazar (Hero camgöbeği-mavi, Block altın); yazı parlar, oyunun renklerinde bloklar saçılır, ekran ana menüye yumuşakça açılır. Toplam yaklaşık 2 saniye; dokununca, bir tuşa ya da geri tuşuna basınca hemen geçilir. Video yok: oyunun içinde SVG (kalem çizgileri `stroke-dashoffset` ile yazılır; parıltı, bloklar ve kararma yalnızca opaklık ve dönüşüm). Yazı oyun hazır olunca başlar; reklam izni penceresi, banner ve bildirimler açılış bitince görünür. "Hareketi azalt" açıksa yazı çizilmeden belirir. Yazı: Hershey Script 1 harfleri (kamu malı), harfler arası bağlantılarla beş kesintisiz kalem çizgisi.
- **Akıcı sürükleme:** uygulama ekranın en yüksek yenileme hızını ister (90, 120, 144 Hz; pil tasarrufunda ya da 60 Hz ayarında sistem düşürür). Sürüklenen parça kendi GPU katmanında yalnızca `translate3d` ile yer değiştirir; parmağın konumu karede bir kez işlenir; hedef kare ve önizleme yalnızca kare değişince hesaplanır; tahtanın katmanları sürüklerken yeniden çizilmez. Parça doğrudan parmağın gerçek konumuna kilitli (tahmin ya da yumuşatma yok); hedef kare iki karenin arasında gidip gelmesin diye histerezisli (değişmesi için parmak ortayı ~0,1 kare geçmeli).
- **Oyun hissiyatı:** raftaki parçaya dokununca parça 80 ms'de tahta boyuna büyür ve parmağın üstüne çıkar (merkezi parmağın 1,9 kare yukarısında; 4-5 kare boyda parçalarda alt kenar en az 0,5 kare yukarıda; yatayda dokunulan nokta orantılı olarak parmağın hizasında); parmağın altında gösterge çizilmez. Parçanın oturacağı yerde kendi renginde %35 opak gölge. Bırakınca parça 60 ms'de gölge hücrelere oturur (oyun hemen işlenir; ses, yerleşme parıltısı ve patlama parça oturunca). Satır/sütun tamamlama önizlemesi ve patlama efektleri 1.0.10'daki gibi. Üç parça da kullanılınca yeni üçlü soldan sağa 45 ms arayla, `cubic-bezier(0.34, 1.56, 0.64, 1)` ile 220 ms'de 0,2 → 1,08 → 1 büyür; her parçanın çevresinde 3-4 minik parıltı. "Hareketi azalt" açıksa oturma, esnek büyüme ve parıltı yok.
- **Ana menü müziği:** ses dosyası yok; sıcak, sakin bir ambiyans Web Audio ile çalınırken üretilir: 75 BPM, yalnızca sine ve triangle, bütün müzik kanalı 700 Hz alçak geçiren süzgeçten geçer. Bas pedi C3 → A2 → F2 → G2, Cmaj7 / Am9 arpejleri (130-523 Hz), E4 G4 B4 D5 C5 arasında seyrek melodi; her nota 0,2 sn girer, 0,9 sn'de söner. Düzeyi oyun içi efektlerin ~%28'i; müziğin aç/kapası ve SES cihazda saklanır.
- **Android geri tuşu:** açık pencereyi kapatır; oyundaysan ana menüye döner (oyun kayıtlı, **DEVAM ET** ile sürer); düello aramasını iptal eder; düelloda (çıkış = hükmen yenilgi) ve günlük bulmacada önce sorar; maç sonu ekranından ana menüye; oyun bittiyse yeni oyunla ana menüye; ana menüdeyken uygulamayı arka plana alır.

## Hesap, kupa ve lig, düello, arkadaşlar (1.2)

1.2'de bağlantıyla düello, **ARKADAŞINA MEYDAN OKU** ve seviye / rütbe (XP) kalktı; yerlerine tek bir rekabet sistemi geldi. Hepsi
skor sunucusunun **7. sürümüyle** çalışır (`skor.herouygulama.com.tr/index.php`, PHP 7.4+ ve `pdo_sqlite`; kayıtlar veri klasöründeki
`hb.sqlite` veritabanında). Sunucu 7'ye geçmeden 1.2 yayınlanırsa hesap açılamaz: düello ve arkadaşlar "bağlanılamadı" der, klasik oyun
ve haftalık tablo çalışmaya devam eder.

- **Sessiz hesap:** ilk açılışta sorusuz, anonim bir hesap açılır. Cihaz 256 bitlik rastgele bir anahtar üretir (sunucu yalnızca
  özetini saklar). Etiket `#HBXXXX`, ilk ad `Oyuncu_XXXX`. Ana menünün en üstündeki profil kartı (lig rozeti, ad, kupa, lig çubuğu)
  profil penceresini açar: ad değiştirme (Kullanım Koşulları onayıyla, 13+), etiketi kopyalama, galibiyet / mağlubiyet / en yüksek
  kupa, **HESABIMI SİL** (iki dokunuş; hesap, kupalar, arkadaşlar ve haftalık kayıtlar sunucudan silinir).
- **Kupa ve lig:** kazanan +25 kupa ve +1 joker hakkı, kaybeden −15 (0'ın altına inmez). Ligler: **Bronz** 0–299, **Gümüş** 300–699,
  **Altın** 700–1199, **Elmas** 1200–1999, **Şampiyon** 2000+. Maç sonunda ödüllü reklamla **KUPAYI VE ÖDÜLÜ 2X KATLA** (kazanan:
  +50 kupa, +2 joker) ya da **KUPANI KORU** (kaybeden); maç başına bir kez, 10 dakika içinde.
- **DÜELLO BAŞLAT:** kupası ±150 içindeki gerçek bir oyuncu aranır; 4 sn'de bulunamazsa sunucu kupası yakın, gerçekçi adlı bir yapay
  zekâ rakip atar. İki oyuncu aynı tohumla (aynı parçalar) kendi tahtasında en çok 3 dakika oynar; üstteki panel rakibin anlık
  puanını ve doluluk yüzdesini gösterir (saniyede bir yoklama). Tek hamlede 2+ çizgi patlatan rakibine **çelik taş** fırlatır: rakibin
  tahtası bir sıra yukarı kayar, en alta kilitli bir çelik sıra girer (üst sıra doluysa tahta taşar). Çelik normal tek çizgiyle
  silinmez; yanında 2+ çizgilik patlatma ya da **KARE SİL** jokeri kırar. Tahtası önce dolan / taşan kaybeder, süre dolunca yüksek puan
  kazanır, çıkan ya da 10 sn ses vermeyen hükmen kaybeder. Joker maç başına en çok 2 kez (hakkı yoksa ödüllü reklamla +1), ikinci şans
  yok. Düello tek kişilik oyunu ve rekoru etkilemez; bitince tek kişilik oyun kaldığı yerden sürer.
- **ARKADAŞLAR:** etiketle ya da adın başıyla arama, istek (gerçek rakibe maç sonunda da), kabul / ret, çıkarma, engelleme, şikayet;
  menüdeki rozet gelen istekleri sayar. Çevrimiçi arkadaşa **dostluk maçı** daveti (30 sn geçerli, kupasız; maç sonunda **TEKRAR
  DAVET ET**). Uygulama açıkken hesap birkaç saniyede bir çevrimiçi sinyali gönderir.
- **Skor tabloları:** **SIRALAMA** iki sekme açar: **EN YÜKSEK SKORLAR** (klasik oyunun haftalık ilk 10'u; puan hesabın adıyla
  kendiliğinden gider) ve **LİG SIRALAMASI** (kupaya göre ilk 10).
- **Hesabını Koru (Google ile Bağla), yalnızca Android:** uygulamanın kendi eklentisi `HBGooglePlugin` (`MainActivity`'de
  `registerPlugin`) Android Credential Manager ile Google'da oturum açar (`androidx.credentials` 1.3.0,
  `com.google.android.libraries.identity.googleid` 1.1.1) ve Google'ın kimlik belgesini (ID token) oyuna verir; sunucu belgeyi
  Google'a doğrulatır ve yalnızca Google hesabının değişmez numarasını (`sub`) saklar. Yeni telefonda **BAŞKA CİHAZDAKİ HESABIMI GETİR**
  hesabı geri getirir. **Kapalı gelir:** düğme yalnızca sunucudaki `GOOGLE_ISTEMCI` dolu olduğunda görünür. Açmak için Google Cloud
  Console'da (aynı proje) bir OAuth **Web uygulaması** istemcisi (kimliği `GOOGLE_ISTEMCI`'ye yazılır) ve paket adı
  `tr.com.herouygulama.heroblock` ile, Play uygulama imzalama anahtarının (SHA-1 `74:22:14:4E:15:FF:73:2A:AF:0C:01:1D:A3:59:75:2E:B4:2B:62:7F`)
  ve yükleme anahtarının (SHA-1 `74:52:68:6B:DB:38:33:04:C4:BD:6C:CB:4B:B7:ED:EA:60:96:B3:BF`) parmak izleriyle birer **Android**
  istemcisi oluşturulur; OAuth izin ekranı yayınlanır. iPhone'da üçüncü taraf oturum yok (Apple 4.8).
- **Paylaşım:** bağlantı paylaşan özellik kalmadı (etiket panoya kopyalanır); `@capacitor/share` eklentisi pakette durur ama oyun
  onu kullanmaz. **Android App Links 1.2'de kalktı** (manifestte site için intent-filter yok). Sitedeki `/.well-known/assetlinks.json`,
  güncellemeyen 1.0.11–1.1 sürümleri için kalır; eski `?duel=` / `?challenge=` bağlantıları tanıtım sayfasında "Düellolar artık gerçek
  zamanlı" notunu gösterir.

## Reklamlar (Google AdMob)

Uygulama, `@capacitor-community/admob` (8.3.0) eklentisiyle reklam gösterir. Sitede reklam yoktur.

- **Şerit (banner):** ekranın en altında, güvenli bölgenin üstünde; Google'ın uyarlanabilir boyu (telefonda yaklaşık 50-70, tablette 90 dp). Alanı sabittir: banner istendiği anda ayrılır (bu cihazdaki son banner boyu; ilk açılışta genişliğe göre tahmin), banner yenilenirken ya da yüklenemediğinde korunur. Tahta, raf ve jokerler hep onun üstünde kalır, banner gelip gidince zıplamaz. Reklamsız oyunda (ve reklam izni yoksa) alan kalkar.
- **Oyun arası reklam:** ilk 2 oyunda çıkmaz. **Android (1.1'den beri) ve iOS (1.5'ten beri):** son geçiş (ya da sonuna kadar izlenen ödüllü) reklamından bu yana en az 2 oyun **ve** en az 90 sn geçmişse çıkar; geçiş ve ödüllü reklam açılışta ve her reklam kapanınca önceden yüklenir, yüklenemezse 3, 6, 12, 24, 30… sn arayla en çok 8 kez yeniden istenir; hazır değilse oyuncu bekletilmez; izin (UMP) bilgisi açılışta hemen istenir, SDK izin süreci bitince başlatılır (iOS'ta yeniden deneme 60 sn arayla). TEKRAR OYNA ve oyun sonundaki ANA MENÜ aynı kurala bağlı. Düello da bir oyun sayılır. Bu sıklık (ilk kaç oyun reklamsız, kaç **TEKRAR OYNA**'da bir, iki reklam arasında en az kaç saniye; 0 = kapalı) yeni sürüm yayımlamadan skor sunucusunun yönetim panelindeki **Uzaktan ayar** bölümünden değiştirilir: uygulama açılışta `https://skor.herouygulama.com.tr/index.php?a=config` adresini okur, son alınan ayarı cihazda saklar. Ana menüdeki kısa duyuru da aynı yerden yazılır.
- **Ödüllü reklam:** isteğe bağlıdır. Hakkı biten jokere +1 hak verir. **KAYBETTİN** penceresindeki **REKLAM İZLE — TAHTAYI TEMİZLE VE DEVAM ET** düğmesiyle oyun başına bir kez ikinci şans verir: tahtadaki bütün bloklar patlar, skor, kombo ve eldeki parçalar aynen kalır. Düello sonunda **KUPAYI VE ÖDÜLÜ 2X KATLA** / **KUPANI KORU**; düelloda hakkı biten jokere +1 (maç sürer, rakibe "reklam izliyor" görünür). Android'de ödüllü reklam yüklenmediyse düğme "hazırlanıyor" durumunda ve pasif.
- **İzin:** AB, AEA, Birleşik Krallık ve İsviçre'de açılışta Google'ın izin penceresi (UMP) çıkar. Oyuncu kararını menüdeki **REKLAM GİZLİLİK AYARLARI** ile değiştirebilir. **iOS:** Google'ın izin penceresinden sonra, reklamlar başlamadan önce Apple'ın uygulama takip izni (ATT) bir kez sorulur. Penceredeki açıklama `ios/App/App/Info.plist` › `NSUserTrackingUsageDescription` (Türkçe) ve `en.lproj` / `tr.lproj` › `InfoPlist.strings`'te. İzin verilmese de reklamlar kişiselleştirilmeden çıkar, oyunun tamamı oynanır. Bu yüzden App Store Connect › Uygulama Gizliliği'nde reklam verisi "sizi izlemek için kullanılan veri" olarak bildirilir (Google'ın listesi: developers.google.com/admob/ios/privacy/data-disclosure).

### Kimlikler: tek dosya, `admob.config.json`

Bütün AdMob kimlikleri yalnızca **`uygulama/admob.config.json`** dosyasındadır. **Android: gerçek kimlikler** (1.0.11'den başlayarak; AdMob hesabı `pub-1035107027510605`, uygulama `ca-app-pub-1035107027510605~7969060635`; şerit, oyun arası ve ödüllü reklam birimleri aynı hesabın). Kendi reklamına dokunma: geçersiz tıklama hesabı riske atar. Deneme APK'sını kendi telefonunda açacaksan telefonu AdMob › Ayarlar › Test cihazları'na ya da aşağıdaki `testDevices`'a ekle; o telefonda yalnızca test reklamı çıkar. **iOS: gerçek kimlikler** (App Store sürümü 1.0.11'den başlayarak; aynı AdMob hesabı, uygulama `ca-app-pub-1035107027510605~6888817214`; şerit, oyun arası ve ödüllü reklam birimleri aynı hesabın). TestFlight'ta da kendi reklamına dokunma; iPhone'unu AdMob › Ayarlar › Test cihazları'na ekleyebilirsin. App Store'da yayına girince AdMob'daki iOS uygulamasını App Store kaydına bağla: AdMob'daki iOS uygulaması eski (onay almayan) App Store kaydı için açılmıştı; yeni kayıt **Hero Block** (`id6843172279`, `tr.com.herouygulama.heropuzzle`) ile bağlanana kadar AdMob "İnceleme gerekli · Sınırlı reklam sunumu" gösterir. Bağlamak kimlikleri değiştirmez (AdMob › Uygulamalar › uygulama › Uygulama ayarları › Uygulama mağazası ayrıntıları › Mağaza ekle).

| Alan | Ne | Biçim |
| --- | --- | --- |
| `android.appId`, `ios.appId` | Uygulama kimliği (AdMob › Uygulamalar › uygulama ayarları) | `ca-app-pub-…~…` |
| `banner`, `interstitial`, `rewarded` | Reklam birimleri: şerit, oyun arası, ödüllü | `ca-app-pub-…/…` |
| `testDevices` | Gerçek kimliklerle kendi telefonunda denerken o telefonun test cihazı kimliği (Logcat'te `setTestDeviceIds` satırında yazar). O telefonda yalnızca test reklamı çıkar | `["33BE…"]` |

Gerçek kimlikleri yazınca `npx cap sync` çalıştır. Gerisi kendiliğinden olur:

- **Android:** `android/app/build.gradle` uygulama kimliğini her derlemede bu dosyadan okuyup `AndroidManifest.xml`'deki `com.google.android.gms.ads.APPLICATION_ID`'ye yazar ve oyunun okuduğu kopyayı yalnızca Android kimlikleriyle yeniden yazar.
- **iOS:** `npx cap sync` sonrasında `scripts/admob-ayarla.mjs` çalışır ve uygulama kimliğini `ios/App/App/Info.plist` › `GADApplicationIdentifier`'a yazar.
- **Oyun:** reklam birimlerini uygulamanın içine konan kopyadan okur (her platformun kopyasında yalnızca kendi kimlikleri: Android paketinde iOS'unkiler, iOS paketinde Android'inkiler yoktur). Dosya yoksa ya da bir kimlik bozuksa o reklam türü hiç istenmez; Google'ın test kimliklerine dönülmez.
- **Denetim:** biçimi yanlış (`~` ile `/` karışmış) ya da başka hesaba ait bir kimlik varsa `npx cap sync` ve Android derlemesi hata verip durur. Android derlemesi ayrıca dosya yoksa ya da Android bölümünde Google'ın test kimlikleri varsa durur: Android paketine yalnızca gerçek kimlikler girer (kendi cihazında denemek için `testDevices`). Elle denetlemek için `npm run admob` çalıştır.

Sitenin kökünde `app-ads.txt` yayında: `google.com, pub-1035107027510605, DIRECT, f08c47fec0942fa0` (AdMob mağazadaki geliştirici sitesinde, https://heroblock.herouygulama.com.tr/app-ads.txt, arar).

## Günlük görevler ve ses

- **Günlük görevler:** ana menüde profil kartının yanındaki görev düğmesine dokununca her gün yenilenen 3 görev (ör. 15 çizgi patlat, KOMBO ×2 yap, tek oyunda 7.500 puan). Üçü bitince **ÖDÜLÜ AL**: seçilen jokere +1 hak (oyun başına ücretsiz hak bitince kullanılır, süresi dolmaz). Düello galibiyetinin joker ödülü de aynı yere eklenir.
- **Ses motoru:** bütün efektler Web Audio ile anında üretilir (ses dosyası yok); kombolarda patlatma sesi pentatonik gamda bir nota yükselir. Ana menüdeki **SES** kaydırıcısı (%0-%100) ana kazancı sürer (efektler ve menü müziği); çıkışta yumuşak sıkıştırıcı ve tavan cızırtıyı önler. Ses bağlamı ilk dokunuşta kurulur.
- **iPhone ve iPad ses oturumu:** `ambient` (oyunda `navigator.audioSession.type = "ambient"`, uygulamada `AppDelegate` › `AVAudioSession` `.ambient`). Oyunun sesleri başka uygulamanın müziğiyle (Spotify, Apple Music) karışır, onu durdurmaz; kilit ekranında ve Denetim Merkezi'nde medya kartı çıkmaz. Telefon sessiz moddayken oyun sesleri de susar. Oyun hiç `<audio>` öğesi kullanmaz (bir `<audio>` çalmak oturumu `playback`e alır). `Info.plist`'te `UIBackgroundModes` / `audio` yok; iOS derlemesi eklenirse durur.
- **Android tablet sesi:** kısa kenarı en az 600 dp olan Android cihazda ses tamponu ~50 ms (`latencyHint: 0.05`; telefonda `interactive`, gecikme artmaz): büyük ve 120 Hz ekranda patlama efektleri sırasında ses cızırdamaz. Sesler tamponun dörtte biri kadar (4-15 ms) ileriye planlanır; aynı anda en çok 36 ses çalar (aşılırsa en eski efekt 15 ms'de kısılır); notalar doğrusal girişle (en az 3 ms), gürültü katmanları 1,5 ms girişle başlar (tık / patlama olmaz). Örnekleme hızı cihazınki (yeniden örnekleme yok); ses dosyası yok.

## Reklamsız oyun (uygulama içi satın alma)

Uygulama, `@capgo/native-purchases` (8.9.16; Google Play Billing 9, iOS StoreKit 2) eklentisiyle **tek seferlik** bir ürün satar: **REKLAMSIZ OYUN**. Ayrıca Market'te tüketilebilir **Hero Coin paketleri** (Google Play'de 1.3'ten, App Store'da 1.5'ten beri; aşağıya bak). Satın alan oyuncuda şerit ve oyun arası reklam çıkmaz; ödüllü reklamlar (joker hakkı, ikinci şans) isteğe bağlı kalır. Sitede satın alma yoktur.

- **Ana menüde REKLAMLARI KALDIR** düğmesi (mağazanın fiyatıyla) ve **oyun her açıldığında** (ve uygulamaya 30 dakikadan uzun aradan sonra dönülünce) bir kez küçük bir pencere: başlık, açıklama, **SATIN AL ₺100,00**, **ŞİMDİ DEĞİL**, **SATIN ALIMI GERİ YÜKLE**. Pencere ana menü açıkken çıkar; takma ad, izin (UMP) ya da başka bir pencere varken bekler, oyuncu o arada oyuna başladıysa çıkmaz.
- **Düğme her zaman görünür:** REKLAMLARI KALDIR, mağaza ürünü göndermese de (internet yok, ürün mağazada henüz hazır değil) fiyatsız durur. Pencere ürünün durumunu yazar (**Fiyat mağazadan alınıyor…** / **şu an mağazadan yüklenemedi**); **SATIN AL** ürünü hemen yeniden ister, fiyat gelince ödeme ekranı açılır; **SATIN ALIMI GERİ YÜKLE** her zaman çalışır. Açılış penceresi ise yalnızca ürün (fiyat) gelince çıkar. Düğmenin görünmediği durumlar: satış panelden kapalı, oyuncu zaten satın almış, sitede (tarayıcı).
- **Fiyat mağazada belirlenir** (Google, uygulama içi ödemede fiyatın mağazadan gelmesini şart koşar). Oyun fiyatı mağazadan okur ve oyuncunun para biriminde gösterir; kodda fiyat yoktur.
- **Yönetim paneli** (skor sunucusu sürüm 6 › Uzaktan ayar › **REKLAMSIZ PAKET**): satışı aç / kapat, açılış penceresini aç / kapat, ürün kimliği (`reklamsiz` ile başlar; **yalnızca Google Play** — iOS ürün kimliği sabittir, aşağıya bak), Türkçe / İngilizce ad ve açıklama. Uygulama bunları açılışta `?a=config` adresinden okur (birkaç dakikada yayılır).
- **Fiyatı değiştirmek:** Play Console › Para kazanma › Ürünler › Uygulama içi ürünler › `reklamsiz` › fiyatı düzenle. Ya da farklı fiyatlı ikinci bir ürün aç (ör. `reklamsiz_150`) ve kimliğini panele yaz: `reklamsiz` ile başlayan **herhangi bir** ürünü almış oyuncu reklamsızdır, eski fiyattan alanlar etkilenmez.
- **Doğrulama:** satın alma cihazda saklanır (açılışta banner hiç görünmez); mağaza her açılışta ve uygulamaya dönünce yeniden sorulur. İade edilen satın alma geri alınır (reklamlar geri gelir); sonradan tamamlanan (bekleyen, ör. nakit) ödeme onaylanır (`acknowledgePurchase`; onaylanmayan satın almayı Google 3 gün içinde iade eder). Mağaza sorulamazsa (internet yok) bilinen durum kalır.

### Google Play Console'da ürünü açmak (bir kez)

1. Ürün açabilmek için uygulamanın bu sürümü (Billing izni olan, 1.0.8 ve sonrası) Play Console'a en az **dahili test** kanalına yüklenmiş olmalı. Satıcı hesabı (ödeme profili) gerekir: Play Console › Ayarlar › Ödeme profili.
2. **Para kazanma › Ürünler › Uygulama içi ürünler › Ürün oluştur:** ürün kimliği **`reklamsiz`** (sonradan değiştirilemez), ad ve açıklama (`magaza/magaza-metinleri.txt` › UYGULAMA İÇİ ÜRÜN), satın alma seçeneği: tek seferlik (**satın al**), fiyat **100,00 TRY**; diğer ülkeler için önerilen fiyatları kabul et. Kaydet ve **Etkinleştir**.
3. **Deneme:** Play Console › Ayarlar › **Lisans testi** listesine kendi Google hesabını ekle. Uygulamayı dahili test bağlantısıyla **Play Store'dan** yükle (elle kurulan APK'da mağaza ürünü bulamayabilir). Lisans testçisi gerçek para ödemez ("Test kartı, her zaman onaylar"); "yavaş test kartı" ile bekleyen ödemeyi deneyebilirsin. İadeyi Play Console › **Sipariş yönetimi**'nden dene (iade ederken "hakkı kaldır"ı seç): uygulama bir sonraki açılışta reklamları geri getirir.
4. Ürün etkinleşene kadar (ya da mağaza bulunamazsa) oyunda düğme ve pencere görünmez; oyun bunu kendisi yeniden dener.

### App Store Connect (iOS)

Uygulama › **Uygulama İçi Satın Almalar** › **Tüketilmeyen** (Non-Consumable): ürün kimliği **`reklamsiz.heropuzzle`**, fiyat 100 TRY'ye en yakın basamak, görünen ad ve açıklama (mağaza metinleri dosyasında). İlk ürün, uygulamanın bir sürümüyle birlikte incelemeye gönderilir (sürüm sayfası › **Uygulama İçi Satın Almalar ve Abonelikler** bölümünde ürünü seç). iOS'ta **SATIN ALIMI GERİ YÜKLE** zorunludur, pencerede var.

- **iOS ürün kimliği `reklamsiz.heropuzzle`** (yeni App Store kaydı `tr.com.herouygulama.heropuzzle` için; Apple bir kimliği aynı uygulamada silinse bile yeniden kullandırmaz, eski kayıtla çakışmasın diye ayrı). Kimlik oyun dosyasında sabittir (`IOS_REKLAMSIZ`; iOS'ta bu, Android'de `reklamsiz` istenir); yönetim panelindeki ürün alanı iOS'ta okunmaz. Satın alma denetimi `reklamsiz` ile başlayan her ürünü tanır, geri yükleme de bu ürünle çalışır.
- **Hero Coin paketleri (1.5'ten beri iOS'ta da):** App Store Connect › Uygulama İçi Satın Almalar › **Tüketilebilir** (Consumable): `hero_coin_100.heropuzzle`, `hero_coin_300.heropuzzle`, `hero_coin_750.heropuzzle`, `hero_coin_2000.heropuzzle` (Google Play kimliği + `.heropuzzle`; coin miktarı sunucudaki pakete göre). Satın alma akışı: StoreKit 2 ödemesi → işlem (JWS) cihazdaki sıraya yazılır → skor sunucusu (sürüm 9.3) Apple'ın imzasını kök sertifikaya (Apple Root CA - G3) kadar doğrular ve coini ekler → işlem bitirilir (`finishTransaction`). İnternet yoksa ya da uygulama arada kapanırsa işlem bitirilmez; açılışta ve uygulamaya dönünce yeniden denenir (sunucu aynı işlemi bir kez ekler). Sandbox (TestFlight, App Review) satın almaları da eklenir, yönetim panelinde "test" diye ayrı sayılır. Sunucu 9.3'ten eskiyse iOS'ta paketler satışa çıkmaz.
- **Eklenti yaması:** `@capgo/native-purchases` uygulama dışında tamamlanan işlemleri (ör. sonradan onaylanan ödeme) kendiliğinden bitirir; coin eklenmeden bitmesin diye `scripts/satin-alma-ios.mjs` bunu yalnızca tüketilebilir ürünler için kapatır. `npx cap sync` sonrasında kendiliğinden çalışır (package.json kancası); eklentinin kodu beklenen biçimde değilse hata verip durur.

StoreKit ürünü (TestFlight'ta ve App Review'da da) ancak şunlar tamamsa döndürür; biri eksikse pencere "şu an mağazadan yüklenemedi" yazar (Apple TN3186):
- Ürün kimliği tam olarak `reklamsiz.heropuzzle`, fiyatı ve en az bir dil için görünen adı / açıklaması girilmiş (durum: **Gönderilmeye Hazır**, "Eksik Meta Veri" değil).
- **İş › Sözleşmeler:** Ücretli Uygulamalar sözleşmesi **Etkin**; banka hesabı ve vergi formları da **Etkin**.
- Uygulamanın paket kimliği `tr.com.herouygulama.heropuzzle` ve bu kimlikte In-App Purchase yeteneği açık (açık kimliklerde varsayılan olarak açıktır).
- Ürün ayarındaki değişikliklerin deneme ortamına yansıması 1 saati bulabilir.

## Mağaza bağlantıları

- Gizlilik politikası: https://heroblock.herouygulama.com.tr/gizlilik.html
- Kullanım koşulları: https://heroblock.herouygulama.com.tr/kosullar.html
- Destek: https://heroblock.herouygulama.com.tr/destek.html
- Hesap ve veri silme: https://heroblock.herouygulama.com.tr/veri-silme.html
