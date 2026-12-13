# Portabilizer'da neler yeni

## v11.9

- Programın yeni metinleri tüm arayüz dillerine çevrildi
- Qt penceresi: Rusça kalan etiketler, düğmeler ve iletişim kutuları artık çevriliyor

## v11.8

- Qt penceresi: R modu (radikal) artık doğrudan yeni pencerede çalışıyor, eskisini açmaya gerek yok. Sürüm "Sürümler" sekmesinden değiştirilir, pencere kırmızıya döner ve kaynak silinmeden önce onay istenir. Birden fazla klasör veya disk, "Dosya veya klasör" alanına " | " ile ayrılarak girilir (R modunda "Klasör..." düğmesi listeye klasör ekler). "Portabilizer (R)" kısayolu Qt penceresini doğrudan R modunda açar
- Qt penceresi: "Dalgalar" arka planı (konsol ekran koruyucuları gibi başı ve sonu olmayan yumuşak dalgalar; varsayılandır, renk lekelerine çevrilebilir). "Tam mod" düğmesi pencere köşesinden "Görünüm" sekmesine taşındı ve artık "Eski sürüm" adını taşıyor
- Qt penceresi: hareketli arka plan. "Hareketli görsel ekle" düğmesi (GIF, WebP, APNG); isteğe bağlı olarak klibin sonu, ek yeri görünmeyecek şekilde yumuşakça başa karışır. Klip yaklaşık 256 MB sınırıyla belleğe yüklenir
- Kısayol: oluşturulduktan sonra masaüstü simgeleri yenilenir, oluşturulamadıysa nedeni günlüğe yazılır
- GOG kaynaklı X-Ray oyunları: oyun dili (seslendirme ve metinler), yükleyicinin yaptığı gibi `languages` içinden `localization` içine yerleştirilir. Bu olmadan oyun açılış videosunda siyah ekranla çöküyordu
- İşin sonunda günlük her aşamanın ne kadar sürdüğünü gösterir
- Daha hızlı virüs taraması: arşivin kendisi taranmaz (ondan açılanlar, içinden herhangi bir şey çalıştırılmadan önce taranır) ve zaten taranmış `Extracted_archive` sonda tekrar taranmaz
- GOG yükleyicisinden X-Ray oyunları: `fsgame.ltx` içinde kayıt ve günlük yolları bulunmadığı için (bunları yükleyici ekler) oyun açılır açılmaz kapanıyordu. Portabilizer artık bunları kendisi ekliyor, önceki dosya `fsgame.ltx.orig` olarak saklanıyor. Daha önce oluşturulmuş bir klasör için "Yalnızca Launch.bat" modunu çalıştırın
- `docs/ANTIVIRUS_PROTOCOL.md` içinde anlatılan 1-10 protokolüyle harici antivirüs (MalwareTrace ve diğerleri) bağlama: Portabilizer ona dosyaları gönderir (`--check <path> --json`), "temiz" sonucunda devam eder, "şüpheli" sonucunda duraklar (antivirüsü aç / riski üstlenerek devam et / durdur) ve tehditte durur. Antivirüs yoksa veya protokole göre yanıt vermiyorsa Microsoft Defender taraması eskisi gibi çalışır

## v11.7

