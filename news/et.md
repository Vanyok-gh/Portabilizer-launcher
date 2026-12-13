# Mis on Portabilizeris uut

## v11.9

- Programmi uued tekstid on tõlgitud kõigisse liidese keeltesse
- Qt aken: venekeelseks jäänud sildid, nupud ja dialoogid on nüüd tõlgitud

## v11.8

- Qt aken: R-režiim (radikaalne) töötab nüüd otse uues aknas, vana akent pole vaja avada. Versiooni vahetatakse vahekaardil "Versioonid", aken muutub punaseks ja enne lähtefaili kustutamist küsitakse kinnitust. Mitu kausta või ketast sisestatakse väljale "Fail või kaust" eraldajaga " | " (R-režiimis lisab nupp "Kaust..." kausta loendisse). Otsetee "Portabilizer (R)" avab Qt akna kohe R-režiimis
- Qt aken: taust "Lained" (pehmed lained nagu konsooli ekraanisäästjates, ilma alguse ja lõputa; vaikimisi, saab vahetada värvilaikude vastu). Nupp "Täisrežiim" viidi akna nurgast vahekaardile "Välimus" ja selle nimi on nüüd "Vana versioon"
- Qt aken: animeeritud taust. Nupp "Lisa animeeritud pilt" (GIF, WebP, APNG); soovi korral sulandub klipi lõpp sujuvalt algusesse, nii et õmblust pole näha. Klipp laaditakse mällu piiranguga umbes 256 MB
- Otsetee: pärast selle loomist värskendatakse töölaua ikoone ja kui seda ei õnnestunud luua, kirjutatakse põhjus logisse
- X-Ray mängud GOG-ist: mängu keel (pealelugemine ja tekstid) paigutatakse kaustast `languages` kausta `localization`, nagu teeb installer. Ilma selleta jooksis mäng sissejuhatuses musta ekraaniga kokku
- Töö lõpus näitab logi, kui kaua iga etapp kestis
- Kiirem viirusekontroll: arhiivi ennast ei kontrollita (sellest lahti pakitu kontrollitakse enne, kui sealt midagi käivitatakse) ja juba kontrollitud `Extracted_archive` ei kontrollita lõpus uuesti
- X-Ray mängud GOG-installerist: mäng sulgus kohe pärast käivitamist, sest failis `fsgame.ltx` puuduvad salvestuste ja logide teed (need lisab installer). Nüüd lisab Portabilizer need ise, eelmine fail säilitatakse nimega `fsgame.ltx.orig`. Juba ehitatud kausta jaoks käivitage režiim "Ainult Launch.bat"
- Välise viirusetõrje (MalwareTrace ja teised) ühendamine protokolli 1-10 kaudu, mida kirjeldab `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer saadab sellele faile (`--check <path> --json`), jätkab vastuse "puhas" korral, peatub vastuse "kahtlane" korral (avada viirusetõrje / jätkata omal vastutusel / lõpetada) ja katkestab ohu korral. Kui viirusetõrjet pole või see ei vasta protokolli järgi, töötab Microsoft Defenderi kontroll nagu varem

## v11.7

- Väljalaske arhiivis on nüüd kaust `source` lähtekoodiga: kui arvuti blokeerib faili `Portabilizer.exe`, käivitab `Portabilizer.bat` programmi ise Pythoni kaudu (varem teatas see, et `portabilizer_v8.py` puudub)
- Qt aken: pärast keele vahetamist taaskäivitub see Qt-s (varem avanes vana aken); keelte loend on loetav iga teemaga
- Uus märkeruut "X-Ray: asenda fsgame.ltx standardsega" (mõlemas aknas, võti `--force-fsgame`): varuvariant, kui mäng ei käivitu fsgame.ltx teede tõttu, mis erinevad distributsiooniti. Eelmine fail salvestatakse nimega fsgame.ltx.orig, andmekaust luuakse kohta App\\_appdata_
- Qt aken: lisatud vahekaardid "Diagnostika", "Versioonid" (uuenduste kontroll), "ISO-tõmmis" ja "Keel". Keel rakendub nüüd ka uues aknas. R-režiim ja "Mitu ketast" avatakse nupuga "Täisrežiim"
- X-Ray mängud: kui andmekausta failist `fsgame.ltx` (`$app_data_root$`: salvestused, logid, seaded) pole olemas, loob Portabilizer selle. Ilma selleta sulgus mäng kohe pärast käivitamist veaga `assertion failed: path_exist($app_data_root$)`. Juba ehitatud kausta jaoks käivitage režiim "Ainult Launch.bat"
- Qt aken: samad seaded mis täisaknas. "Välimus": teemad (sh teie enda omad ja punased R jaoks), "Oma värv", liidese suurus, akna läbipaistvus, värvi sobitamine pildiga. "Teisendaja": käivitusrežiim (UAC) ja märkeruudud (TGA PNG-ks, täisekraani optimeerimiste keelamine, liigse eemaldamine, NTFS-tihendus). Uued pealdised on praegu ainult vene keeles
- Portabilizer.exe avab nüüd uue Qt akna (PySide6 on exe-faili sisse ehitatud). Nupp "Täisrežiim" avab vana akna kõigi vahekaartidega, kus "Välimus" -> "Uus aken (Qt)" viib tagasi. Vana akna otse avamiseks: võti `--classic`; R-versioon avaneb vanas aknas. Kui Qt ei käivitu, avaneb vana aken
- Uus Qt aken: vahekaart "Ajalugu" (korda, käivita, otsetee, koopia ja lähtefaili kustutamine)
- Vana akna taustapilt täidab nüüd kogu akna laiuses ja kõrguses (servad kärbitakse, suuruse muutmisel kohandatakse), mitte ei paikne väikesena valgel
- Proovi jaoks uus Qt aken (`Portabilizer-qt.bat`, vajab PySide6): vahekaardid "Teisendaja" ja "Välimus", poolläbipaistvad elemendid, oma pilt või liikuv taust. Põhiliseks jääb vana aken, uus pole veel failis `Portabilizer.exe`
- "Oma värv": akna taust võtab tõesti valitud värvi, neutraalne taust pole enam punakas
- Vana akna "Välimus": liidese suurus, akna läbipaistvus, taustapilt värvi sobitamisega
- Uued pealdised on praegu ainult vene keeles
- GOG-installerid, kus mäng on failides `-1.bin`, `-2.bin` (RAR-köited): režiimides "Auto" ja "Ainult lahtipakkimine" pakib Portabilizer need ise lahti, installerit käivitamata ja administraatori õigusteta
- Viirusekontroll Microsoft Defenderiga: enne töö algust kontrollitakse lähtefaili (koos köidete ja `.bin`-failidega) või kausta ning pärast lahtipakkimist tulemust. Pesastatud installerit kontrollitakse enne selle käivitamist
- Ohu korral saab failid kustutada, panna karantiini (otsustab Defender) või siiski jätkata teise kinnitusega. Kui kontroll ebaõnnestub, ei loeta seda tulemuseks "puhas": programm küsib, kas jätkata
- Käsureal: `--on-threat=stop|delete|quarantine|continue` (vaikimisi `stop`, `continue` nõuab `--yes`) ja `--unscanned-ok`
- Uued pealdised on praegu ainult vene keeles

## v11.6

- X-Ray 1.5 mängud: vaikejuhtnupud kirjutatakse ehitamise ajal faili `_appdata_\user.ltx`, nii et klahvid töötavad kohe, ilma seadetesse minemata ja nuppu "Vaikimisi" vajutamata. Teie juba seadistatud juhtnuppe ei muudeta
- Väiksemad tehnilised parandused ja muudatused

## v11.5

- Inno Setup / ISDone ümberpakendid: kui ISDone näitas veaakent (näiteks `Runtime error 202`), kuid väljumiskood jäi nulliks, loeti lahtipakkimine varem õnnestunuks: programm jättis konfiguratsiooni faili `archives.cfg` meelde ja kustutas töökausta. Nüüd loetakse selline käivitus ebaõnnestunuks ja töökaust `ISDone_work` jäetakse analüüsiks alles
- Kui Windows ei luba ehitatud lahtipakkijal käivituda (WinError 5, "Access is denied"), näitab logi nüüd arusaadava vea asemel krüptilise selget selgitust: arvutites, mille poliitika keelab uute ja muudetud programmide käivitamise, on ISDone ümberpakendi lahtipakkimine võimatu. Portatiivne kaust tuleb teha teises arvutis ja üle tõsta

## v11.4

- Unreal Engine mängud Development-ehituses (exe kaustas `Binaries\Win64`, nimes puudub `-Shipping`) tuntakse nüüd ära samamoodi nagu Shipping: `Launch.bat` käivitab otse projekti exe, mitte juurkäivitajat, mis palub paigaldada süsteemi DirectX ja Visual C++ (administraatori õigusteta arvutis tupik)
- Kui lähteks on Unreali projekti kaust ja selle kõrval on kaust `Engine`, võtab Portabilizer mõlemad: projekti kaust (algse nimega) ja `Engine` ilmuvad kausta `App`. Kui `Engine` kõrval puudub, ilmub logisse ja aruandesse hoiatus: ilma selleta sulgub mäng kohe pärast käivitamist, seega valige ehituse juurkaust (kaust, mis sisaldab nii `Engine` kui ka projekti kausta) või selle arhiiv

## v11.3

- Inno Setup / ISDone ümberpakendi arhiivide parool leitakse automaatselt: kui installeri kõrval on välised arhiivid (`.bin`) ja puudub `archives.cfg`, ekstraktib Portabilizer installerist `innounp` abil paigaldusskripti, leiab sealt parooli ja kirjutab installeri kõrvale `archives.cfg`. Leitud varuparoolide variandid kirjutatakse logisse. Seejärel jätkub lahtipakkimine iseenesest
- Ümberpakendite lahtipakkimine ei ebaõnnestu enam mälu tõttu: srepi seadet `Memory` failis `cls.ini` ei vähendata (väärtusel 50% ebaõnnestus lahtipakkimine veaga "broken compressed data")
- Lähteks saab kasutada valmis kausta programmi või mänguga, ilma installerita: see kopeeritakse kausta `App` edenemisriba ja katkestamisvõimalusega, peamine exe leitakse nagu tavaliselt (võite määrata enda oma, ka täieliku teena kaustas). Installeriga kausta töödeldakse endiselt nagu varem
- Nupu "Mitu ketast..." kõrvale lisati nupp "Vali kaust...": kaust valitakse portimiseks, mitte ei avata arhiivina
- X-Ray 1.6 mootori mängud (failiga `xrRender_R4.dll`): kui mängu seadete faili `_appdata_\user.ltx` veel pole, luuakse see DirectX 11 renderdajaga. Vana DirectX 9 renderdaja ei suuda mõnel graafikakaardil varjutajaid kompileerida (kontrollitud integreeritud Intel UHD 630 peal) ja mäng sulgub graafikakaardi veaga. Olemasolevat `user.ltx` faili ei muudeta; DirectX 10/11 toeta kaardi jaoks määrake seal lihtsalt `renderer renderer_r1`
- Lahtipakkimismootori veaakende tekst on logis jälle loetav: kirillitsa tähed ei muutu enam küsimärkideks

## v11.2

- Toiminud arhiivi konfiguratsioon (`arc.ini`) jäetakse meelde failis `archives.cfg`: järgmisel korral proovitakse seda esimesena ja tarbetuid ebaõnnestunud katseid veaakendega enam pole
- Lahtipakkimismootori veaaknad loetakse ja suletakse automaatselt, nende tekst läheb programmi logisse; toetamata tihendusmeetodi teate korral liigub programm ise järgmise konfiguratsiooni juurde
- Väljalaske ehitus lisab nüüd exe-faili veel ühe abistava lahtipakkimistööriista (`innounp.exe`), samamoodi nagu varem lisati `innoextract.exe` ja 7-Zip

## v11.1

- Kui vanal mootoril mängul puudub fail `fsgame.ltx` (installeri skript loob selle paigaldamise ajal, seega lahtipakitud kujul seda pole), loob Portabilizer standardse faili mängu juurkausta. Ilma selleta jooksid sellised mängud käivitamisel kokku teatega `Cannot open file "fsgame.ltx"`. Salvestused ja logid lähevad siis kausta `App\_appdata_`, see tähendab portatiivse kausta sisse. Komplekti testiti ühel mängul; kui teil on päris fail, pange see loodud faili asemele
- Nutikam peamise exe valik kümnekonna failiga kaustas: eelistatakse exe-faili, mille nimi vastab programmi nimele; kui on nii 32-bitine kui ka 64-bitine koopia, võetakse 64-bitine; redaktorid, konfiguraatorid ja serverid lähevad järjekorra lõppu. Valikut küsitakse ainult siis, kui kandidaadid on tõesti võrdsed
- Kaustu `redist`, `prereq`, `directx` ja sarnaseid käsitletakse teeninduskaustadena: neis olevaid installereid (näiteks `D3D11Install.exe` Steami versioonides) ei peeta mänguks ja need loetletakse süsteemikomponentide aruandes
- Testutiliidid (`testapp`) ja exe-failid kaustadest `dedicated`, `server`, `editor` lähevad järjekorra lõppu: mängudes, mille kaustas `bin` on mitu exe-faili, valitakse peamine ilma lisaküsimusteta
- Inno installeri osade kontroll (`name-1.bin`, `name-2.bin`…): puuduvad, tühjad ja osaliselt allalaaditud osad nimetatakse logis enne lahtipakkimise algust
- Kui kaustast `App` leitakse süsteemikomponentide installerid (Visual C++, PhysX, DirectX, OpenAL, .NET), luuakse tulemuse kõrvale `Install_redist.bat`: see paigaldab need vaikselt ükshaaval (üks kord, administraatorina, mänguga arvutis)

## v11.0

- Soovituste paneel ei vaiki enam pärast ebaõnnestumist: juhtude "installerit ei leitud ketastelt" ja "paigaldamine ebaõnnestus" jaoks on vihjed ning kui valmis vihjet pole, ütleb paneel seda ja viitab logile
- Pärast portimist teatab programm, kui kaustas `App` on süsteemikomponentide installereid (PhysX, Visual C++, DirectX, .NET): need tuleb üks kord paigaldada arvutisse, kus hakkate mängima, ja selleks on vaja administraatori õigusi
- Arhiivi, mis ei sisalda programmi ega installerit, vaid ainult kettatõmmiseid (`.iso`), käsitletakse nüüd mänguketaste komplektina: tõmmised pakitakse lahti numbrite järjekorras ja neist otsitakse installerit. Varem lõppes selline arhiiv veaga "Peamist exe-faili ei leitud"
- Märkeruut "Keela täisekraani optimeerimised (vanad mängud)" (käsureal `--nofso`): vanad mängud Windows 10/11 all ei lähe sellega enam mustaks ega vilgu. `Launch.bat` määrab mängule ühilduvuskihi ainult käivituse ajaks, registrit ei muudeta ja administraatori õigusi pole vaja. Kui exe kasutab DirectDrawd või Direct3D 8, ilmub logisse ja soovitustesse vihje see sisse lülitada
- InstallShield: rühmade nagu `Common<Name>` alamkaust tuletatakse nüüd kabinetifaili struktuurist (sama nimega tühi ülataseme kaust), mitte ainult kahe teadaoleva rühma jaoks. Skript `setup.inx` on krüptitud, seega on see oletus: programm märgib selle logisse. Teadaolevad `CommonBundles` ja `CommonSettings` töötavad nagu varem
- 110 uut fraasi tõlgiti kõigisse programmi keeltesse (vihjed ebaõnnestumisel, portimisjärgne aruanne, ühilduvuse märkeruut, režiim "Mitu ketast", NTFS-tihendus ja muu). Varem kuvati neid vene keeles
- `.pyc`-failid ja `__pycache__` kaustad eemaldati repositooriumist ning lisati `.gitignore`: Pythoni vahemälu ei satu enam commit'idesse
- Seadete read vahekaardil "Teisendaja" (režiim, käivitus, märkeruudud) murtakse uuele reale, kui aken on kitsas: varem lõigati mõned märkeruudud ära ja need polnud näha

## v10.9

- Tehnilised muudatused

## v10.8

- Varuvariandid `Portabilizer.bat` ja `Portabilizer (R).bat` muutusid nutikamaks. Need käivitavad `Portabilizer.exe` ja kui arvuti selle blokeerib (`Access is denied` kooli- ja tööarvutites), teatavad sellest ning avavad Portabilizeri ise Pythoni kaudu. Selleks peab olema paigaldatud Python koos Tkinteriga ja `portabilizer_v8.py` peab asuma nende kõrval, alamkaustas `source`, kaustas `..\source` või ühe taseme võrra kõrgemal (käivitaja paneb lähtefailid ise kausta `source`)
- `build.bat` ja väljalaskeprotsess võtavad need bat-failid kaustast `assets\bat`, nii et `dist` ja arhiiv sisaldavad identseid faile
- Parandati programmi versiooninumber: väljalase 10.7 ehitati numbriga 10.6

## v10.7

- Tehnilised muudatused

## v10.6

- Tehnilised muudatused

## v10.5

- 7-Zipi viga "Cannot create symbolic link" (macOS/Linux arhiivid) ei peata enam lahtipakkimist, kui see on ainus ebaõnnestumise põhjus: Windows ei loo administraatori õigusteta selliseid linke, kuid ülejäänud failid pakitakse lahti ja sellest piisab
- Varukäivitus: `Portabilizer.bat` ja `Portabilizer (R).bat` asuvad nüüd faili `Portabilizer.exe` kõrval. Mõnes piirangutega arvutis (näiteks tööarvutis) ei avane exe topeltklõpsuga, kuid avaneb bat-faili kaudu

## v10.4

- Uus installeri tüüp: InstallShieldi ketas (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Failid loetakse otse kabinetifailidest, installerit käivitamata ja administraatori õigusteta; iga faili MD5 kontrollitakse. Kettalt võetakse ainult mäng (ilma DirectXi, Adobe Readeri, TeamSpeaki ja muude keelteta), installerid nagu PhysX pannakse kausta `App\_redist` ja paigaldatakse üks kord mänguarvutisse

## v10.3

- Kettamängud ja uued installerite tüübid: mitmel kettal mäng ühe ülesandena nupuga "Mitu ketast..." välja "Fail" kõrval. Lisage kaustu, arhiive (zip, 7z, rar) ja iso-tõmmiseid ükshaaval, järjekord pole oluline. Kettad paigutatakse töökausta ladinakeelsete nimedega (Disc1, Disc2...), mis kõrvaldab kirillitsast teedes põhjustatud vea 1311. Lähtekaustu ei muudeta (töökoopia tehakse kõvade linkidega). Kettatabeliga installer leitakse automaatselt, teise ketta .cab-failid ühendatakse automaatselt; töökoopia kustutatakse pärast edukat ehitust
- Iga ketta kohta ehitatakse tõmmis `Discs\<label>.iso`, köitesildid (TRAOD1, TRAOD2) võetakse installerist, mitte kaustanimedest
- Mänguketas, mille msi-s pole köitesilti, tuntakse ära msi kõrval oleva Setup.exe/AutoRun.exe järgi; ketta msi-d otsitakse enne tavalist installerit. Üksainus kaust (mänguketas) väljal "Fail" läheb sama teed nagu üksainus ketas
- Seadistusfailid, mille installer kirjutab INI-käskudega (tabel IniFile), luuakse ketta teisendamisel. Ühe mängu puhul on see `Locale.ini`: ilma selleta sulgus mäng veaga `Failed to load 'Locale.ini'`. Faili `Registry\keys.txt` registrivõti võetakse harust `SOFTWARE\...`, mitte failiseostest
- Uus tüüp: Relicu installer (gameInst.exe + Data\Install.lua). Mäng paigutatakse otse kaustast Data installeri loendi järgi (failid ja .zip), ilma ketta 8 GB koopiata ja faili gameInst.exe käivitamata; iga faili MD5 kontrollitakse. Kirjutatakse register (HKCU) ja lisatakse VC++ 2005 SP1 käituskeskkond. See töötab ka arhiivis oleva ketta puhul: failid teisaldatakse (pärast MD5 kontrolli), vaja on umbes mängu suuruse jagu vaba ruumi. Tootevõtit tõmmisesse ei lisata; kui mäng vajab võrguaktiveerimist Relicu serverites, mida enam pole, võib sisu jääda lukku
- DirectX ja Visual C++: Visual C++ 2005 ja 2008 (side-by-side): programm loeb exe manifesti, selgitab välja, millist Microsoft.VC80/VC90 CRT või OpenMP versiooni on vaja, ja kui seda süsteemis (WinSxS) pole, paneb mängu kõrvale sobiva komplekti dx-kaustast. Administraatori õigusi pole vaja. Kui nõutav versioon pole saadaval, ütlevad logi ja märkused, milline see on. Sisse ehitatud: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) ja nende OpenMP
- Uued moodulid pzp_lzx.py ja pzp_cab.py: LZX-tihendusega cab-failide (vcredist, msi, exe-paketid) lugemine puhtas Pythonis. tools/collect_sxs.py kogub komplektid failidest vcredist_*.exe, msi, merge-moodulitest ja zip-failidest dx-kausta: teise versiooni lisamiseks andke talle vajalik vcredist
- Puuduvaid DirectXi/VC++ teeke otsitakse mitte ainult exe-failist, vaid ka selle kõrval olevatest dll-failidest (ühes mängus vajab `d3dx9_30.dll` faili mootori dll). DX_fix.bat arvestab mängu bitisust (x86/x64) ja paneb ainult puuduvad teegid (varem võttis see alati x64 ja kopeeris kõik 101 faili, mis rikkus 32-bitised mängud)
- dx-kausta otsitakse ka faili Portabilizer.exe kõrvalt, mitte ainult exe seest; build.bat hoiatab, kui dx-i ei leita
- R-režiim ja tulemuse suurus: R-režiim töötab kaustade ja mitme kettaga. Pärast kontrollitud edu kustutatakse lähtekaustad ja -failid (arhiivide puhul kõik köited) ning ajutised koopiad. Ketta juurkausta ja kasutaja kaustu (Downloads, Desktop, Documents) ei kustutata kunagi. R-režiimis Relicu ketast ei kopeerita, vaid teisaldatakse kausta App. Uuendati kirjeldust vahekaardil "Versioonid" ja vihjet kinnitusaknas
- Kaks valikulist märkeruutu põhivahekaardil (vaikimisi väljas, valik jäetakse meelde). "Eemalda liigne": eemaldab kaustast App VC++/DirectX/.NET installerid, desinstallerid, teenindavad msi-failid ja teistes keeltes Readme-failid (ingliskeelne jääb), mänguandmeid ei puudutata. "Tihenda kaust NTFS-iga": compact /c, mängule märkamatu, administraatori õigusi pole vaja; mitte-NTFS puhul jäetakse vahele
- Muu: mängu ekraanipildid: märkeruut "Mängu ekraanipildid: TGA PNG-ks pärast väljumist" (vaikimisi väljas). Teisendamine toimub alles pärast mängust väljumist, ainult selle mängu ekraanipiltidele, originaalid säilitatakse, piiranguga 60 sekundit. Selle saab välja lülitada, kustutades faili `Screenshots_PNG.txt` faili Launch.bat kõrvalt
- build.bat: kui Pythonit ei leita ja kaustas python_installer (või tools, või faili build.bat kõrval) on installer python-*.exe, pakub ehitus selle paigaldamist praegusele kasutajale ilma administraatori õigusteta. Valmis Portabilizer.exe ei vaja Pythonit. Installer ise ei kuulu repositooriumi

## v10.2

- Kettamängud: peamiseks exe-failiks valitakse `Launcher.exe` asemel mängu paigatud ehitus (TRAOD_P4.exe): administraatori õigusteta sulgub käivitaja vaikselt ja Launch.bat "ei teinud midagi"
- Kettatõmmis `Discs\<label>.iso` luuakse nüüd ka siis, kui mäng oli arhiivi sees (varem jäeti see vahele, kuna installeri kaust oli väljundkausta sees)

## v10.1

- Mitme kettaga installerid: puuduvaid `.cab` faile (Media tabeli järgi, näiteks `Release.cab` ja `Common.cab` kettalt 2) otsitakse kõrvalt, naaberkaustadest ja arhiivi seest ning ühendatakse installeriga automaatselt; kui faili pole, ütleb logi selgelt, millist on vaja ja millisel kettal see on
- ZIP/arhiiv mitme kettakaustaga (`диск 1`, `диск 2`) töödeldakse ühe ülesandena: kettamänguga arhiivi installerit ei asendata enam ketta `Launcher.exe` failiga

## v10.0

- Kettamängu teisendamine. Kui valisite vana kettamängu `.msi` installeri, teeb Portabilizer nüüd ise järgmist:
- loeb selle tabeleid (kettasildid `TRAOD1`/`TRAOD2`, registrikirjed, "kettalt" kaustad);
- teisaldab "kettalt" failid (näiteks `Data\Audio`) mängu kausta neid kopeerimata (ruumi ei raisata);
- loob faili `Registry\<game>.reg` seadetega, mida installer kirjutas (kasutaja registrisse, administraatori õigusi pole vaja), ja `keys.txt`, et mängu seaded säiliksid;
- ehitab installerit sisaldavast kaustast (kui selles on `Data`) esimese ketta tõmmise `Discs\<label>.iso`; Launch.bat ühendab selle enne käivitamist ja lahutab pärast;
- rakendab exe-failile kontrollitud ühilduvuspaigad (praegu: VMR9 video vaikimisi ühe vana mootori jaoks, ilma milleta jookseb mäng Windows 10/11 all sissejuhatuses kokku); originaal salvestatakse nimega `.bak`
- Kui installerit pole (valmis mängukaust), näitab logi vihjeid exe kohta: milliseid registrivõtmeid see loeb ja kas see kontrollib ketast
- Parandatud: `{ROOT}` asendati `.reg` failides ühekordsete kaldkriipsudega (`.reg` vajab topeltkaldkriipse); salvestatud seaded laaditakse nüüd enne peamisi `.reg` faile, nii et teed jäävad pärast kausta teisaldamist õigeks
- Ketta teisendamise märkmed: `docs/AoD_notes.md`

## v9.4

- Vanad kettamängud: käivituse töökaust. Kui exe on kaustas `bin` ja `bin` kõrval on `data`, käivitab Launch.bat mängu paigalduse juurkaustast (muidu ei leia see oma andmeid ja jookseb laadimisel kokku)
- Kaust `Discs` faili Launch.bat kõrval: sealsed `*.iso` tõmmised ühendatakse enne käivitamist ja lahutatakse pärast programmi sulgumist (nagu "Ühenda" Exploreris, administraatori õigusi pole vaja)
- Kaust `Registry` faili Launch.bat kõrval: `*.reg` failid laaditakse enne käivitamist kasutaja registrisse (neis asendatakse `{ROOT}` portatiivse kausta teega); failis `Registry\keys.txt` olevad võtmed salvestatakse pärast väljumist kausta `Registry\saved` ja laaditakse järgmisel korral
- Selleks luuakse `Portable.ps1`; ilma kaustadeta `Discs` ja `Registry` töötab Launch.bat nagu varem

## v9.3.5

- Peamine exe: InstallShieldi teenindavaid abifaile (_ISDel.exe ja sarnased) ei valita enam programmiks

## v9.3.4

- MSI: enne lahtipakkimist kontrollitakse, millised tihendamata failid on msi kõrvalt puudu (näiteks mitte kõik teise ketta failid). Sellised failid jäetakse vahele, kõik muu pakitakse lahti; vahele jäetud failide loend kirjutatakse logisse

## v9.3.3

- MSI: DirectX9 komponendi failid (kettal kaust DirectX9) jäetakse lahtipakkimisel vahele, nendeta ebaõnnestus msiexec veaga 1309

## v9.3.2

- MSI-paketid, mis vajavad InstallScripti mootorit (isscript.msi, nõutavad administraatori õigused): paigalduseta ekstraktimist proovitakse nüüd uuesti paketi ajutisel koopial ilma InstallScripti toiminguteta. msiexec.log jääb tulemuskausta

## v9.3.1

- Parandatud MSI paigalduseta ekstraktimine: msiexec sai valesti vormindatud parameetri TARGETDIR (tühikutega teel) ja näitas töötamise asemel abiteksti

## v9.3

- Uus vahekaart "ISO-tõmmis": ehitab kettafailidega kaustast nõutava köitesildiga (näiteks TRAOD1) ISO-tõmmise. Vanade mängude jaoks, mis paluvad ketta sisestada: tõmmis ühendatakse paremklõpsuga "Ühenda" (Windows 10 ja 11), ilmub selle sildiga DVD-seadmena ja mäng näeb "ketast"
- Tõmmis tehakse ilma kolmandate osapoolte programmideta (ISO 9660 ja Joliet: pikad nimed ja Unicode, failid kuni 4 GB)
- Tõlgitud kõigisse 34 keelde

## v9.2

- Töölaua otsetee: pärast ehitust küsib Portabilizer, kas luua otsetee. Sellel topeltklõpsamine käivitab programmi portatiivsest kaustast
- Otsetee ikoon võetakse programmist endast; kui exe-failil ikooni pole, kasutatakse lähedal asuvat .ico faili või ketta autorun.inf ikooni
- Tulemuskaustas on Create_Shortcut.bat: kui kaust on teisaldatud, käivitage see ja otsetee luuakse uuesti. Vahekaardil "Ajalugu" on juba ehitatud kaustade jaoks nupp "Töölaua otsetee"
- Parandatud: portatiivsete programmide "Ava"/"Salvesta" aknad ei näita enam "Location is not available". Launch.bat loob nüüd kaustas Data kaustad Desktop, Downloads, Music, Pictures, Videos ja Saved Games (varem neid polnud ja Windows avas dialoogi just seal). Juba ehitatud kaustade puhul looge lihtsalt Launch.bat uuesti režiimiga "Ainult Launch.bat" või looge need kaustad kaustas Data käsitsi
- Tõlgitud kõigisse 34 keelde

## v9.1

- Liidese keel: vahekaart "Keel" (gloobusega), nagu Windowsi sätetes: iga keel on näidatud oma nimega ja selle all nimi liidese keeles. Aken, vihjed, logi, dialoogid ja ajalugu on tõlgitud. Keele vahetamisel aken taaskäivitub; sätted säilivad
- Keeled: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Esimesel käivitamisel kasutatakse Windowsi keelt (kui see on tõlgitute hulgas), muidu inglise keelt
- Fail portabilizer.log kirjutatakse endiselt vene keeles, mis teeb vigade analüüsi lihtsamaks

## v9.0

- Teeke pole vaja installida: programm näeb, mida mäng või rakendus vajab, ja pakub need exe kõrvale panna (failid on Portabilizerisse sisse ehitatud)
- DirectX: juuni 2010 ja vanemad 2005-2009 väljalasked (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) vanade mängude jaoks
- Visual C++ 2010, 2012, 2013 ja 2015-2022, OpenAL (koos wrap_oal.dll-iga)
- Cab-komplekte, mida programm ise lugeda ei oska, enam vahele ei jäeta: lahtipakkimise teeb expand.exe (Windows)
- Teekide komplekt koostatakse skriptiga tools/collect_redist.bat

## v8.9

- Režiim R: tavalist exe-faili enam ei kopeerita, vaid teisaldatakse kausta App. Ühel kettal on see hetkeline ega vaja lisaruumi (varem oli töö ajal vaja kahekordset ruumi)
- Arhiivide ja installerite puhul vajab režiim R siiski ruumi: need pakitakse kõigepealt lahti ja alles siis kustutatakse algfail. Saad lahti pakkida teisele kettale, kasutades välja "Kuhu"
- Režiimi R vihjet ja kinnitusakent uuendati
- Pikslilised pliiatsiikoonid (sinine tavaversioonile, punane režiimile R) teemaga "Klassikaline (süsteemne)"; teised teemad jätavad siledad ikoonid

## v8.8

- Uuenduste kontroll: programm kontrollib ise GitHub Releases'i ja teatab, kui ilmub uus versioon (saab välja lülitada vahekaardil "Versioonid" märkeruuduga)
- Töötab paremini koos Portabilizer Launcheriga: versioonid loendina, kirjeldus "mis on uut", paigaldus ühe klõpsuga

## v8.7

- Teemad: hele, tume, punased teemad režiimile R, vali oma värv
- Installitud 7-Zipi automaatne otsing
- DirectX-i teegid programmi sees (kui mängul neid pole, ilmub dialoog)
- Käivitamine ilma UAC-i päringuta programmidele, mis nõuavad administraatoriõigusi
- Eemaldatud korduv mälu vihje
