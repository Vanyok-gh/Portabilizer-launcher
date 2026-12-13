# Újdonságok a Portabilizerben

## v11.9

- A program új szövegei a felület összes nyelvére le vannak fordítva
- Qt-ablak: az oroszul maradt feliratok, gombok és párbeszédablakok már le vannak fordítva

## v11.8

- Qt-ablak: az R mód (radikális) mostantól közvetlenül az új ablakban működik, nem kell megnyitni a régit. A változat a "Verziók" lapon kapcsolható, az ablak pirosra vált, és a forrás törlése előtt megerősítést kér. Több mappát vagy lemezt a "Fájl vagy mappa" mezőbe lehet beírni " | " jellel elválasztva (R módban a "Mappa..." gomb hozzáfűz egy mappát a listához). A "Portabilizer (R)" parancsikon a Qt-ablakot rögtön R módban nyitja meg
- Qt-ablak: "Hullámok" háttér (lágy hullámok, mint a konzolok képernyővédőin, kezdet és vég nélkül; ez az alapértelmezett, színfoltokra váltható). A "Teljes mód" gomb az ablak sarkából a "Megjelenés" lapra került, és mostantól "Régi verzió" a neve
- Qt-ablak: animált háttér. "Animált kép hozzáadása" gomb (GIF, WebP, APNG); kérhető, hogy a klip vége lágyan átússzon az elejébe, így nem látszik az illesztés. A klip a memóriába töltődik, körülbelül 256 MB korláttal
- Parancsikon: a létrehozása után frissülnek az asztali ikonok, és ha nem sikerült létrehozni, az ok bekerül a naplóba
- X-Ray játékok a GOG-ról: a játék nyelve (szinkron és szövegek) a `languages` mappából a `localization` mappába kerül, ahogyan a telepítő teszi. Enélkül a játék az introban fekete képernyővel összeomlott
- A munka végén a napló megmutatja, mennyi ideig tartott az egyes szakaszok mindegyike
- Gyorsabb vírusellenőrzés: magát az archívumot nem vizsgálja (ami kicsomagolódik belőle, azt átvizsgálja, mielőtt bármi elindulna belőle), és a már átvizsgált `Extracted_archive` mappát a végén nem vizsgálja újra
- X-Ray játékok GOG-telepítőből: a játék indítás után azonnal bezárult, mert az `fsgame.ltx` nem tartalmazza a mentések és naplók útvonalait (ezeket a telepítő adja hozzá). A Portabilizer mostantól maga adja hozzá őket, az előző fájl `fsgame.ltx.orig` néven megmarad. Már elkészített mappánál futtassa a "Csak Launch.bat" módot
- Külső vírusirtó (MalwareTrace és mások) csatlakoztatása az 1-10 protokollon keresztül, amelynek leírása a `docs/ANTIVIRUS_PROTOCOL.md` fájlban található: a Portabilizer fájlokat küld neki (`--check <path> --json`), "tiszta" eredménynél folytatja, "gyanús" esetén szünetet tart (vírusirtó megnyitása / folytatás saját felelősségre / leállás), fenyegetésnél pedig leáll. Ha nincs vírusirtó, vagy nem válaszol a protokoll szerint, a Microsoft Defender vizsgálata a korábbiak szerint működik

## v11.7