- Sürüm arşivinde artık kaynak kodu içeren bir `source` klasörü var: bilgisayar `Portabilizer.exe` dosyasını engellerse `Portabilizer.bat` programı kendisi Python ile çalıştırır (önceden `portabilizer_v8.py` dosyasının eksik olduğunu söylüyordu)
- Qt penceresi: dil değiştirildikten sonra Qt ile yeniden başlar (önceden eski pencere açılıyordu); dil listesi her temada okunabilir
- Yeni "X-Ray: fsgame.ltx dosyasını standart olanla değiştir" onay kutusu (her iki pencerede, `--force-fsgame` anahtarı): dağıtımlar arasında farklılık gösteren fsgame.ltx yolları yüzünden oyun açılmazsa yedek çözüm. Önceki dosya fsgame.ltx.orig olarak kaydedilir, veri klasörü App\\_appdata_ içinde oluşturulur
- Qt penceresi: "Tanılama", "Sürümler" (güncelleme denetimi), "ISO kalıbı" ve "Dil" sekmeleri eklendi. Dil artık yeni pencerede de uygulanıyor. R modu ve "Birden fazla disk", "Tam mod" düğmesiyle açılır
- X-Ray oyunları: `fsgame.ltx` içindeki veri klasörü (`$app_data_root$`: kayıtlar, günlükler, ayarlar) yoksa Portabilizer onu oluşturur. O olmadan oyun açılır açılmaz `assertion failed: path_exist($app_data_root$)` hatasıyla kapanıyordu. Daha önce oluşturulmuş bir klasör için "Yalnızca Launch.bat" modunu çalıştırın
- Qt penceresi: tam penceredekiyle aynı ayarlar. "Görünüm": temalar (kendi temalarınız ve R için kırmızı olanlar dahil), "Özel renk", arayüz boyutu, pencere saydamlığı, rengi görsele uydurma. "Dönüştürücü": başlatma modu (UAC) ve onay kutuları (TGA'dan PNG'ye, tam ekran iyileştirmelerini kapatma, fazlalıkları kaldırma, NTFS sıkıştırması). Yeni yazılar şimdilik yalnızca Rusça
- Portabilizer.exe artık yeni Qt penceresini açıyor (PySide6 exe içine gömülü). "Tam mod" düğmesi tüm sekmeleri içeren eski pencereyi açar; orada "Görünüm" -> "Yeni pencere (Qt)" sizi geri götürür. Eski pencereyi doğrudan açmak için: `--classic` anahtarı; R sürümü eski pencerede açılır. Qt başlatılamazsa eski pencere açılır
- Yeni Qt penceresi: "Geçmiş" sekmesi (yinele, çalıştır, kısayol, kopyayı ve kaynağı silme)
- Eski penceredeki arka plan görseli artık beyaz üzerinde küçük durmak yerine pencerenin tamamını enine ve boyuna dolduruyor (kenarlardan kırpılır, yeniden boyutlandırmada uyarlanır)
- Deneme amaçlı yeni Qt penceresi (`Portabilizer-qt.bat`, PySide6 gerektirir): "Dönüştürücü" ve "Görünüm" sekmeleri, yarı saydam öğeler, kendi görseliniz veya hareketli arka plan. Eski pencere ana pencere olarak kalıyor, yenisi henüz `Portabilizer.exe` içinde değil
- "Özel renk": pencere arka planı gerçekten seçilen rengi alıyor, nötr arka plan artık kırmızımsı değil
- Eski pencerede "Görünüm": arayüz boyutu, pencere saydamlığı, renk uydurmalı arka plan görseli
- Yeni yazılar şimdilik yalnızca Rusça
- Oyunun `-1.bin`, `-2.bin` (RAR parçaları) içinde olduğu GOG yükleyicileri: "Otomatik" ve "Yalnızca ayıkla" modlarında Portabilizer bunları yükleyiciyi çalıştırmadan ve yönetici hakları olmadan kendisi açar
- Microsoft Defender ile virüs taraması: işe başlamadan önce kaynak dosya (parçaları ve `.bin` ile birlikte) veya klasör taranır, açma işleminden sonra da sonuç taranır. İç içe bir yükleyici çalıştırılmadan önce taranır
- Tehdit durumunda dosyaları silebilir, karantinaya alabilir (buna Defender karar verir) veya ikinci bir onayla yine de devam edebilirsiniz. Tarama başarısız olursa bu "temiz" sayılmaz: program devam edilip edilmeyeceğini sorar
- Komut satırında: `--on-threat=stop|delete|quarantine|continue` (varsayılan `stop`, `continue` için `--yes` gerekir) ve `--unscanned-ok`
- Yeni yazılar şimdilik yalnızca Rusça

## v11.6

- X-Ray 1.5 oyunları: varsayılan kontroller derleme sırasında `_appdata_\user.ltx` dosyasına yazılır, böylece ayarlara girip "Varsayılan" düğmesine basmadan tuşlar hemen çalışır. Daha önce yapılandırdığınız kontroller değiştirilmez
- Küçük teknik düzeltmeler ve değişiklikler

## v11.5

- Inno Setup / ISDone repack paketleri: ISDone bir hata penceresi gösterdiği halde (örneğin `Runtime error 202`) çıkış kodu sıfır kaldıysa açma işlemi eskiden başarılı sayılıyordu: program yapılandırmayı `archives.cfg` içine kaydedip çalışma klasörünü siliyordu. Artık böyle bir çalıştırma başarısız sayılıyor ve `ISDone_work` çalışma klasörü inceleme için saklanıyor
- Windows oluşturulan açıcının çalışmasına izin vermezse (WinError 5, "Access is denied"), günlükte artık anlaşılmaz bir hata yerine açık bir açıklama yer alır: yeni ve değiştirilmiş programların çalıştırılmasını yasaklayan ilkeye sahip bilgisayarlarda ISDone repack açmak mümkün değildir. Taşınabilir klasörün başka bir bilgisayarda oluşturulup aktarılması gerekir

