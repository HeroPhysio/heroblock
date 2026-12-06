// iOS Hero Coin satın almaları (v1.5) tüketilebilir ürünlerdir: oyun önce StoreKit 2 işlemini (JWS) sunucuya doğrulatır, sunucu
// coini ekleyince işlemi kendisi bitirir (finishTransaction). @capgo/native-purchases ise uygulama dışında tamamlanan ya da yarım
// kalan işlemleri (Transaction.updates: ör. sonradan onaylanan ödeme, açılışta bitirilmemiş işlem) kendiliğinden bitirir; bu durumda
// oyun işlemi göremeyebilir ve oyuncunun parası alındığı halde coin eklenmez. Bu betik eklentinin iOS kaynağında yalnızca
// tüketilebilir ürünler için kendiliğinden bitirmeyi kapatır (reklamsız gibi tüketilmeyen ürünler eskisi gibi bitirilir).
// Tekrar çalıştırılırsa değişiklik yapmaz. Eklentinin kodu beklenen biçimde değilse hata verir (derleme durur).
// Kullanım: node scripts/satin-alma-ios.mjs   (npm ci'den sonra; "npx cap sync" kendiliğinden çalıştırır)
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const kok = join(dirname(fileURLToPath(import.meta.url)), '..');
const dosya = join(kok, 'node_modules/@capgo/native-purchases/ios/Sources/NativePurchasesPlugin/NativePurchasesPlugin.swift');
let kaynak = readFileSync(dosya, 'utf8');
const eski = '                    let shouldFinish = await MainActor.run { self?.autoFinishTransactions ?? true }\n';
const yeni = '                    // Hero Block: tüketilebilir ürünler (Hero Coin) burada bitirilmez; oyun sunucuya işletip kendisi bitirir\n'
  + '                    let autoFinish = await MainActor.run { self?.autoFinishTransactions ?? true }\n'
  + '                    let shouldFinish = autoFinish && transaction.productType != .consumable\n';
if (kaynak.includes(yeni)) {
  console.log('[satın alma iOS] tüketilebilir işlemler zaten kendiliğinden bitirilmiyor');
} else {
  const n = kaynak.split(eski).length - 1;
  if (n !== 1) {
    console.error(`[satın alma iOS] Transaction.updates dinleyicisinde beklenen satır bulunamadı (${n}); eklenti sürümü değişmiş olabilir`);
    process.exit(1);
  }
  writeFileSync(dosya, kaynak.replace(eski, yeni));
  console.log('[satın alma iOS] tüketilebilir işlemlerin kendiliğinden bitirilmesi kapatıldı');
}