- A kiadási archívum mostantól tartalmaz egy `source` mappát a forráskóddal: ha a számítógép letiltja a `Portabilizer.exe` fájlt, a `Portabilizer.bat` maga futtatja a programot Pythonon keresztül (korábban azt jelezte, hogy hiányzik a `portabilizer_v8.py`)
- Qt-ablak: nyelvváltás után Qt-ban indul újra (korábban a régi ablak nyílt meg); a nyelvlista minden témával olvasható
- Új "X-Ray: fsgame.ltx cseréje a szabványosra" jelölőnégyzet (mindkét ablakban, `--force-fsgame` kapcsoló): tartalék megoldás, ha a játék az fsgame.ltx útvonalai miatt nem indul el, amelyek disztribúciónként eltérnek. Az előző fájl fsgame.ltx.orig néven mentődik, az adatmappa az App\\_appdata_ helyen jön létre
- Qt-ablak: új "Diagnosztika", "Verziók" (frissítéskeresés), "ISO-lemezkép" és "Nyelv" lapok. A nyelv mostantól az új ablakban is érvényesül. Az R mód és a "Több lemez" a "Teljes mód" gombbal nyílik meg
- X-Ray játékok: ha az `fsgame.ltx` fájlban megadott adatmappa (`$app_data_root$`: mentések, naplók, beállítások) nem létezik, a Portabilizer létrehozza. Enélkül a játék indítás után azonnal bezárult `assertion failed: path_exist($app_data_root$)` hibával. Már elkészített mappánál futtassa a "Csak Launch.bat" módot
- Qt-ablak: ugyanazok a beállítások, mint a teljes ablakban. "Megjelenés": témák (a sajátokkal és az R pirosaival együtt), "Egyéni szín", a felület mérete, az ablak átlátszósága, a színek igazítása a képhez. "Konvertáló": indítási mód (UAC) és jelölőnégyzetek (TGA átalakítása PNG-be, a teljes képernyős optimalizálás kikapcsolása, a felesleges elemek eltávolítása, NTFS-tömörítés). Az új feliratok egyelőre csak oroszul érhetők el
- A Portabilizer.exe mostantól az új Qt-ablakot nyitja meg (a PySide6 be van építve az exébe). A "Teljes mód" gomb a régi ablakot nyitja meg az összes lappal, ahonnan a "Megjelenés" -> "Új ablak (Qt)" visszavisz. A régi ablak közvetlenül a `--classic` kapcsolóval nyitható meg; az R változat a régi ablakban nyílik meg. Ha a Qt nem indul el, a régi ablak nyílik meg
- Új Qt-ablak: "Előzmények" lap (újrapróbálás, futtatás, parancsikon, a másolat és a forrás törlése)
- A régi ablak háttérképe mostantól szélességben és magasságban is kitölti az egész ablakot (a széleken levágva, átméretezéskor igazodva), ahelyett hogy kicsiben ülne fehér alapon
- Kísérleti új Qt-ablak (`Portabilizer-qt.bat`, PySide6 szükséges): "Konvertáló" és "Megjelenés" lapok, áttetsző elemek, saját kép vagy mozgó háttér. A fő ablak továbbra is a régi, az új még nincs benne a `Portabilizer.exe` fájlban
- "Egyéni szín": az ablak háttere valóban felveszi a választott színt, a semleges háttér már nem vöröses
- "Megjelenés" a régi ablakban: a felület mérete, az ablak átlátszósága, háttérkép színigazítással
- Az új feliratok egyelőre csak oroszul érhetők el
- Olyan GOG-telepítők, ahol a játék a `-1.bin`, `-2.bin` fájlokban (RAR-kötetekben) van: az "Automatikus" és a "Csak kicsomagolás" módban a Portabilizer maga csomagolja ki őket, a telepítő futtatása és rendszergazdai jogok nélkül
- Vírusellenőrzés a Microsoft Defenderrel: a munka kezdete előtt átvizsgálja a forrásfájlt (a kötetekkel és `.bin` fájlokkal) vagy mappát, kicsomagolás után pedig az eredményt. A beágyazott telepítőt a futtatása előtt vizsgálja át
- Fenyegetés esetén törölheti a fájlokat, karanténba helyezheti őket (a Defender dönt), vagy egy második megerősítés után mégis folytathatja. Ha a vizsgálat nem sikerül, az nem számít "tisztának": a program megkérdezi, folytassa-e
- A parancssorban: `--on-threat=stop|delete|quarantine|continue` (alapértelmezés `stop`, a `continue` esetén `--yes` szükséges) és `--unscanned-ok`
- Az új feliratok egyelőre csak oroszul érhetők el

## v11.6

- X-Ray 1.5 játékok: az alapértelmezett irányítás az összeállítás során bekerül a `_appdata_\user.ltx` fájlba, így a billentyűk rögtön működnek, nem kell a beállításokban az "Alapértelmezett" gombra kattintani. A már beállított irányítás nem változik
- Kisebb technikai javítások és változtatások

## v11.5

- Inno Setup / ISDone repackek: ha az ISDone hibaablakot mutatott (például `Runtime error 202`), de a kilépési kód nulla maradt, a kicsomagolás korábban sikeresnek számított: a program megjegyezte a konfigurációt az `archives.cfg` fájlban, és törölte a munkamappát. Mostantól az ilyen futás sikertelennek számít, és az `ISDone_work` munkamappa elemzésre megmarad
- Ha a Windows nem engedi futtatni az elkészített kicsomagolót (WinError 5, "Access is denied"), a napló mostantól érthető magyarázatot ad a rejtélyes hiba helyett: az olyan számítógépeken, ahol házirend tiltja az új és módosított programok futtatását, az ISDone repack kicsomagolása lehetetlen. A hordozható mappát másik számítógépen kell elkészíteni, majd átvinni