## v11.4

- Development derlemesindeki Unreal Engine oyunları (`Binaries\Win64` içinde adında `-Shipping` olmayan exe) artık Shipping ile aynı şekilde tanınıyor: `Launch.bat`, sisteme DirectX ve Visual C++ kurulmasını isteyen kök başlatıcıyı (yönetici hakkı olmayan bilgisayarda çıkmaz sokak) değil, doğrudan proje exe dosyasını çalıştırır
- Kaynak bir Unreal proje klasörüyse ve yanında bir `Engine` klasörü varsa Portabilizer ikisini de alır: proje klasörü (özgün adıyla) ve `Engine`, `App` içinde yer alır. Yanında `Engine` yoksa günlükte ve raporda uyarı görünür: o olmadan oyun açılır açılmaz kapanır, bu yüzden derleme kökünü (hem `Engine` hem proje klasörünü içeren klasörü) veya onun arşivini seçin

## v11.3

- Inno Setup / ISDone repack arşivlerinin parolası otomatik bulunur: yükleyicinin yanında harici arşivler (`.bin`) varsa ve `archives.cfg` yoksa Portabilizer `innounp` ile yükleyiciden kurulum betiğini çıkarır, içinde parolayı bulur ve yükleyicinin yanına `archives.cfg` yazar. Bulunan yedek parola seçenekleri günlüğe yazılır. Ardından açma işlemi kendiliğinden sürer
- Repack açma işlemi artık bellek yüzünden başarısız olmuyor: `cls.ini` içindeki srep `Memory` ayarı düşürülmüyor (%50 değerinde açma "broken compressed data" hatasıyla başarısız oluyordu)
- Yükleyicisi olmayan, program veya oyun içeren hazır bir klasör kaynak olarak kullanılabilir: ilerleme çubuğu ve iptal seçeneğiyle `App` içine kopyalanır, ana exe her zamanki gibi bulunur (klasör içindeki tam yol dahil kendinizinkini belirtebilirsiniz). Yükleyici içeren klasör eskisi gibi işlenir
- "Birden fazla disk..." yanına "Klasör seç..." düğmesi eklendi: klasör arşiv olarak açılmaz, taşınabilir hale getirilmek üzere seçilir
- X-Ray 1.6 motorlu oyunlar (`xrRender_R4.dll` içerenler): `_appdata_\user.ltx` oyun ayarları dosyası henüz yoksa DirectX 11 işleyicisiyle oluşturulur. Eski DirectX 9 işleyicisi bazı ekran kartlarında gölgelendiricileri derleyemiyor (tümleşik Intel UHD 630 üzerinde doğrulandı) ve oyun ekran kartı hatasıyla kapanıyor. Mevcut bir `user.ltx` değiştirilmez; DirectX 10/11 desteklemeyen kart için içinde `renderer renderer_r1` ayarlamanız yeterli
- Açma motorunun hata pencerelerindeki metin günlükte yeniden okunabiliyor: Kiril harfleri artık soru işaretine dönüşmüyor

## v11.2

- İşe yarayan arşiv yapılandırması (`arc.ini`) `archives.cfg` içinde hatırlanır: bir sonraki sefer ilk o denenir ve hata pencereli gereksiz başarısız denemeler artık olmaz
- Açma motorunun hata pencereleri otomatik olarak okunup kapatılır, metinleri program günlüğüne geçer; desteklenmeyen sıkıştırma yöntemi iletisinde program kendiliğinden sonraki yapılandırmaya geçer
- Sürüm derlemesi artık `innoextract.exe` ve 7-Zip daha önce gömüldüğü gibi bir yardımcı açma aracını daha (`innounp.exe`) exe içine gömüyor

## v11.1

