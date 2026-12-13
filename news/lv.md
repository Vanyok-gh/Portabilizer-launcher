# Kas jauns Portabilizer

## v11.9

- Programmas jaunie teksti ir iztulkoti visās saskarnes valodās
- Qt logs: uzraksti, pogas un dialoglodziņi, kas palika krievu valodā, tagad tiek tulkoti

## v11.8

- Qt logs: režīms R (radikālais) tagad darbojas tieši jaunajā logā, veco atvērt nevajag. Versiju pārslēdz cilnē „Versijas“, logs kļūst sarkans, un pirms avota dzēšanas tiek prasīts apstiprinājums. Vairākas mapes vai diskus ievada laukā „Fails vai mape“, atdalot ar " | " (režīmā R poga „Mape...“ pievieno mapi sarakstam). Saīsne „Portabilizer (R)“ atver Qt logu uzreiz režīmā R
- Qt logs: fons „Viļņi“ (maigi viļņi kā konsoļu ekrānsaudzētājos, bez sākuma un beigām; noklusējuma, var pārslēgt uz krāsu plankumiem). Poga „Pilnais režīms“ pārvietota no loga stūra uz cilni „Izskats“ un tagad saucas „Vecā versija“
- Qt logs: animēts fons. Poga „Pievienot animētu attēlu“ (GIF, WebP, APNG); pēc izvēles klipa beigas plūstoši pāriet sākumā, lai šuve nebūtu redzama. Klips tiek ielādēts atmiņā ar aptuveni 256 MB ierobežojumu
- Saīsne: pēc tās izveides tiek atsvaidzinātas darbvirsmas ikonas, bet, ja to neizdevās izveidot, iemesls tiek ierakstīts žurnālā
- X-Ray spēles no GOG: spēles valoda (ieskaņojums un teksti) tiek ievietota no `languages` mapē `localization`, kā to dara instalētājs. Bez tā spēle ievadā avarēja ar melnu ekrānu
- Darba beigās žurnāls parāda, cik ilgi ilga katrs posms
- Ātrāka vīrusu pārbaude: pats arhīvs netiek pārbaudīts (tiek pārbaudīts no tā atpakotais, pirms kaut kas no tā tiek palaists), un jau pārbaudītā mape `Extracted_archive` beigās netiek pārbaudīta vēlreiz
- X-Ray spēles no GOG instalētāja: spēle aizvērās uzreiz pēc palaišanas, jo `fsgame.ltx` nav saglabājumu un žurnālu ceļu (tos pievieno instalētājs). Tagad Portabilizer tos pievieno pats, iepriekšējais fails tiek paturēts kā `fsgame.ltx.orig`. Jau izveidotai mapei palaidiet režīmu „Tikai Launch.bat“
- Ārēja antivīrusa (MalwareTrace un citu) pieslēgšana ar protokolu 1-10, kas aprakstīts failā `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer nosūta tam failus (`--check <path> --json`), turpina pie „tīrs“, aptur darbu pie „aizdomīgs“ (atvērt antivīrusu / turpināt uz savu risku / pārtraukt) un apstājas pie apdraudējuma. Ja antivīrusa nav vai tas neatbild pēc protokola, Microsoft Defender pārbaude darbojas kā iepriekš

## v11.7

- Laidiena arhīvā tagad ir mape `source` ar pirmkodu: ja dators bloķē `Portabilizer.exe`, `Portabilizer.bat` pats palaiž programmu ar Python (iepriekš tas ziņoja, ka trūkst `portabilizer_v8.py`)
- Qt logs: pēc valodas maiņas tas restartējas Qt vidē (iepriekš atvērās vecais logs); valodu saraksts ir salasāms ar jebkuru motīvu
- Jauna izvēles rūtiņa „X-Ray: aizstāt fsgame.ltx ar standarta“ (abos logos, slēdzis `--force-fsgame`): rezerves risinājums, ja spēle nepalaižas fsgame.ltx ceļu dēļ, kas dažādās distribūcijās atšķiras. Iepriekšējais fails tiek saglabāts kā fsgame.ltx.orig, datu mape tiek izveidota App\\_appdata_
- Qt logs: pievienotas cilnes „Diagnostika“, „Versijas“ (atjauninājumu pārbaude), „ISO attēls“ un „Valoda“. Valoda tagad darbojas arī jaunajā logā. Režīmu R un „Vairāki diski“ atver ar pogu „Pilnais režīms“
- X-Ray spēles: ja datu mape no `fsgame.ltx` (`$app_data_root$`: saglabājumi, žurnāli, iestatījumi) neeksistē, Portabilizer to izveido. Bez tās spēle aizvērās uzreiz pēc starta ar kļūdu `assertion failed: path_exist($app_data_root$)`. Jau izveidotai mapei palaidiet režīmu „Tikai Launch.bat“
- Qt logs: tie paši iestatījumi, kas pilnajā logā. „Izskats“: motīvi (arī jūsu pašu un sarkanie priekš R), „Sava krāsa“, saskarnes izmērs, loga caurspīdīgums, krāsu pieskaņošana attēlam. „Pārveidotājs“: palaišanas režīms (UAC) un izvēles rūtiņas (TGA uz PNG, pilnekrāna optimizāciju atslēgšana, lieka noņemšana, NTFS saspiešana). Jaunie uzraksti pagaidām ir tikai krievu valodā
- Portabilizer.exe tagad atver jauno Qt logu (PySide6 ir iebūvēts exe failā). Poga „Pilnais režīms“ atver veco logu ar visām cilnēm, kur „Izskats“ -> „Jaunais logs (Qt)“ atgriež atpakaļ. Lai uzreiz atvērtu veco logu: slēdzis `--classic`; R versija atveras vecajā logā. Ja Qt neizdodas palaist, atveras vecais logs
- Jaunais Qt logs: cilne „Vēsture“ (atkārtot, palaist, saīsne, kopijas un avota dzēšana)
- Fona attēls vecajā logā tagad aizpilda visu logu platumā un augstumā (apgriezts malās, pielāgojas, mainot izmēru), nevis atrodas mazs uz balta
- Izmēģinājuma jaunais Qt logs (`Portabilizer-qt.bat`, vajadzīgs PySide6): cilnes „Pārveidotājs“ un „Izskats“, caurspīdīgi elementi, savs attēls vai kustīgs fons. Vecais logs paliek galvenais, jaunais vēl nav iekļauts `Portabilizer.exe`
- „Sava krāsa“: loga fons patiešām iegūst izvēlēto krāsu, neitrālais fons vairs nav sarkanīgs
- Vecā loga „Izskats“: saskarnes izmērs, loga caurspīdīgums, fona attēls ar krāsu pieskaņošanu
- Jaunie uzraksti pagaidām ir tikai krievu valodā
- GOG instalētāji, kuros spēle ir failos `-1.bin`, `-2.bin` (RAR sējumi): režīmos „Automātiski“ un „Tikai atpakot“ Portabilizer tos atpako pats, nepalaižot instalētāju un bez administratora tiesībām
- Vīrusu pārbaude ar Microsoft Defender: pirms darba sākuma tiek pārbaudīts avota fails (ar sējumiem un `.bin`) vai mape, un pēc atpakošanas tiek pārbaudīts rezultāts. Ligzdots instalētājs tiek pārbaudīts pirms palaišanas
- Apdraudējuma gadījumā var dzēst failus, ievietot tos karantīnā (to izlemj Defender) vai tomēr turpināt ar otru apstiprinājumu. Ja pārbaude neizdodas, tas neskaitās kā „tīrs“: programma jautā, vai turpināt
- Komandrindā: `--on-threat=stop|delete|quarantine|continue` (noklusējums `stop`, `continue` prasa `--yes`) un `--unscanned-ok`
- Jaunie uzraksti pagaidām ir tikai krievu valodā

## v11.6

- X-Ray 1.5 spēles: noklusējuma vadīklas būvēšanas laikā tiek ierakstītas failā `_appdata_\user.ltx`, tāpēc taustiņi darbojas uzreiz, neieejot iestatījumos un nenospiežot „Noklusējums“. Jūsu jau iestatītās vadīklas netiek mainītas
- Nelieli tehniski labojumi un izmaiņas

## v11.5

- Inno Setup / ISDone repaki: ja ISDone parādīja kļūdas logu (piemēram, `Runtime error 202`), bet izejas kods palika nulle, atpakošana agrāk skaitījās veiksmīga: programma iegaumēja konfigurāciju failā `archives.cfg` un izdzēsa darba mapi. Tagad šāda palaišana skaitās neveiksmīga, un darba mape `ISDone_work` tiek paturēta analīzei
- Ja Windows neļauj palaist izveidoto atpakotāju (WinError 5, „Access is denied“), žurnālā tagad ir skaidrs paskaidrojums, nevis nesaprotama kļūda: datoros ar politiku, kas aizliedz palaist jaunas un mainītas programmas, ISDone repaka atpakošana nav iespējama. Pārnēsājamā mape jāizveido citā datorā un jāpārnes

## v11.4

- Unreal Engine spēles Development būvējumā (exe mapē `Binaries\Win64` bez `-Shipping` nosaukumā) tagad tiek atpazītas tāpat kā Shipping: `Launch.bat` tieši palaiž projekta exe, nevis saknes palaidēju, kas prasa instalēt sistēmā DirectX un Visual C++ (strupceļš datorā bez administratora tiesībām)
- Ja avots ir Unreal projekta mape un blakus tai atrodas mape `Engine`, Portabilizer paņem abas: projekta mape (ar sākotnējo nosaukumu) un `Engine` parādās mapē `App`. Ja blakus nav `Engine`, žurnālā un atskaitē parādās brīdinājums: bez tās spēle aizveras uzreiz pēc palaišanas, tāpēc izvēlieties būvējuma sakni (mapi, kurā ir gan `Engine`, gan projekta mape) vai tās arhīvu

## v11.3

- Parole Inno Setup / ISDone repaku arhīviem tiek atrasta automātiski: ja blakus instalētājam ir ārēji arhīvi (`.bin`) un nav `archives.cfg`, Portabilizer ar `innounp` izvelk no instalētāja uzstādīšanas skriptu, atrod tajā paroli un ieraksta `archives.cfg` blakus instalētājam. Atrastie rezerves paroles varianti tiek ierakstīti žurnālā. Pēc tam atpakošana turpinās pati
- Repaku atpakošana vairs neizgāžas atmiņas dēļ: srep iestatījums `Memory` failā `cls.ini` netiek samazināts (pie 50% atpakošana izgāzās ar kļūdu „broken compressed data“)
- Par avotu var izmantot gatavu mapi ar programmu vai spēli bez instalētāja: tā tiek kopēta mapē `App` ar norises joslu un atcelšanu, galvenais exe tiek atrasts kā parasti (var norādīt savu, arī pilnu ceļu mapes iekšienē). Mape ar instalētāju tiek apstrādāta kā iepriekš
- Blakus „Vairāki diski...“ pievienota poga „Izvēlēties mapi...“: mape tiek izvēlēta pārveidošanai par pārnēsājamu, nevis atvērta kā arhīvs
- X-Ray 1.6 dzinēja spēles (ar `xrRender_R4.dll`): ja spēles iestatījumu faila `_appdata_\user.ltx` vēl nav, tas tiek izveidots ar DirectX 11 renderētāju. Vecais DirectX 9 renderētājs dažās grafikas kartēs nespēj nokompilēt ēnotājus (pārbaudīts ar integrēto Intel UHD 630), un spēle aizveras ar grafikas kartes kļūdu. Esošs `user.ltx` netiek mainīts; kartei bez DirectX 10/11 vienkārši iestatiet tajā `renderer renderer_r1`
- Atpakošanas dzinēja kļūdu logu teksts žurnālā atkal ir salasāms: kirilica vairs nepārvēršas jautājuma zīmēs

## v11.2

- Arhīva konfigurācija, kas nostrādāja (`arc.ini`), tiek iegaumēta failā `archives.cfg`: nākamreiz to izmēģina pirmo, un vairs nav lieku neveiksmīgu mēģinājumu ar kļūdu logiem
- Atpakošanas dzinēja kļūdu logi tiek automātiski nolasīti un aizvērti, to teksts nonāk programmas žurnālā; pie ziņojuma par neatbalstītu saspiešanas metodi programma pati pāriet uz nākamo konfigurāciju
- Laidiena būvējums tagad exe failā iegulst vēl vienu atpakošanas palīgrīku (`innounp.exe`), tāpat kā agrāk tika iegulti `innoextract.exe` un 7-Zip

## v11.1

- Ja spēlei ar vecu dzinēju nav faila `fsgame.ltx` (instalētāja skripts to izveido instalēšanas laikā, tāpēc atpakotā veidā tā nav), Portabilizer izveido standarta failu spēles saknē. Bez tā šādas spēles startējot avarēja ar `Cannot open file "fsgame.ltx"`. Saglabājumi un žurnāli tad nonāk mapē `App\_appdata_`, tas ir, pārnēsājamās mapes iekšienē. Komplekts pārbaudīts ar vienu spēli; ja jums ir īstais fails, ielieciet to izveidotā vietā
- Gudrāka galvenā exe izvēle mapē ar duci failu: priekšroka ir exe, kura nosaukums sakrīt ar programmas nosaukumu; ja ir gan 32 bitu, gan 64 bitu kopija, tiek ņemta 64 bitu; redaktori, konfigurētāji un serveri nonāk rindas beigās. Izvēlēties jums prasa tikai tad, ja kandidāti tiešām ir līdzvērtīgi
- Mapes `redist`, `prereq`, `directx` un līdzīgas tiek uzskatītas par dienesta mapēm: instalētāji tajās (piemēram, `D3D11Install.exe` Steam versijās) netiek uzskatīti par spēli un tiek uzskaitīti sistēmas komponentu atskaitē
- Testa utilītas (`testapp`) un exe faili no mapēm `dedicated`, `server`, `editor` nonāk rindas beigās: spēlēm ar vairākiem exe failiem mapē `bin` galvenais tiek izvēlēts bez liekiem jautājumiem
- Inno instalētāja daļu pārbaude (`name-1.bin`, `name-2.bin`…): trūkstošas, tukšas un daļēji lejupielādētas daļas tiek nosauktas žurnālā pirms atpakošanas sākuma
- Ja mapē `App` tiek atrasti sistēmas komponentu instalētāji (Visual C++, PhysX, DirectX, OpenAL, .NET), blakus rezultātam tiek izveidots `Install_redist.bat`: tas tos klusi instalē vienu pēc otra (vienreiz, kā administrators, datorā ar spēli)

## v11.0

- Ieteikumu panelis pēc neveiksmes vairs neklusē: ir padomi gadījumiem „instalētājs diskos nav atrasts“ un „instalēšana neizdevās“, un, ja gatava padoma nav, panelis to pasaka un norāda uz žurnālu
- Pēc pārveidošanas programma pasaka, vai mapē `App` ir sistēmas komponentu instalētāji (PhysX, Visual C++, DirectX, .NET): tie vienreiz jāinstalē datorā, kurā spēlēsiet, un tam vajadzīgas administratora tiesības
- Arhīvs, kurā nav ne programmas, ne instalētāja, tikai disku attēli (`.iso`), tagad tiek apstrādāts kā spēles disku komplekts: attēli tiek atpakoti numuru secībā un tajos meklē instalētāju. Agrāk šāds arhīvs beidzās ar kļūdu „Galvenais exe nav atrasts“
- Izvēles rūtiņa „Atslēgt pilnekrāna optimizācijas (vecas spēles)“ (`--nofso` komandrindā): ar to vecas spēles Windows 10/11 vairs nekļūst melnas un nemirgo. `Launch.bat` iestata spēlei saderības slāni tikai uz darbības laiku, reģistrs netiek mainīts un administratora tiesības nav vajadzīgas. Ja exe izmanto DirectDraw vai Direct3D 8, žurnālā un ieteikumos parādās padoms to ieslēgt
- InstallShield: apakšmape tādām grupām kā `Common<Name>` tagad tiek noteikta pēc kabineta struktūras (tukša augšējā līmeņa mape ar šādu nosaukumu), ne tikai divām zināmām grupām. Skripts `setup.inx` ir šifrēts, tāpēc tas ir minējums: programma to atzīmē žurnālā. Zināmās `CommonBundles` un `CommonSettings` darbojas kā iepriekš
- 110 jaunas frāzes ir pārtulkotas visās programmas valodās (padomi neveiksmes gadījumā, atskaite pēc pārveidošanas, saderības rūtiņa, režīms „Vairāki diski“, NTFS saspiešana un citas). Agrāk tās tika rādītas krieviski
- Faili `.pyc` un mapes `__pycache__` ir noņemti no repozitorija un pievienots `.gitignore`: Python kešatmiņa vairs nenonāk komitos
- Iestatījumu rindas cilnē „Pārveidotājs“ (režīms, palaišana, rūtiņas) pārceļas jaunā rindā, ja logs ir šaurs: agrāk dažas rūtiņas tika nogrieztas un nebija redzamas

## v10.9

- Tehniskas izmaiņas

## v10.8

- Rezerves `Portabilizer.bat` un `Portabilizer (R).bat` kļuvuši gudrāki. Tie palaiž `Portabilizer.exe`, un, ja dators to bloķē (`Access is denied` skolas un darba datoros), tie to pasaka un paši atver Portabilizer ar Python. Tam vajadzīgs Python ar instalētu Tkinter un `portabilizer_v8.py` blakus tiem, apakšmapē `source`, mapē `..\source` vai līmeni augstāk (palaidējs pats ieliek pirmkodu mapē `source`)
- `build.bat` un laidiena process šos bat failus ņem no `assets\bat`, tāpēc `dist` un arhīvā ir vienādi faili
- Izlabota versija programmā: laidiens 10.7 tika uzbūvēts ar numuru 10.6

## v10.7

- Tehniskas izmaiņas

## v10.6

- Tehniskas izmaiņas

## v10.5

- 7-Zip kļūda „Cannot create symbolic link“ (arhīvi no macOS/Linux) vairs neaptur atpakošanu, ja tā ir vienīgais neveiksmes iemesls: Windows bez administratora tiesībām šādas saites neveido, bet pārējie faili tiek atpakoti, un ar to pietiek
- Rezerves palaišana: `Portabilizer.bat` un `Portabilizer (R).bat` tagad atrodas blakus `Portabilizer.exe`. Dažos ierobežotos datoros (piemēram, darba) exe ar dubultklikšķi neatveras, bet ar bat failu atveras

## v10.4

- Jauns instalētāja veids: InstallShield disks (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Faili tiek lasīti tieši no kabinetiem, nepalaižot instalētāju un bez administratora tiesībām; katram failam tiek pārbaudīts MD5. No diska tiek paņemta tikai spēle (bez DirectX, Adobe Reader, TeamSpeak un citām valodām), tādi instalētāji kā PhysX tiek ielikti mapē `App\_redist` un vienreiz instalēti spēļu datorā

## v10.3

- Disku spēles un jauni instalētāju veidi: spēle vairākos diskos vienā uzdevumā ar pogu „Vairāki diski...“ blakus laukam „Fails“. Pievienojiet mapes, arhīvus (zip, 7z, rar) un iso attēlus pa vienam, secībai nav nozīmes. Diski tiek izkārtoti darba mapē ar latīņu nosaukumiem (Disc1, Disc2...), kas novērš kļūdu 1311, ko izraisa kirilica ceļos. Avota mapes netiek mainītas (darba kopija veidota ar cietajām saitēm). Instalētājs ar disku tabulu tiek atrasts automātiski, otrā diska .cab faili tiek pievienoti automātiski; darba kopija tiek dzēsta pēc veiksmīgas būvēšanas
- Katram diskam tiek izveidots attēls `Discs\<label>.iso`, sējumu etiķetes (TRAOD1, TRAOD2) tiek ņemtas no instalētāja, nevis no mapju nosaukumiem
- Spēles disks bez sējuma etiķetes msi failā tiek atpazīts pēc Setup.exe/AutoRun.exe blakus msi; diska msi tiek meklēts pirms parasta instalētāja. Viena mape (spēles disks) laukā „Fails“ tiek apstrādāta tāpat kā viens disks
- Iestatījumu faili, ko instalētājs raksta ar INI komandām (tabula IniFile), tiek izveidoti diska pārveidošanas laikā. Vienai spēlei tas ir `Locale.ini`: bez tā spēle aizvērās ar kļūdu `Failed to load 'Locale.ini'`. Reģistra atslēga failam `Registry\keys.txt` tiek ņemta no `SOFTWARE\...`, nevis no failu asociācijām
- Jauns veids: Relic instalētājs (gameInst.exe + Data\Install.lua). Spēle tiek izkārtota tieši no Data pēc instalētāja saraksta (faili un .zip), bez 8 GB diska kopijas un nepalaižot gameInst.exe; katram failam tiek pārbaudīts MD5. Tiek ierakstīts reģistrs (HKCU) un pievienota VC++ 2005 SP1 izpildlaika vide. Tas darbojas arī diskam arhīva iekšienē: faili tiek pārvietoti (pēc MD5 pārbaudes), vajadzīgā brīvā vieta ir apmēram spēles lielumā. Produkta atslēga attēlā nav iekļauta; ja spēlei vajadzīga tiešsaistes aktivizācija Relic serveros, kuru vairs nav, saturs var palikt bloķēts
- DirectX un Visual C++: Visual C++ 2005 un 2008 (side-by-side): programma nolasa exe manifestu, noskaidro, kura Microsoft.VC80/VC90 CRT vai OpenMP versija vajadzīga, un, ja tās sistēmā nav (WinSxS), ieliek piemērotu komplektu no mapes dx blakus spēlei. Administratora tiesības nav vajadzīgas. Ja vajadzīgā versija nav pieejama, žurnālā un piezīmēs ir norādīts, kura tā ir. Iebūvēts: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) un OpenMP tiem
- Jauni moduļi pzp_lzx.py un pzp_cab.py: cab failu ar LZX saspiešanu (vcredist, msi, exe pakotnes) lasīšana tīrā Python. tools/collect_sxs.py savāc komplektus no vcredist_*.exe, msi, merge moduļiem un zip mapē dx: lai pievienotu vēl vienu versiju, iedodiet tam vajadzīgo vcredist
- Trūkstošās DirectX/VC++ bibliotēkas tiek meklētas ne tikai exe failā, bet arī blakus esošajos dll failos (vienā spēlē `d3dx9_30.dll` vajag dzinēja dll). DX_fix.bat ņem vērā spēles bitu skaitu (x86/x64) un ieliek tikai trūkstošās bibliotēkas (agrāk tas vienmēr ņēma x64 un kopēja visus 101 failus, kas sabojāja 32 bitu spēles)
- Mape dx tiek meklēta arī blakus Portabilizer.exe, ne tikai exe iekšienē; build.bat brīdina, ja dx nav atrasta
- Režīms R un rezultāta lielums: režīms R darbojas ar mapēm un vairākiem diskiem. Pēc pārbaudīti veiksmīga darba tiek dzēstas avota mapes un faili (arhīviem visi sējumi) un pagaidu kopijas. Diska sakne un lietotāja mapes (Downloads, Desktop, Documents) nekad netiek dzēstas. Režīmā R Relic disks netiek kopēts, bet pārvietots uz App. Atjaunināts apraksts cilnē „Versijas“ un padoms apstiprinājuma logā
- Divas neobligātas rūtiņas galvenajā cilnē (pēc noklusējuma izslēgtas, izvēle tiek iegaumēta). „Noņemt lieko“: no App noņem VC++/DirectX/.NET instalētājus, atinstalētājus, dienesta msi failus un Readme failus citās valodās (angļu paliek), spēles dati netiek aiztikti. „Saspiest mapi ar NTFS“: compact /c, spēlei nemanāmi, administratora tiesības nav vajadzīgas; izlaiž, ja nav NTFS
- Cits: spēles ekrānuzņēmumi: rūtiņa „Spēles ekrānuzņēmumi: TGA uz PNG pēc iziešanas“ (pēc noklusējuma izslēgta). Pārveidošana notiek tikai pēc iziešanas no spēles, tikai šīs spēles ekrānuzņēmumiem, oriģināli tiek saglabāti, ar 60 sekunžu ierobežojumu. To izslēdz, izdzēšot `Screenshots_PNG.txt` blakus Launch.bat
- build.bat: ja Python nav atrasts un mapē python_installer (vai tools, vai blakus build.bat) ir instalētājs python-*.exe, būvējums piedāvā to instalēt pašreizējam lietotājam bez administratora tiesībām. Gatavajam Portabilizer.exe Python nav vajadzīgs. Pats instalētājs repozitorijā neietilpst

## v10.2

- Disku spēles: par galveno exe tiek izvēlēts izlabotais spēles būvējums (TRAOD_P4.exe), nevis `Launcher.exe`: bez administratora tiesībām palaidējs klusi aizveras, un Launch.bat „neko nedarīja“
- Diska attēls `Discs\<label>.iso` tagad tiek izveidots arī tad, ja spēle bija arhīvā (agrāk tas tika izlaists, jo instalētāja mape atradās izvades mapē)

## v10.1

- Vairāku disku instalētāji: trūkstošie `.cab` faili (pēc tabulas Media, piemēram, `Release.cab` un `Common.cab` no 2. diska) tiek meklēti blakus, kaimiņu mapēs un arhīva iekšienē un automātiski pievienoti instalētājam; ja faila nav, žurnālā skaidri pateikts, kurš vajadzīgs un kurā diskā tas ir
- ZIP/arhīvs ar vairākām disku mapēm (`диск 1`, `диск 2`) tiek apstrādāts kā viens uzdevums: instalētājs no arhīva ar disku spēli vairs netiek aizstāts ar `Launcher.exe` no diska

## v10.0

- Disku spēļu pārveidošana. Ja izvēlējāties vecas spēles `.msi` instalētāju no diska, Portabilizer tagad pats dara sekojošo:
- nolasa tā tabulas (disku etiķetes `TRAOD1`/`TRAOD2`, reģistra ierakstus, mapes „no diska“);
- pārvieto failus „no diska“ (piemēram, `Data\Audio`) uz spēles mapi bez kopēšanas (vieta netiek tērēta velti);
- izveido `Registry\<game>.reg` ar iestatījumiem, ko mēdza rakstīt instalētājs (lietotāja reģistrā, bez administratora tiesībām), un `keys.txt`, lai spēles iestatījumi saglabātos;
- no mapes ar instalētāju (ja tajā ir `Data`) izveido pirmā diska attēlu `Discs\<label>.iso`; Launch.bat to piemontē pirms palaišanas un pēc tam atmontē;
- pielieto exe failam pārbaudītus saderības ielāpus (pašlaik: VMR9 video pēc noklusējuma vienam vecam dzinējam, bez kā spēle Windows 10/11 avarē ievadā); oriģināls tiek saglabāts kā `.bak`
- Ja instalētāja nav (gatava spēles mape), žurnāls rāda padomus par exe: kuras reģistra atslēgas tas lasa un vai pārbauda disku
- Izlabots: `{ROOT}` failā `.reg` tika aizstāts ar vienkāršām atpakaļslīpsvītrām (`.reg` vajag dubultas); saglabātie iestatījumi tagad tiek ielādēti pirms galvenajiem `.reg` failiem, tāpēc pēc mapes pārvietošanas ceļi paliek pareizi
- Piezīmes par disku pārveidošanu: `docs/AoD_notes.md`

## v9.4

- Vecas disku spēles: darba mape palaišanas laikā. Ja exe ir mapē `bin` un blakus `bin` ir `data`, Launch.bat palaiž spēli no instalācijas saknes (citādi tā neatrod savus datus un ielādes laikā avarē)
- Mape `Discs` blakus Launch.bat: `*.iso` attēli no tās tiek piemontēti pirms palaišanas un atmontēti pēc programmas aizvēršanas (kā „Mount“ programmā Explorer, bez administratora tiesībām)
- Mape `Registry` blakus Launch.bat: `*.reg` faili pirms palaišanas tiek ielādēti lietotāja reģistrā (`{ROOT}` tajos tiek aizstāts ar ceļu uz pārnēsājamo mapi); atslēgas no `Registry\keys.txt` pēc iziešanas tiek saglabātas `Registry\saved` un ielādētas nākamreiz
- Šim nolūkam tiek izveidots `Portable.ps1`; bez mapēm `Discs` un `Registry` Launch.bat darbojas kā iepriekš

## v9.3.5

- Galvenais exe: InstallShield dienesta palīgprogrammas (_ISDel.exe un līdzīgas) vairs netiek izvēlētas par programmu

## v9.3.4

- MSI: pirms atpakošanas tiek pārbaudīts, kuru nesaspiesto failu trūkst blakus msi (piemēram, nav visu otrā diska failu). Šādi faili tiek izlaisti, viss pārējais atpakots; izlaisto failu saraksts tiek ierakstīts žurnālā

## v9.3.3

- MSI: komponenta DirectX9 faili (mape DirectX9 diskā) atpakošanas laikā tiek izlaisti, bez tiem msiexec izgāzās ar kļūdu 1309

## v9.3.2

- MSI pakotnes, kurām vajag InstallScript dzinēju (isscript.msi, vajadzīgas administratora tiesības): izvilkšana bez instalēšanas tagad tiek atkārtota uz pakotnes pagaidu kopijas bez InstallScript darbībām. msiexec.log paliek rezultāta mapē

## v9.3.1

- Izlabota MSI izvilkšana bez instalēšanas: msiexec saņēma nepareizi noformētu parametru TARGETDIR (ar atstarpēm ceļā) un darba vietā rādīja palīdzību

## v9.3

- Jauna cilne „ISO attēls“: no mapes ar diska failiem izveido ISO attēlu ar vajadzīgo sējuma etiķeti (piemēram, TRAOD1). Vecām spēlēm, kas prasa ievietot disku: attēlu piemontē ar labo klikšķi „Mount“ (Windows 10 un 11), tas parādās kā DVD diskdzinis ar šo etiķeti, un spēle redz „disku“
- Attēls tiek veidots bez trešo pušu programmām (ISO 9660 un Joliet: gari nosaukumi un Unicode, faili līdz 4 GB)
- Pārtulkots visās 34 valodās

## v9.2

- Darbvirsmas saīsne: pēc būvēšanas Portabilizer jautā, vai izveidot saīsni. Dubultklikšķis uz tās palaiž programmu no pārnēsājamās mapes
- Saīsnes ikona tiek ņemta no pašas programmas; ja exe nav ikonas, tiek izmantots blakus esošs .ico vai ikona no diska autorun.inf
- Rezultāta mapē ir Create_Shortcut.bat: ja mape pārvietota, palaidiet to, un saīsne tiks izveidota no jauna. Cilnē „Vēsture“ ir poga „Saīsne uz darbvirsmas“ jau izveidotām mapēm
- Izlabots: logi „Atvērt“/„Saglabāt“ pārnēsājamās programmās vairs nerāda „Location is not available“. Launch.bat tagad mapē Data izveido mapes Desktop, Downloads, Music, Pictures, Videos un Saved Games (agrāk to nebija, un Windows atvēra dialogu tieši tur). Jau izveidotām mapēm vienkārši izveidojiet Launch.bat no jauna ar režīmu „Tikai Launch.bat“ vai izveidojiet šīs mapes mapē Data pašrocīgi
- Pārtulkots visās 34 valodās

## v9.1

- Interfeisa valoda: cilne "Valoda" (ar globusu), tāpat kā Windows iestatījumos: katra valoda parādīta ar savu nosaukumu, bet zem tā ir nosaukums interfeisa valodā. Logs, padomi, žurnāls, dialogi un vēsture ir tulkoti. Mainot valodu, logs tiek pārstartēts; iestatījumi tiek saglabāti
- Valodas: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Pirmajā palaišanas reizē tiek izmantota Windows valoda (ja tā ir starp tulkotajām), citādi angļu valoda
- Fails portabilizer.log joprojām tiek rakstīts krieviski, kas atvieglo kļūdu izpēti

## v9.0

- Bibliotēkas nav jāinstalē: programma redz, kuras vajadzīgas spēlei vai lietotnei, un piedāvā tās novietot blakus exe (faili ir iebūvēti Portabilizer)
- DirectX: 2010. gada jūnijs un vecākie 2005-2009 izlaidumi (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) vecām spēlēm
- Visual C++ 2010, 2012, 2013 un 2015-2022, OpenAL (kopā ar wrap_oal.dll)
- Cab komplekti, ko programma pati nevar nolasīt, vairs netiek izlaisti: izvilkšanu veic expand.exe (Windows)
- Bibliotēku komplekts tiek veidots ar skriptu tools/collect_redist.bat

## v8.9

- Režīms R: parasts exe vairs netiek kopēts, bet pārvietots uz mapi App. Vienā diskā tas notiek acumirklī un nav vajadzīga papildu vieta (agrāk darbības laikā bija vajadzīga divkārša vieta)
- Arhīviem un instalētājiem režīmam R vēl joprojām vajadzīga vieta: tie vispirms tiek izpakoti un tikai pēc tam avots tiek dzēsts. Izpakot var uz citu disku, izmantojot lauku "Kur"
- Režīma R padoms un apstiprinājuma logs ir atjaunināti
- Pikseļu pildspalvas ikonas (zilas parastajai versijai, sarkanas R) ar tēmu "Klasiskā (sistēmas)"; citas tēmas saglabā gludās ikonas

## v8.8

- Atjauninājumu pārbaude: programma pati pārbauda GitHub Releases un paziņo, kad iznākusi jauna versija (var izslēgt ar izvēles rūtiņu cilnē "Versijas")
- Labāka sadarbība ar Portabilizer Launcher: versijas sarakstā, apraksts "kas jauns", instalēšana ar vienu klikšķi

## v8.7

- Tēmas: gaišā, tumšā, sarkanās tēmas režīmam R, savas krāsas izvēle
- Automātiska instalētā 7-Zip meklēšana
- DirectX bibliotēkas programmas iekšienē (ja spēlei to trūkst, parādās dialogs)
- Palaišana bez UAC pieprasījuma programmām, kas prasa administratora tiesības
- Noņemts dublētais atmiņas padoms