## v11.4

- A Development buildben lévő Unreal Engine játékokat (exe a `Binaries\Win64` mappában, `-Shipping` nélkül a nevében) a program mostantól ugyanúgy felismeri, mint a Shipping változatot: a `Launch.bat` közvetlenül a projekt exéjét futtatja, nem a gyökérben lévő indítót, amely DirectX és Visual C++ rendszerbe telepítését kéri (rendszergazdai jogok nélküli gépen ez zsákutca)
- Ha a forrás egy Unreal-projektmappa, és mellette `Engine` mappa van, a Portabilizer mindkettőt átveszi: a projektmappa (eredeti nevén) és az `Engine` is megjelenik az `App` mappában. Ha nincs mellette `Engine`, figyelmeztetés jelenik meg a naplóban és a jelentésben: enélkül a játék indítás után azonnal bezárul, ezért a build gyökerét (az `Engine` és a projektmappát egyaránt tartalmazó mappát) vagy annak archívumát válassza

## v11.3

- Az Inno Setup / ISDone repack archívumok jelszavát a program automatikusan megtalálja: ha a telepítő mellett külső archívumok (`.bin`) vannak, és nincs `archives.cfg`, a Portabilizer az `innounp` segítségével kinyeri a telepítőszkriptet a telepítőből, megkeresi benne a jelszót, és a telepítő mellé írja az `archives.cfg` fájlt. A talált tartalék jelszóváltozatok bekerülnek a naplóba. A kicsomagolás ezután magától folytatódik
- A repackek kicsomagolása többé nem hiúsul meg a memória miatt: a `cls.ini` srep `Memory` beállítása nem csökken (50%-nál a kicsomagolás "broken compressed data" hibával elakadt)
- Forrásként használható egy kész, programot vagy játékot tartalmazó mappa telepítő nélkül: folyamatjelzővel és megszakítási lehetőséggel az `App` mappába másolódik, a fő exe a szokásos módon kerül elő (megadhatja a sajátját is, akár a mappán belüli teljes útvonallal). A telepítőt tartalmazó mappa feldolgozása a korábbi
- Új "Mappa kiválasztása..." gomb a "Több lemez..." mellett: a mappát portolásra választja ki, nem archívumként nyitja meg
- X-Ray 1.6 motorra épülő játékok (`xrRender_R4.dll` fájllal): ha még nincs `_appdata_\user.ltx` játékbeállítás-fájl, a program létrehoz egyet DirectX 11 rendererrel. A régi DirectX 9 renderer egyes videokártyákon nem tudja lefordítani a shadereket (integrált Intel UHD 630 kártyán ellenőrizve), és a játék videokártyahibával bezárul. A meglévő `user.ltx` nem változik; DirectX 10/11 nélküli kártyához elég beleírni: `renderer renderer_r1`
- A kicsomagolómotor hibaablakainak szövege újra olvasható a naplóban: a cirill betűk többé nem változnak kérdőjelekké

## v11.2

- A bevált archívumkonfigurációt (`arc.ini`) a program megjegyzi az `archives.cfg` fájlban: legközelebb ezt próbálja elsőként, és nincs több fölösleges, hibaablakos sikertelen próbálkozás
- A kicsomagolómotor hibaablakait a program automatikusan kiolvassa és bezárja, szövegük a programnaplóba kerül; nem támogatott tömörítési módszerről szóló üzenetnél magától a következő konfigurációra lép
- A kiadási build mostantól még egy kicsomagoló segédeszközt (`innounp.exe`) épít be az exébe, ahogyan korábban az `innoextract.exe` és a 7-Zip is be volt építve

## v11.1