- Eski motorlu bir oyunda `fsgame.ltx` dosyası yoksa (yükleyici betiği onu kurulum sırasında oluşturur, bu yüzden açılmış halde bulunmaz) Portabilizer oyun kökünde standart bir tane oluşturur. O olmadan böyle oyunlar açılışta `Cannot open file "fsgame.ltx"` ile çöküyordu. Kayıtlar ve günlükler bu durumda `App\_appdata_` içine, yani taşınabilir klasörün içine gider. Bu takım tek bir oyunda denendi; gerçek dosya sizde varsa oluşturulanın yerine koyun
- Bir düzine dosya bulunan klasörde daha akıllı ana exe seçimi: adı program adıyla eşleşen exe önceliklidir; hem 32 bit hem 64 bit kopya varsa 64 bit olan alınır; düzenleyiciler, yapılandırıcılar ve sunucular sıranın sonuna gider. Yalnızca adaylar gerçekten eşitse seçim yapmanız istenir
- `redist`, `prereq`, `directx` ve benzeri klasörler hizmet klasörü sayılır: içlerindeki yükleyiciler (örneğin Steam sürümlerinde `D3D11Install.exe`) oyun olarak alınmaz ve sistem bileşenleri raporunda listelenir
- Test araçları (`testapp`) ile `dedicated`, `server`, `editor` klasörlerindeki exe dosyaları sıranın sonuna gider: `bin` içinde birkaç exe bulunan oyunlarda ana dosya ek soru sorulmadan seçilir
- Inno yükleyici parçalarının denetimi (`name-1.bin`, `name-2.bin`…): eksik, boş ve yarım indirilmiş parçalar açma başlamadan önce günlükte belirtilir
- `App` içinde sistem bileşeni yükleyicileri (Visual C++, PhysX, DirectX, OpenAL, .NET) bulunursa sonucun yanında `Install_redist.bat` oluşturulur: bunları tek tek sessizce kurar (bir kez, yönetici olarak, oyunun bulunduğu bilgisayarda)

## v11.0

- Öneriler paneli artık bir başarısızlıktan sonra sessiz kalmıyor: "disklerde yükleyici bulunamadı" ve "kurulum başarısız" durumları için ipuçları var, hazır ipucu yoksa panel bunu söyleyip günlüğü gösteriyor
- Taşınabilir hale getirme sonrasında program, `App` içinde sistem bileşeni yükleyicileri (PhysX, Visual C++, DirectX, .NET) varsa bunu bildirir: oynayacağınız bilgisayarda bir kez kurulmaları gerekir ve bu yönetici hakkı ister
- İçinde ne program ne yükleyici olan, yalnızca disk kalıpları (`.iso`) bulunan arşiv artık oyun diskleri takımı olarak işleniyor: kalıplar numara sırasıyla açılıp içlerinde yükleyici aranıyor. Eskiden böyle bir arşiv "Ana exe bulunamadı" hatasıyla bitiyordu
- "Tam ekran iyileştirmelerini kapat (eski oyunlar)" onay kutusu (komut satırında `--nofso`): bununla eski oyunlar Windows 10/11 üzerinde artık kararmıyor veya titremiyor. `Launch.bat` uyumluluk katmanını oyun için yalnızca çalıştığı süre boyunca ayarlar, kayıt defteri değiştirilmez ve yönetici hakkı gerekmez. Exe DirectDraw veya Direct3D 8 kullanıyorsa günlükte ve önerilerde bunu açmanız için ipucu görünür
- InstallShield: `Common<Name>` gibi grupların alt klasörü artık yalnızca bilinen iki grup için değil, kabin yapısından (o adı taşıyan boş üst düzey klasör) çıkarılıyor. `setup.inx` betiği şifreli olduğundan bu bir tahmindir: program bunu günlükte belirtir. Bilinen `CommonBundles` ve `CommonSettings` eskisi gibi çalışır
- 110 yeni ifade programın tüm dillerine çevrildi (hata ipuçları, taşınabilir hale getirme sonrası rapor, uyumluluk onay kutusu, "Birden fazla disk" modu, NTFS sıkıştırması ve daha fazlası). Eskiden Rusça gösteriliyorlardı
- `.pyc` dosyaları ve `__pycache__` klasörleri depodan kaldırıldı ve `.gitignore` eklendi: Python önbelleği artık commit'lere girmiyor
- "Dönüştürücü" sekmesindeki ayar satırları (mod, başlatma, onay kutuları) pencere darsa yeni satıra geçiyor: eskiden bazı onay kutuları kesiliyor ve görünmüyordu

## v10.9

- Teknik değişiklikler

## v10.8

