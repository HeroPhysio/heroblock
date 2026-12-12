import UIKit
import AVFoundation
import Capacitor
import FirebaseCore

@UIApplicationMain
class AppDelegate: UIResponder, UIApplicationDelegate {

    var window: UIWindow?

    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        sesOturumunuAyarla()
        firebaseBaslat()
        return true
    }

    // Google Analytics for Firebase (1.6.2): uygulamanın indirilip açılmasını (first_open) ve oturumları ölçer. Google Ads'in
    // iPhone kampanyası reklamdan gelen indirmeleri bununla sayar. Oyun kodu Firebase'e ayrıca veri göndermez; reklam
    // kimliği (IDFA) yalnızca oyuncu takip iznini verdiyse kullanılır. GoogleService-Info.plist pakette yoksa Firebase
    // başlatılmaz (uygulama çökmez; iOS derlemesi dosyanın pakette olduğunu denetler).
    private func firebaseBaslat() {
        guard FirebaseApp.app() == nil,
              Bundle.main.path(forResource: "GoogleService-Info", ofType: "plist") != nil else { return }
        FirebaseApp.configure()
    }

    // Oyun sesleri "ambient" ses oturumunda çalar: başka uygulamanın müziği (Spotify, Apple Music) durmaz, oyunun sesleri
    // onunla karışır; kilit ekranında ve Denetim Merkezi'nde medya kartı çıkmaz. Telefon sessiz moddayken oyun sesleri de
    // susar (Apple'ın oyunlar için beklediği davranış). Oyun da aynı oturumu ister (navigator.audioSession.type = "ambient").
    // Arka planda ses çalınmaz: Info.plist'te UIBackgroundModes / audio yok (iOS derlemesi bunu denetler).
    private func sesOturumunuAyarla() {
        do {
            try AVAudioSession.sharedInstance().setCategory(.ambient, mode: .default, options: [])
        } catch {
            // Ayarlanamazsa oyun yine çalışır; ses oturumunu WebKit'in varsayılanı belirler
        }
    }

    func applicationWillResignActive(_ application: UIApplication) {
        // Sent when the application is about to move from active to inactive state. This can occur for certain types of temporary interruptions (such as an incoming phone call or SMS message) or when the user quits the application and it begins the transition to the background state.
        // Use this method to pause ongoing tasks, disable timers, and invalidate graphics rendering callbacks. Games should use this method to pause the game.
    }

    func applicationDidEnterBackground(_ application: UIApplication) {
        // Use this method to release shared resources, save user data, invalidate timers, and store enough application state information to restore your application to its current state in case it is terminated later.
        // If your application supports background execution, this method is called instead of applicationWillTerminate: when the user quits.
    }

    func applicationWillEnterForeground(_ application: UIApplication) {
        // Called as part of the transition from the background to the active state; here you can undo many of the changes made on entering the background.
    }

    func applicationDidBecomeActive(_ application: UIApplication) {
        // Restart any tasks that were paused (or not yet started) while the application was inactive. If the application was previously in the background, optionally refresh the user interface.
        // Başka bir şey (ör. sesli bir reklam) ses oturumunu değiştirdiyse oyuna dönünce yeniden "ambient"
        sesOturumunuAyarla()
    }

    func applicationWillTerminate(_ application: UIApplication) {
        // Called when the application is about to terminate. Save data if appropriate. See also applicationDidEnterBackground:.
    }

    func application(_ application: UIApplication,
                     configurationForConnecting connectingSceneSession: UISceneSession,
                     options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let config = UISceneConfiguration(name: "Default Configuration",
                                          sessionRole: connectingSceneSession.role)
        config.delegateClass = SceneDelegate.self
        return config
    }
}