- Ha egy régi motorra épülő játékban nincs `fsgame.ltx` fájl (a telepítőszkript a telepítéskor hozza létre, ezért kicsomagolt formában hiányzik), a Portabilizer létrehoz egy szabványosat a játék gyökerében. Enélkül az ilyen játékok induláskor `Cannot open file "fsgame.ltx"` hibával összeomlottak. A mentések és naplók ekkor az `App\_appdata_` mappába, vagyis a hordozható mappán belülre kerülnek. A készlet egy játékon lett kipróbálva; ha megvan az eredeti fájl, tegye a létrehozott helyére
- Okosabb fő exe választás egy tucat fájlt tartalmazó mappában: elsőbbséget kap az az exe, amelynek neve egyezik a program nevével; ha van 32 bites és 64 bites példány is, a 64 bites kerül kiválasztásra; a szerkesztők, konfigurátorok és szerverek a sor végére kerülnek. Választania csak akkor kell, ha a jelöltek valóban egyenrangúak
- A `redist`, `prereq`, `directx` és hasonló mappák segédmappának számítanak: a bennük lévő telepítőket (például Steam-változatokban a `D3D11Install.exe`) a program nem tekinti játéknak, és a rendszerösszetevők jelentésében sorolja fel
- A tesztsegédprogramok (`testapp`) és a `dedicated`, `server`, `editor` mappák exe fájljai a sor végére kerülnek: a `bin` mappában több exe fájlt tartalmazó játékoknál a fő fájl további kérdések nélkül kiválasztódik
- Inno-telepítő részeinek ellenőrzése (`name-1.bin`, `name-2.bin`…): a hiányzó, üres és részben letöltött részeket a napló még a kicsomagolás előtt megnevezi
- Ha az `App` mappában rendszerösszetevők telepítői (Visual C++, PhysX, DirectX, OpenAL, .NET) találhatók, az eredmény mellett létrejön az `Install_redist.bat`: egyenként, csendben telepíti őket (egyszer, rendszergazdaként, a játékot futtató számítógépen)

## v11.0

- A javaslatpanel hiba után már nem hallgat: van tanács a "telepítő nem található a lemezeken" és a "telepítés sikertelen" esetekre, ha pedig nincs kész tanács, a panel ezt közli, és a naplóhoz irányít
- Portolás után a program jelzi, ha az `App` mappában rendszerösszetevők telepítői (PhysX, Visual C++, DirectX, .NET) vannak: ezeket egyszer telepíteni kell azon a számítógépen, amelyen játszani fog, ehhez pedig rendszergazdai jogok kellenek
- Az olyan archívumot, amely sem programot, sem telepítőt nem tartalmaz, csak lemezképeket (`.iso`), a program mostantól játéklemezek készleteként kezeli: a lemezképeket számsorrendben kicsomagolja, és telepítőt keres bennük. Korábban az ilyen archívum "A fő exe nem található" hibával végződött
- "Teljes képernyős optimalizálás kikapcsolása (régi játékok)" jelölőnégyzet (parancssorban `--nofso`): vele a régi játékok Windows 10/11 alatt már nem feketednek el és nem villognak. A `Launch.bat` csak a futás idejére állítja be a játék kompatibilitási rétegét, a beállításjegyzék nem változik, és rendszergazdai jogok sem kellenek. Ha az exe DirectDraw vagy Direct3D 8 használatára épül, a naplóban és a javaslatokban megjelenik a bekapcsolására vonatkozó tanács
- InstallShield: a `Common<Name>` típusú csoportok almappáját a program mostantól a kabinetfájlok szerkezetéből vezeti le (egy ilyen nevű üres legfelső szintű mappa), nem csak két ismert csoportnál. A `setup.inx` szkript titkosított, ezért ez csak feltételezés: a program feljegyzi a naplóba. Az ismert `CommonBundles` és `CommonSettings` a korábbiak szerint működik
- 110 új kifejezés lett lefordítva a program összes nyelvére (hibatanácsok, portolás utáni jelentés, kompatibilitási jelölőnégyzet, "Több lemez" mód, NTFS-tömörítés és egyebek). Korábban oroszul jelentek meg
- A `.pyc` fájlok és a `__pycache__` mappák kikerültek a tárolóból, és bekerült a `.gitignore`: a Python gyorsítótára többé nem jut be a commitokba
- A "Konvertáló" lap beállítássorai (mód, indítás, jelölőnégyzetek) keskeny ablakban új sorba törnek: korábban néhány jelölőnégyzet le volt vágva, és nem látszott

## v10.9

- Technikai változtatások

## v10.8