- Yedek `Portabilizer.bat` ve `Portabilizer (R).bat` daha akıllı hale geldi. `Portabilizer.exe` dosyasını çalıştırırlar, bilgisayar onu engellerse (okul ve iş bilgisayarlarında `Access is denied`) bunu söyleyip Portabilizer programını kendileri Python ile açarlar. Bunun için Tkinter kurulu Python ve `portabilizer_v8.py` dosyasının yanlarında, `source` alt klasöründe, `..\source` içinde veya bir üst düzeyde olması gerekir (başlatıcı kaynakları `source` içine kendisi koyar)
- `build.bat` ve sürüm süreci bu bat dosyalarını `assets\bat` içinden alır, böylece `dist` ve arşiv aynı dosyaları içerir
- Programdaki sürüm numarası düzeltildi: 10.7 sürümü 10.6 numarasıyla derlenmişti

## v10.7

- Teknik değişiklikler

## v10.6

- Teknik değişiklikler

## v10.5

- 7-Zip "Cannot create symbolic link" hatası (macOS/Linux kaynaklı arşivler), başarısızlığın tek nedeniyse artık açma işlemini durdurmuyor: yönetici hakkı olmadan Windows böyle bağlantılar oluşturmaz, ancak diğer dosyalar açılır ve bu yeterlidir
- Yedek başlatma: `Portabilizer.bat` ve `Portabilizer (R).bat` artık `Portabilizer.exe` yanında duruyor. Bazı kısıtlı bilgisayarlarda (örneğin iş bilgisayarları) exe çift tıklamayla açılmıyor ama bat üzerinden açılıyor

## v10.4

- Yeni yükleyici türü: InstallShield diski (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Dosyalar yükleyici çalıştırılmadan ve yönetici hakkı olmadan doğrudan kabinlerden okunur; her dosyanın MD5 değeri denetlenir. Diskten yalnızca oyun alınır (DirectX, Adobe Reader, TeamSpeak ve diğer diller olmadan), PhysX gibi yükleyiciler `App\_redist` içine konur ve oyun bilgisayarında bir kez kurulur

## v10.3

- Disk oyunları ve yeni yükleyici türleri: "Dosya" alanının yanındaki "Birden fazla disk..." düğmesiyle birkaç diskteki bir oyun tek görevde işlenir. Klasörleri, arşivleri (zip, 7z, rar) ve iso kalıplarını tek tek ekleyin, sıra önemli değil. Diskler çalışma klasörüne Latin adlarla (Disc1, Disc2...) yerleştirilir, böylece yollardaki Kiril harflerinden kaynaklanan 1311 hatası ortadan kalkar. Kaynak klasörler değiştirilmez (çalışma kopyası sabit bağlantılarla yapılır). Disk tablosunu içeren yükleyici otomatik bulunur, ikinci diskin .cab dosyaları otomatik bağlanır; çalışma kopyası başarılı derlemeden sonra silinir
- Her disk için bir `Discs\<label>.iso` kalıbı oluşturulur, birim etiketleri (TRAOD1, TRAOD2) klasör adlarından değil yükleyiciden alınır
- msi içinde birim etiketi olmayan oyun diski, msi yanındaki Setup.exe/AutoRun.exe ile tanınır; disk msi dosyası sıradan yükleyiciden önce aranır. "Dosya" alanındaki tek klasör (oyun diski) tek disk gibi işlenir
- Yükleyicinin INI komutlarıyla (IniFile tablosu) yazdığı ayar dosyaları disk dönüştürme sırasında oluşturulur. Bir oyunda bu `Locale.ini` dosyasıdır: o olmadan oyun `Failed to load 'Locale.ini'` hatasıyla kapanıyordu. `Registry\keys.txt` için kayıt defteri anahtarı dosya ilişkilendirmelerinden değil `SOFTWARE\...` altından alınır
- Yeni tür: Relic yükleyicisi (gameInst.exe + Data\Install.lua). Oyun, diskin 8 GB kopyası alınmadan ve gameInst.exe çalıştırılmadan, yükleyici listesine göre doğrudan Data içinden yerleştirilir (dosyalar ve .zip); her dosyanın MD5 değeri denetlenir. Kayıt defteri (HKCU) yazılır ve VC++ 2005 SP1 çalışma zamanı eklenir. Arşiv içindeki disk için de çalışır: dosyalar (MD5 denetiminden sonra) taşınır, gereken boş alan yaklaşık oyun boyutu kadardır. Ürün anahtarı kalıba dahil edilmez; oyun artık var olmayan Relic sunucularında çevrimiçi etkinleştirme istiyorsa içerik kilitli kalabilir
- DirectX ve Visual C++: Visual C++ 2005 ve 2008 (side-by-side): program exe bildirimini okur, hangi Microsoft.VC80/VC90 CRT veya OpenMP sürümünün gerektiğini belirler ve sistemde (WinSxS) yoksa dx klasöründen uygun takımı oyunun yanına koyar. Yönetici hakkı gerekmez. Gereken sürüm mevcut değilse günlük ve notlar hangisi olduğunu söyler. Gömülü olanlar: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) ve bunların OpenMP kitaplıkları
- Yeni pzp_lzx.py ve pzp_cab.py modülleri: LZX sıkıştırmalı cab dosyalarını (vcredist, msi, exe paketleri) saf Python ile okuma. tools/collect_sxs.py, vcredist_*.exe, msi, merge modülleri ve zip içinden takımları dx klasörüne toplar: bir sürüm daha eklemek için ona gereken vcredist dosyasını verin
- Eksik DirectX/VC++ kitaplıkları yalnızca exe içinde değil, yanındaki dll dosyalarında da aranır (bir oyunda `d3dx9_30.dll` motor dll dosyasına gerekiyor). DX_fix.bat oyunun bit sayısını (x86/x64) dikkate alır ve yalnızca eksik kitaplıkları koyar (eskiden hep x64 alıp 101 dosyanın tümünü kopyalıyor, bu da 32 bit oyunları bozuyordu)
- dx klasörü yalnızca exe içinde değil, Portabilizer.exe yanında da aranır; dx bulunamazsa build.bat uyarır
- R modu ve sonuç boyutu: R modu klasörlerle ve birden fazla diskle çalışır. Başarı doğrulandıktan sonra kaynak klasörler ve dosyalar (arşivlerde tüm parçalar) ile geçici kopyalar silinir. Disk kökü ve kullanıcı klasörleri (Downloads, Desktop, Documents) asla silinmez. R modunda Relic diski kopyalanmaz, App içine taşınır. "Sürümler" sekmesindeki açıklama ve onay penceresindeki ipucu güncellendi
- Ana sekmede iki isteğe bağlı onay kutusu (varsayılan olarak kapalı, seçim hatırlanır). "Fazlalıkları kaldır": App içinden VC++/DirectX/.NET yükleyicilerini, kaldırıcıları, hizmet msi dosyalarını ve diğer dillerdeki Readme dosyalarını (İngilizce kalır) kaldırır, oyun verilerine dokunulmaz. "Klasörü NTFS ile sıkıştır": compact /c, oyun için fark edilmez, yönetici hakkı gerekmez; NTFS değilse atlanır
- Diğer: oyun ekran görüntüleri: "Oyun ekran görüntüleri: çıkıştan sonra TGA'dan PNG'ye" onay kutusu (varsayılan olarak kapalı). Dönüştürme yalnızca oyundan çıktıktan sonra, yalnızca bu oyunun ekran görüntüleri için, 60 saniye sınırıyla çalışır; özgün dosyalar saklanır. Launch.bat yanındaki `Screenshots_PNG.txt` silinerek kapatılır
- build.bat: Python bulunamazsa ve python_installer klasöründe (veya tools içinde ya da build.bat yanında) bir python-*.exe yükleyicisi varsa derleme onu yönetici hakkı olmadan geçerli kullanıcı için kurmayı önerir. Hazır Portabilizer.exe için Python gerekmez. Yükleyicinin kendisi deponun parçası değildir

## v10.2

- Disk oyunları: ana exe olarak `Launcher.exe` yerine yamalı oyun derlemesi (TRAOD_P4.exe) seçilir: yönetici hakkı olmadan başlatıcı sessizce kapanıyordu ve Launch.bat "hiçbir şey yapmıyordu"
- `Discs\<label>.iso` disk kalıbı artık oyun arşivin içindeyken de oluşturuluyor (eskiden yükleyici klasörü çıktı klasörünün içinde olduğu için atlanıyordu)

## v10.1

- Çok diskli yükleyiciler: eksik `.cab` dosyaları (Media tablosuna göre, örneğin 2. diskteki `Release.cab` ve `Common.cab`) yanında, komşu klasörlerde ve arşivin içinde aranır ve yükleyiciye otomatik bağlanır; dosya yoksa günlük hangisinin gerektiğini ve hangi diskte olduğunu açıkça söyler
- Birkaç disk klasörü (`диск 1`, `диск 2`) içeren ZIP/arşiv tek görev olarak işlenir: disk oyunu içeren arşivdeki yükleyici artık diskteki `Launcher.exe` ile değiştirilmiyor