- A tartalék `Portabilizer.bat` és `Portabilizer (R).bat` okosabb lett. Futtatják a `Portabilizer.exe` fájlt, és ha a számítógép letiltja (`Access is denied` iskolai és munkahelyi gépeken), ezt jelzik, és maguk nyitják meg a Portabilizert Pythonon keresztül. Ehhez telepített Python Tkinterrel, valamint a `portabilizer_v8.py` szükséges mellettük, a `source` almappában, a `..\source` helyen vagy egy szinttel feljebb (az indító maga teszi a forrásokat a `source` mappába)
- A `build.bat` és a kiadási folyamat ezeket a bat fájlokat az `assets\bat` mappából veszi, így a `dist` és az archívum azonos fájlokat tartalmaz
- Javítva a programban lévő verziószám: a 10.7 kiadás 10.6 számmal készült

## v10.7

- Technikai változtatások

## v10.6

- Technikai változtatások

## v10.5

- A 7-Zip "Cannot create symbolic link" hibája (macOS/Linux alól származó archívumok) már nem állítja le a kicsomagolást, ha ez a hiba egyetlen oka: a Windows rendszergazdai jogok nélkül nem hoz létre ilyen hivatkozásokat, de a többi fájl kicsomagolódik, és ez elég
- Tartalék indítás: a `Portabilizer.bat` és a `Portabilizer (R).bat` mostantól a `Portabilizer.exe` mellett található. Egyes korlátozott számítógépeken (például munkahelyieken) az exe dupla kattintásra nem nyílik meg, a bat fájlon keresztül viszont igen

## v10.4

- Új telepítőtípus: InstallShield-lemez (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). A fájlokat közvetlenül a kabinetfájlokból olvassa, a telepítő futtatása és rendszergazdai jogok nélkül; minden fájlnál ellenőrzi az MD5 értéket. A lemezről csak a játék kerül át (DirectX, Adobe Reader, TeamSpeak és más nyelvek nélkül), az olyan telepítők, mint a PhysX, az `App\_redist` mappába kerülnek, és a játékgépen egyszer kell telepíteni őket

## v10.3