## v10.0

- Disk oyunu dönüştürme. Eski bir oyunun diskteki `.msi` yükleyicisini seçtiyseniz Portabilizer artık şunları kendisi yapar:
- tablolarını okur (`TRAOD1`/`TRAOD2` disk etiketleri, kayıt defteri girdileri, "diskten" klasörleri);
- "diskten" dosyalarını (örneğin `Data\Audio`) kopyalamadan oyun klasörüne taşır (yer israf edilmez);
- oyun ayarlarının korunması için yükleyicinin eskiden yazdığı ayarlarla `Registry\<game>.reg` (kullanıcı kayıt defterine, yönetici hakkı gerekmez) ve `keys.txt` oluşturur;
- yükleyiciyi içeren klasörden (içinde `Data` varsa) ilk diskin `Discs\<label>.iso` kalıbını oluşturur; Launch.bat onu başlatmadan önce bağlar, sonrasında ayırır;
- exe dosyasına doğrulanmış uyumluluk yamaları uygular (şu an: eski bir motor için varsayılan VMR9 video, bu olmadan oyun Windows 10/11 üzerinde açılış videosunda çöküyor); özgün dosya `.bak` olarak saklanır
- Yükleyici yoksa (hazır oyun klasörü) günlük exe hakkında ipuçları gösterir: hangi kayıt defteri anahtarlarını okuduğu ve disk denetimi yapıp yapmadığı
- Düzeltildi: `.reg` içindeki `{ROOT}` tek ters eğik çizgilerle değiştiriliyordu (`.reg` çift ister); kaydedilen ayarlar artık ana `.reg` dosyalarından önce yükleniyor, böylece klasör taşındıktan sonra yollar doğru kalıyor
- Disk dönüştürme notları: `docs/AoD_notes.md`

## v9.4

- Eski disk oyunları: başlatma çalışma klasörü. Exe `bin` içindeyse ve `bin` yanında `data` varsa Launch.bat oyunu kurulum kökünden çalıştırır (aksi halde verilerini bulamaz ve yüklenirken çöker)
- Launch.bat yanında `Discs` klasörü: içindeki `*.iso` kalıpları başlatmadan önce bağlanır ve program kapandıktan sonra ayrılır (Explorer içindeki "Mount" gibi, yönetici hakkı gerekmez)
- Launch.bat yanında `Registry` klasörü: `*.reg` dosyaları başlatmadan önce kullanıcı kayıt defterine yüklenir (içlerindeki `{ROOT}` taşınabilir klasörün yoluyla değiştirilir); `Registry\keys.txt` içindeki anahtarlar çıkıştan sonra `Registry\saved` içine kaydedilir ve sonraki sefer yüklenir
- Bunun için `Portable.ps1` oluşturulur; `Discs` ve `Registry` klasörleri yoksa Launch.bat eskisi gibi çalışır

## v9.3.5

- Ana exe: InstallShield hizmet yardımcıları (_ISDel.exe ve benzerleri) artık program olarak seçilmiyor

## v9.3.4

- MSI: açmadan önce msi yanında hangi sıkıştırılmamış dosyaların eksik olduğu denetlenir (örneğin ikinci diskin tüm dosyaları yoktur). Bu dosyalar atlanır, geri kalan her şey açılır; atlanan dosyaların listesi günlüğe yazılır

## v9.3.3

- MSI: DirectX9 bileşeninin dosyaları (diskteki DirectX9 klasörü) açma sırasında atlanır, onlar olmadan msiexec 1309 hatasıyla başarısız oluyordu

## v9.3.2

- InstallScript motoru isteyen MSI paketleri (isscript.msi, yönetici hakkı gerekir): kurulumsuz çıkarma artık paketin InstallScript eylemleri olmayan geçici bir kopyasında yeniden deneniyor. msiexec.log sonuç klasöründe kalır

## v9.3.1

- Kurulumsuz MSI çıkarma düzeltildi: msiexec yanlış biçimlendirilmiş bir TARGETDIR parametresi alıyor (yolda boşluklarla) ve çalışmak yerine yardım gösteriyordu

## v9.3

- Yeni "ISO kalıbı" sekmesi: disk dosyalarını içeren klasörden gereken birim etiketiyle (örneğin TRAOD1) bir ISO kalıbı oluşturur. Diski takmanızı isteyen eski oyunlar için: kalıp sağ tıklayıp "Mount" ile bağlanır (Windows 10 ve 11), o etikete sahip bir DVD sürücüsü olarak görünür ve oyun "diski" görür
- Kalıp üçüncü taraf program olmadan yapılır (ISO 9660 ve Joliet: uzun adlar ve Unicode, 4 GB'a kadar dosyalar)
- 34 dilin tümüne çevrildi

## v9.2

- Masaüstü kısayolu: derlemeden sonra Portabilizer kısayol oluşturulup oluşturulmayacağını sorar. Çift tıklamak programı taşınabilir klasörden çalıştırır
- Kısayol simgesi programın kendisinden alınır; exe dosyasında simge yoksa yakındaki bir .ico veya diskin autorun.inf dosyasındaki simge kullanılır
- Sonuç klasöründe Create_Shortcut.bat bulunur: klasör taşındıysa onu çalıştırın, kısayol yeniden oluşturulur. "Geçmiş" sekmesinde daha önce oluşturulmuş klasörler için "Masaüstü kısayolu" düğmesi var
- Düzeltildi: taşınabilir programlardaki "Aç"/"Kaydet" pencereleri artık "Location is not available" göstermiyor. Launch.bat artık Data içinde Desktop, Downloads, Music, Pictures, Videos ve Saved Games klasörlerini oluşturuyor (eskiden yoktular ve Windows iletişim kutusunu tam orada açıyordu). Daha önce oluşturulmuş klasörler için Launch.bat dosyasını "Yalnızca Launch.bat" moduyla yeniden oluşturun veya bu klasörleri Data içinde elle oluşturun
- 34 dilin tümüne çevrildi

## v9.1

- Arayüz dili: Windows ayarlarındaki gibi (küre simgeli) bir "Dil" sekmesi: her dil kendi adıyla, altında ise arayüz dilindeki adıyla gösterilir. Pencere, ipuçları, günlük, iletişim kutuları ve geçmiş çevrilmiştir. Dil değiştirildiğinde pencere yeniden başlar; ayarlarınız korunur
- Diller: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- İlk açılışta Windows dili kullanılır (çevrilenler arasındaysa), aksi halde İngilizce
- portabilizer.log dosyası hâlâ Rusça yazılır; bu, hataları çözmeyi kolaylaştırır

## v9.0

- Kitaplık kurmaya gerek yok: program bir oyunun veya uygulamanın hangilerine ihtiyaç duyduğunu görür ve bunları exe dosyasının yanına koymayı önerir (dosyalar Portabilizer'a gömülüdür)
- DirectX: Haziran 2010 ve eski oyunlar için 2005-2009 sürümleri (d3dx9_24…43, d3dx10, XACT, XAudio, xinput)
- Visual C++ 2010, 2012, 2013 ve 2015-2022, OpenAL (wrap_oal.dll ile birlikte)
- Programın kendi başına okuyamadığı Cab setleri artık atlanmıyor: açma işlemini expand.exe (Windows) yapar
- Kitaplık seti tools/collect_redist.bat betiğiyle oluşturulur

## v8.9

- R modu: normal bir exe artık kopyalanmaz, App klasörüne taşınır. Aynı sürücüde bu anında olur ve ek alan gerektirmez (önceden çalışırken iki kat alan gerekiyordu)
- Arşivler ve yükleyiciler için R modu hâlâ alan gerektirir: önce açılırlar, kaynak ancak sonra silinir. "Hedef" alanını kullanarak başka bir sürücüye açabilirsiniz
- R modu ipucu ve onay penceresi güncellendi
- "Klasik (sistem)" temasıyla piksel kalem simgeleri (normal sürüm için mavi, R için kırmızı); diğer temalarda yumuşak simgeler korunur

## v8.8

- Güncelleme denetimi: program GitHub Releases'i kendisi denetler ve yeni sürüm çıktığında size bildirir ("Sürümler" sekmesindeki kutucukla kapatılabilir)
- Portabilizer Launcher ile daha iyi çalışır: liste hâlinde sürümler, "neler yeni" açıklaması, tek tıkla kurulum

## v8.7

- Temalar: açık, koyu, R modu için kırmızı temalar, kendi renginizi seçin
- Kurulu 7-Zip'in otomatik aranması
- DirectX kitaplıkları programın içinde (bir oyunda eksikse bir iletişim kutusu görünür)
- Yönetici hakları isteyen programlar için UAC istemi olmadan başlatma
- Yinelenen bellek ipucu kaldırıldı