- Lemezes játékok és új telepítőtípusok: több lemezen lévő játék egyetlen feladatban a "Fájl" mező melletti "Több lemez..." gombbal. A mappákat, archívumokat (zip, 7z, rar) és iso lemezképeket egyenként adhatja hozzá, a sorrend nem számít. A lemezek latin betűs néven (Disc1, Disc2...) kerülnek egy munkamappába, ami megszünteti az útvonalakban lévő cirill betűk okozta 1311 hibát. A forrásmappák nem változnak (a munkamásolat merev hivatkozásokkal készül). A lemeztáblát tartalmazó telepítőt a program automatikusan megtalálja, a második lemez .cab fájljait automatikusan csatolja; sikeres összeállítás után a munkamásolat törlődik
- Minden lemezhez elkészül egy `Discs\<label>.iso` lemezkép, a kötetcímkéket (TRAOD1, TRAOD2) a telepítőből veszi, nem a mappanevekből
- A kötetcímke nélküli játéklemezt az msi fájlban a program az msi melletti Setup.exe/AutoRun.exe alapján ismeri fel; a lemezes msi fájlt a szokásos telepítő előtt keresi. A "Fájl" mezőbe megadott egyetlen mappa (játéklemez) ugyanúgy kezelődik, mint egyetlen lemez
- Azok a beállításfájlok, amelyeket a telepítő INI-parancsokkal ír (IniFile tábla), a lemez átalakításakor jönnek létre. Egy játéknál ez a `Locale.ini`: enélkül a játék `Failed to load 'Locale.ini'` hibával bezárult. A `Registry\keys.txt` beállításjegyzék-kulcsát a `SOFTWARE\...` ágból veszi, nem a fájltársításokból
- Új típus: Relic-telepítő (gameInst.exe + Data\Install.lua). A játék közvetlenül a Data mappából kerül ki a telepítő listája alapján (fájlok és .zip), a lemez 8 GB méretű másolata és a gameInst.exe futtatása nélkül; minden fájlnál ellenőrzi az MD5 értéket. Beírja a beállításjegyzéket (HKCU), és hozzáadja a VC++ 2005 SP1 futtatókörnyezetet. Archívumban lévő lemeznél is működik: a fájlokat áthelyezi (az MD5-ellenőrzés után), a szükséges szabad hely körülbelül a játék mérete. A termékkulcs nincs benne a lemezképben; ha a játék már nem létező Relic-szervereken kér online aktiválást, a tartalom zárolva maradhat
- DirectX és Visual C++: Visual C++ 2005 és 2008 (side-by-side): a program kiolvassa az exe jegyzékfájlját, kideríti, melyik Microsoft.VC80/VC90 CRT vagy OpenMP verzió szükséges, és ha nincs meg a rendszerben (WinSxS), a dx mappából megfelelő készletet tesz a játék mellé. Rendszergazdai jogok nem kellenek. Ha a szükséges verzió nem áll rendelkezésre, a napló és a jegyzetek megnevezik. Beépítve: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) és az ezekhez tartozó OpenMP
- Új modulok, pzp_lzx.py és pzp_cab.py: LZX-tömörítésű cab fájlok (vcredist, msi, exe csomagok) olvasása tiszta Pythonban. A tools/collect_sxs.py a vcredist_*.exe, msi, egyesítő modul és zip fájlokból gyűjt készleteket a dx mappába: új verzió hozzáadásához adja meg neki a szükséges vcredist csomagot
- A hiányzó DirectX/VC++ könyvtárakat nem csak az exében keresi, hanem a mellette lévő dll fájlokban is (az egyik játékban a `d3dx9_30.dll` a motor dll fájljának kell). A DX_fix.bat figyelembe veszi a játék bitességét (x86/x64), és csak a hiányzó könyvtárakat teszi be (korábban mindig az x64 változatot vette, és mind a 101 fájlt átmásolta, ami tönkretette a 32 bites játékokat)
- A dx mappát a Portabilizer.exe mellett is keresi, nem csak az exén belül; a build.bat figyelmeztet, ha a dx nem található
- R mód és az eredmény mérete: az R mód mappákkal és több lemezzel is működik. Ellenőrzött siker után törlődnek a forrásmappák és -fájlok (archívumoknál az összes kötet) és az ideiglenes másolatok. A lemezgyökér és a felhasználói mappák (Downloads, Desktop, Documents) soha nem törlődnek. R módban a Relic-lemez nem másolódik, hanem átkerül az App mappába. A "Verziók" lap leírása és a megerősítő ablak súgószövege frissült
- Két választható jelölőnégyzet a fő lapon (alapból kikapcsolva, a választást megjegyzi). "Felesleges elemek eltávolítása": eltávolítja az App mappából a VC++/DirectX/.NET telepítőket, az eltávolítóprogramokat, a segéd msi fájlokat és a más nyelvű Readme fájlokat (az angol marad), a játékadatokhoz nem nyúl. "Mappa tömörítése NTFS-sel": compact /c, a játék számára észrevétlen, rendszergazdai jogok nem kellenek; nem NTFS esetén kimarad
- Egyéb: játékbeli képernyőképek: "Játékbeli képernyőképek: TGA átalakítása PNG-be kilépés után" jelölőnégyzet (alapból kikapcsolva). Az átalakítás csak a játékból való kilépés után fut, csak ennek a játéknak a képeire, az eredetik megmaradnak, 60 másodperces korláttal. A Launch.bat melletti `Screenshots_PNG.txt` törlésével kapcsolható ki
- build.bat: ha a Python nem található, és a python_installer mappában (vagy a tools mappában, vagy a build.bat mellett) van python-*.exe telepítő, az összeállítás felajánlja a telepítését az aktuális felhasználónak rendszergazdai jogok nélkül. A kész Portabilizer.exe nem igényel Pythont. Maga a telepítő nem része a tárolónak

## v10.2

- Lemezes játékok: fő exeként a `Launcher.exe` helyett a javított játékbuild (TRAOD_P4.exe) kerül kiválasztásra: rendszergazdai jogok nélkül az indító csendben bezárul, és a Launch.bat "nem csinált semmit"
- A `Discs\<label>.iso` lemezkép mostantól akkor is elkészül, ha a játék archívumban volt (korábban kimaradt, mert a telepítő mappája a kimeneti mappán belül volt)

## v10.1

- Többlemezes telepítők: a hiányzó `.cab` fájlokat (a Media tábla szerint, például a 2. lemezről a `Release.cab` és `Common.cab`) mellette, a szomszédos mappákban és az archívumon belül keresi, és automatikusan a telepítőhöz csatolja; ha egy fájl nincs meg, a napló egyértelműen megmondja, melyik kell és melyik lemezen van
- A több lemezmappát (`диск 1`, `диск 2`) tartalmazó ZIP/archívum egyetlen feladatként dolgozódik fel: a lemezes játékot tartalmazó archívum telepítőjét már nem váltja fel a lemezen lévő `Launcher.exe`

## v10.0

- Lemezes játékok átalakítása. Ha egy régi lemezes játék `.msi` telepítőjét választotta, a Portabilizer mostantól maga végzi el a következőket:
- kiolvassa a tábláit (a `TRAOD1`/`TRAOD2` lemezcímkéket, a beállításjegyzék-bejegyzéseket, a "lemezről" mappákat);
- a "lemezről" fájlokat (például `Data\Audio`) másolás nélkül a játékmappába helyezi át (nem vész kárba hely);
- létrehozza a `Registry\<game>.reg` fájlt azokkal a beállításokkal, amelyeket a telepítő írt volna (a felhasználói beállításjegyzékbe, rendszergazdai jogok nélkül), valamint a `keys.txt` fájlt, hogy a játékbeállítások megmaradjanak;
- a telepítőt tartalmazó mappából elkészíti az első lemez `Discs\<label>.iso` lemezképét (ha van benne `Data`); a Launch.bat indítás előtt csatolja, utána leválasztja;
- ellenőrzött kompatibilitási javításokat alkalmaz az exére (jelenleg: VMR9 videó alapértelmezetten egy régi motornál, enélkül a játék Windows 10/11 alatt az introban összeomlik); az eredeti `.bak` néven mentődik
- Ha nincs telepítő (kész játékmappa), a napló tájékoztatást ad az exéről: mely beállításjegyzék-kulcsokat olvassa, és ellenőrzi-e a lemezt
- Javítva: a `.reg` fájlokban a `{ROOT}` helyére egyszeres fordított perjel került (a `.reg` dupláat igényel); a mentett beállítások mostantól a fő `.reg` fájlok előtt töltődnek be, így a mappa áthelyezése után is helyesek maradnak az útvonalak
- Jegyzetek a lemezátalakításról: `docs/AoD_notes.md`

## v9.4

- Régi lemezes játékok: indítási munkamappa. Ha az exe a `bin` mappában van, és a `bin` mellett van `data`, a Launch.bat a telepítés gyökeréből futtatja a játékot (különben nem találja az adatait, és betöltés közben összeomlik)
- `Discs` mappa a Launch.bat mellett: a benne lévő `*.iso` lemezképeket indítás előtt csatolja, a program kilépése után leválasztja (mint a "Csatlakoztatás" az Intézőben, rendszergazdai jogok nélkül)
- `Registry` mappa a Launch.bat mellett: a `*.reg` fájlok indítás előtt betöltődnek a felhasználói beállításjegyzékbe (a bennük lévő `{ROOT}` helyére a hordozható mappa útvonala kerül); a `Registry\keys.txt` kulcsai kilépés után a `Registry\saved` mappába mentődnek, és legközelebb betöltődnek
- Ehhez jön létre a `Portable.ps1`; `Discs` és `Registry` mappa nélkül a Launch.bat a korábbiak szerint működik

## v9.3.5

- Fő exe: az InstallShield segédprogramjait (_ISDel.exe és hasonlók) a program már nem választja ki

## v9.3.4

- MSI: kicsomagolás előtt ellenőrzi, mely tömörítetlen fájlok hiányoznak az msi mellől (például nincs meg a második lemez minden fájlja). Ezeket kihagyja, minden mást kicsomagol; a kihagyott fájlok listája bekerül a naplóba

## v9.3.3

- MSI: a DirectX9 összetevő fájljait (a lemezen lévő DirectX9 mappát) kicsomagoláskor kihagyja, velük az msiexec 1309 hibával elakadt

## v9.3.2

- Az InstallScript motort igénylő MSI csomagok (isscript.msi, rendszergazdai jogok szükségesek): a telepítés nélküli kibontást a program mostantól újrapróbálja a csomag ideiglenes másolatán, az InstallScript műveletek nélkül. Az msiexec.log az eredménymappában marad

## v9.3.1

- Javítva az MSI telepítés nélküli kibontása: az msiexec hibásan formázott TARGETDIR paramétert kapott (szóközök az útvonalban), és munka helyett a súgót jelenítette meg

## v9.3

- Új "ISO-lemezkép" lap: a lemez fájljait tartalmazó mappából a szükséges kötetcímkéjű (például TRAOD1) ISO-lemezképet készít. Régi játékokhoz, amelyek a lemez behelyezését kérik: a lemezkép a jobb gombos "Csatlakoztatás" paranccsal csatolható (Windows 10 és 11), az adott címkéjű DVD-meghajtóként jelenik meg, és a játék látja a "lemezt"
- A lemezkép külső programok nélkül készül (ISO 9660 és Joliet: hosszú nevek és Unicode, legfeljebb 4 GB méretű fájlok)
- Lefordítva mind a 34 nyelvre

## v9.2

- Asztali parancsikon: az összeállítás után a Portabilizer megkérdezi, létrehozzon-e parancsikont. Dupla kattintásra a programot a hordozható mappából futtatja
- A parancsikon ikonja magából a programból származik; ha az exének nincs ikonja, egy közeli .ico vagy a lemez autorun.inf fájljában megadott ikon lesz használva
- Az eredménymappában található a Create_Shortcut.bat: ha a mappát áthelyezte, futtassa, és a parancsikon újra létrejön. A már elkészített mappákhoz az "Előzmények" lapon "Asztali parancsikon" gomb van
- Javítva: a hordozható programok "Megnyitás"/"Mentés" ablakai már nem jelenítik meg, hogy "A hely nem érhető el". A Launch.bat mostantól létrehozza a Data mappában a Desktop, Downloads, Music, Pictures, Videos és Saved Games mappákat (korábban nem léteztek, és a Windows éppen ott nyitotta meg a párbeszédablakot). Már elkészített mappáknál elég újra létrehozni a Launch.bat fájlt a "Csak Launch.bat" móddal, vagy kézzel létrehozni ezeket a mappákat a Data mappában
- Lefordítva mind a 34 nyelvre

## v9.1

- Felület nyelve: „Nyelv” lap (földgömbbel), mint a Windows beállításaiban: minden nyelv a saját nevén jelenik meg, alatta a neve a felület nyelvén. Az ablak, a súgók, a napló, a párbeszédablakok és az előzmények le vannak fordítva. A nyelv váltásakor az ablak újraindul; a beállítások megmaradnak
- Nyelvek: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Első indításkor a Windows nyelvét használja (ha szerepel a fordítottak között), különben az angolt
- A portabilizer.log fájl továbbra is oroszul készül, így könnyebb kiszűrni a hibákat

## v9.0

- Nem kell könyvtárakat telepíteni: a program látja, melyekre van szüksége egy játéknak vagy alkalmazásnak, és felajánlja, hogy az exe mellé teszi őket (a fájlok be vannak építve a Portabilizerbe)
- DirectX: a June 2010 kiadás és a régebbi 2005-2009 kiadások (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) régi játékokhoz
- Visual C++ 2010, 2012, 2013 és 2015-2022, OpenAL (a wrap_oal.dll-lel együtt)
- Azokat a Cab készleteket, amelyeket a program maga nem tud olvasni, már nem hagyja ki: a kicsomagolást az expand.exe végzi (Windows)
- A könyvtárkészletet a tools/collect_redist.bat szkript állítja össze

## v8.9

- R mód: a szokásos exe-t már nem másolja, hanem áthelyezi az App mappába. Egy lemezen ez azonnali, és nem kell hozzá extra hely (korábban futás közben kétszeres helyre volt szükség)
- Archívumoknál és telepítőknél az R módnak továbbra is kell hely: először kicsomagolja őket, és csak utána törli a forrást. Másik lemezre is kicsomagolhat a „Hová” mező segítségével
- Az R mód súgója és megerősítő ablaka frissült
- Pixeles tollikonok (kék a szokásos verzióhoz, piros az R-hez) a „Klasszikus (rendszer)” témával; a többi téma sima ikonokat tart meg

## v8.8

- Frissítésellenőrzés: a program maga ellenőrzi a GitHub Releases oldalt, és szól, ha új verzió jelent meg (a „Verziók” lapon a jelölőnégyzettel kikapcsolható)
- Jobb együttműködés a Portabilizer Launcherrel: verziók listában, „újdonságok” leírás, telepítés egy kattintással

## v8.7

- Témák: világos, sötét, piros témák az R módhoz, saját szín választása
- A telepített 7-Zip automatikus keresése
- DirectX könyvtárak a programon belül (ha egy játékból hiányoznak, párbeszédablak jelenik meg)
- Indítás UAC-kérés nélkül a rendszergazdai jogot kérő programokhoz
- Egy duplikált memóriasúgó eltávolítva
