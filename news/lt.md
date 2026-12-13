# Kas naujo Portabilizer

## v11.9

- Nauji programos tekstai išversti į visas sąsajos kalbas
- Qt langas: rusiškai likę užrašai, mygtukai ir dialogai dabar verčiami

## v11.8

- Qt langas: režimas R (radikalus) dabar veikia tiesiog naujajame lange, senojo atidaryti nereikia. Versija perjungiama kortelėje „Versijos“, langas tampa raudonas, o prieš ištrinant šaltinį prašoma patvirtinimo. Keli aplankai ar diskai įvedami lauke „Failas arba aplankas“, atskiriant " | " (režime R mygtukas „Aplankas...“ prideda aplanką į sąrašą). Šaukinys „Portabilizer (R)“ atidaro Qt langą iškart režime R
- Qt langas: fonas „Bangos“ (švelnios bangos kaip konsolių ekrano užsklandose, be pradžios ir pabaigos; numatytasis, galima perjungti į spalvotas dėmes). Mygtukas „Pilnas režimas“ perkeltas iš lango kampo į kortelę „Išvaizda“ ir dabar vadinasi „Senoji versija“
- Qt langas: animuotas fonas. Mygtukas „Pridėti animuotą paveikslėlį“ (GIF, WebP, APNG); pasirinktinai klipo pabaiga sklandžiai pereina į pradžią, kad nesimatytų sandūros. Klipas įkeliamas į atmintį su maždaug 256 MB riba
- Šaukinys: jį sukūrus atnaujinamos darbalaukio piktogramos, o jei jo sukurti nepavyko, priežastis įrašoma į žurnalą
- X-Ray žaidimai iš GOG: žaidimo kalba (įgarsinimas ir tekstai) perkeliama iš `languages` į `localization`, kaip tai daro diegimo programa. Be to žaidimas per įžangą užstrigdavo su juodu ekranu
- Darbo pabaigoje žurnale matyti, kiek truko kiekvienas etapas
- Greitesnis virusų tikrinimas: pats archyvas netikrinamas (tikrinama tai, kas iš jo išpakuojama, prieš ką nors iš to paleidžiant), o jau patikrintas aplankas `Extracted_archive` pabaigoje nebetikrinamas
- X-Ray žaidimai iš GOG diegimo programos: žaidimas užsidarydavo iškart po paleidimo, nes `fsgame.ltx` nėra įrašytų žaidimų ir žurnalų kelių (juos prideda diegimo programa). Dabar Portabilizer juos prideda pats, ankstesnis failas paliekamas kaip `fsgame.ltx.orig`. Jau sukurtam aplankui paleiskite režimą „Tik Launch.bat“
- Išorinės antivirusinės (MalwareTrace ir kitų) prijungimas per protokolą 1-10, aprašytą `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer siunčia jai failus (`--check <path> --json`), tęsia, kai „švaru“, sustoja palaukti, kai „įtartina“ (atidaryti antivirusinę / tęsti savo rizika / stabdyti), ir sustabdo darbą aptikus grėsmę. Jei antivirusinės nėra arba ji neatsako pagal protokolą, Microsoft Defender tikrinimas veikia kaip anksčiau

## v11.7

- Laidos archyve dabar yra aplankas `source` su pradiniu kodu: jei kompiuteris blokuoja `Portabilizer.exe`, `Portabilizer.bat` pats paleidžia programą per Python (anksčiau pranešdavo, kad trūksta `portabilizer_v8.py`)
- Qt langas: pakeitus kalbą jis paleidžiamas iš naujo su Qt (anksčiau atsidarydavo senasis langas); kalbų sąrašas įskaitomas su bet kuria tema
- Naujas žymimasis langelis „X-Ray: pakeisti fsgame.ltx standartiniu“ (abiejuose languose, jungiklis `--force-fsgame`): atsarginis sprendimas, jei žaidimas nepasileidžia dėl kelių faile fsgame.ltx, kurie skirtinguose platinamuosiuose paketuose skiriasi. Ankstesnis failas išsaugomas kaip fsgame.ltx.orig, duomenų aplankas sukuriamas App\\_appdata_
- Qt langas: pridėtos kortelės „Diagnostika“, „Versijos“ (naujinių tikrinimas), „ISO atvaizdas“ ir „Kalba“. Kalba dabar taikoma ir naujajame lange. Režimas R ir „Keli diskai“ atidaromi mygtuku „Pilnas režimas“
- X-Ray žaidimai: jei duomenų aplanko iš `fsgame.ltx` (`$app_data_root$`: įrašyti žaidimai, žurnalai, nuostatos) nėra, Portabilizer jį sukuria. Be jo žaidimas užsidarydavo iškart po paleidimo su klaida `assertion failed: path_exist($app_data_root$)`. Jau sukurtam aplankui paleiskite režimą „Tik Launch.bat“
- Qt langas: tos pačios nuostatos kaip pilname lange. „Išvaizda“: temos (įskaitant jūsų pačių ir raudonas, skirtas R), „Sava spalva“, sąsajos dydis, lango skaidrumas, spalvų derinimas prie paveikslėlio. „Keitiklis“: paleidimo režimas (UAC) ir žymimieji langeliai (TGA į PNG, viso ekrano optimizacijų išjungimas, nereikalingų dalykų šalinimas, NTFS glaudinimas). Nauji užrašai kol kas tik rusų kalba
- Portabilizer.exe dabar atidaro naująjį Qt langą (PySide6 įtaisytas į exe). Mygtukas „Pilnas režimas“ atidaro senąjį langą su visomis kortelėmis, kuriame „Išvaizda“ -> „Naujas langas (Qt)“ grąžina atgal. Norint iškart atidaryti senąjį langą: jungiklis `--classic`; R versija atsidaro senajame lange. Jei Qt nepavyksta paleisti, atsidaro senasis langas
- Naujasis Qt langas: kortelė „Istorija“ (kartoti, paleisti, šaukinys, kopijos ir šaltinio šalinimas)
- Fono paveikslėlis senajame lange dabar užpildo visą langą pločiu ir aukščiu (apkarpomas ties kraštais, prisitaiko keičiant dydį), o ne stovi mažas baltame fone
- Bandomasis naujas Qt langas (`Portabilizer-qt.bat`, reikia PySide6): kortelės „Keitiklis“ ir „Išvaizda“, permatomi elementai, savas paveikslėlis arba judantis fonas. Senasis langas lieka pagrindinis, naujasis dar neįtrauktas į `Portabilizer.exe`
- „Sava spalva“: lango fonas iš tiesų įgauna pasirinktą spalvą, neutralus fonas nebėra rausvas
- Senojo lango „Išvaizda“: sąsajos dydis, lango skaidrumas, fono paveikslėlis su spalvų derinimu
- Nauji užrašai kol kas tik rusų kalba
- GOG diegimo programos, kuriose žaidimas yra failuose `-1.bin`, `-2.bin` (RAR tomai): režimuose „Automatinis“ ir „Tik išpakuoti“ Portabilizer juos išpakuoja pats, nepaleisdamas diegimo programos ir be administratoriaus teisių
- Virusų tikrinimas su Microsoft Defender: prieš pradedant darbą tikrinamas šaltinio failas (su tomais ir `.bin`) arba aplankas, o po išpakavimo tikrinamas rezultatas. Įdėtoji diegimo programa patikrinama prieš paleidžiant
- Aptikus grėsmę galima ištrinti failus, perkelti juos į karantiną (tai sprendžia Defender) arba vis tiek tęsti su antru patvirtinimu. Jei tikrinimas nepavyksta, tai nelaikoma „švaru“: programa klausia, ar tęsti
- Komandų eilutėje: `--on-threat=stop|delete|quarantine|continue` (numatyta `stop`, `continue` reikalauja `--yes`) ir `--unscanned-ok`
- Nauji užrašai kol kas tik rusų kalba

## v11.6

- X-Ray 1.5 žaidimai: numatytieji valdikliai kūrimo metu įrašomi į `_appdata_\user.ltx`, todėl klavišai veikia iškart, neinant į nuostatas ir nespaudžiant „Numatytieji“. Jau jūsų sukonfigūruoti valdikliai nekeičiami
- Smulkūs techniniai pataisymai ir pakeitimai

## v11.5

- Inno Setup / ISDone repakai: jei ISDone parodydavo klaidos langą (pavyzdžiui, `Runtime error 202`), bet išėjimo kodas likdavo nulis, išpakavimas anksčiau buvo laikomas sėkmingu: programa įsimindavo konfigūraciją faile `archives.cfg` ir ištrindavo darbinį aplanką. Dabar toks paleidimas laikomas nesėkmingu, o darbinis aplankas `ISDone_work` paliekamas analizei
- Jei Windows neleidžia paleisti sukurto išpakuotojo (WinError 5, „Access is denied“), žurnale dabar pateikiamas aiškus paaiškinimas, o ne miglota klaida: kompiuteriuose su politika, draudžiančia paleisti naujas ir pakeistas programas, ISDone repako išpakuoti neįmanoma. Nešiojamąjį aplanką reikia sukurti kitame kompiuteryje ir perkelti

## v11.4

- Unreal Engine žaidimai Development versijoje (exe aplanke `Binaries\Win64` be `-Shipping` pavadinime) dabar atpažįstami taip pat kaip Shipping: `Launch.bat` tiesiogiai paleidžia projekto exe, o ne šakninį paleidiklį, kuris prašo įdiegti į sistemą DirectX ir Visual C++ (aklavietė kompiuteryje be administratoriaus teisių)
- Jei šaltinis yra Unreal projekto aplankas, o šalia jo yra aplankas `Engine`, Portabilizer paima abu: projekto aplankas (su pradiniu pavadinimu) ir `Engine` atsiranda aplanke `App`. Jei šalia nėra `Engine`, žurnale ir ataskaitoje pasirodo įspėjimas: be jo žaidimas užsidaro iškart po paleidimo, todėl rinkitės versijos šaknį (aplanką, kuriame yra ir `Engine`, ir projekto aplankas) arba jos archyvą

## v11.3

- Inno Setup / ISDone repakų archyvų slaptažodis randamas automatiškai: jei šalia diegimo programos yra išorinių archyvų (`.bin`) ir nėra `archives.cfg`, Portabilizer su `innounp` ištraukia iš diegimo programos sąrankos scenarijų, randa jame slaptažodį ir šalia diegimo programos įrašo `archives.cfg`. Rasti atsarginiai slaptažodžio variantai įrašomi į žurnalą. Tada išpakavimas tęsiasi savaime
- Repakų išpakavimas nebežlunga dėl atminties: srep nuostata `Memory` faile `cls.ini` nemažinama (ties 50% išpakavimas nutrūkdavo su klaida „broken compressed data“)
- Šaltiniu gali būti paruoštas aplankas su programa ar žaidimu, be diegimo programos: jis nukopijuojamas į `App` su eigos juosta ir atšaukimu, pagrindinis exe randamas kaip įprastai (galima nurodyti savo, taip pat ir visą kelią aplanko viduje). Aplankas su diegimo programa apdorojamas kaip anksčiau
- Šalia „Keli diskai...“ pridėtas mygtukas „Pasirinkti aplanką...“: aplankas pasirenkamas paversti nešiojamuoju, o ne atidaromas kaip archyvas
- X-Ray 1.6 variklio žaidimai (su `xrRender_R4.dll`): jei žaidimo nuostatų failo `_appdata_\user.ltx` dar nėra, jis sukuriamas su DirectX 11 atvaizdavimo varikliu. Senasis DirectX 9 variklis kai kuriose vaizdo plokštėse nesukompiliuoja šešėliuoklių (patikrinta su integruota Intel UHD 630), ir žaidimas užsidaro su vaizdo plokštės klaida. Esamas `user.ltx` nekeičiamas; plokštei be DirectX 10/11 tiesiog įrašykite jame `renderer renderer_r1`
- Išpakavimo variklio klaidų langų tekstas žurnale vėl įskaitomas: kirilica nebevirsta klaustukais

## v11.2

- Suveikusi archyvo konfigūracija (`arc.ini`) įsimenama faile `archives.cfg`: kitą kartą ji išbandoma pirma, todėl nebėra nereikalingų nesėkmingų bandymų su klaidų langais
- Išpakavimo variklio klaidų langai perskaitomi ir uždaromi automatiškai, jų tekstas patenka į programos žurnalą; gavusi pranešimą apie nepalaikomą glaudinimo metodą, programa pati pereina prie kitos konfigūracijos
- Laidos versija dabar į exe įdeda dar vieną pagalbinį išpakavimo įrankį (`innounp.exe`), kaip anksčiau buvo įdedami `innoextract.exe` ir 7-Zip

## v11.1

- Jei žaidimas su senu varikliu neturi failo `fsgame.ltx` (diegimo programos scenarijus jį sukuria diegiant, todėl išpakuotame pavidale jo nėra), Portabilizer sukuria standartinį žaidimo šaknyje. Be jo tokie žaidimai paleidžiami užlūždavo su `Cannot open file "fsgame.ltx"`. Įrašyti žaidimai ir žurnalai tada patenka į `App\_appdata_`, tai yra į nešiojamojo aplanko vidų. Rinkinys išbandytas su vienu žaidimu; jei turite tikrąjį failą, įdėkite jį vietoj sukurtojo
- Protingesnis pagrindinio exe pasirinkimas aplanke su keliolika failų: pirmenybę turi exe, kurio pavadinimas sutampa su programos pavadinimu; jei yra ir 32 bitų, ir 64 bitų kopijos, imama 64 bitų; rengyklės, konfigūravimo įrankiai ir serveriai nukeliami į eilės galą. Pasirinkti jūsų prašoma tik tada, kai kandidatai iš tiesų lygiaverčiai
- Aplankai `redist`, `prereq`, `directx` ir panašūs laikomi tarnybiniais: juose esančios diegimo programos (pavyzdžiui, `D3D11Install.exe` Steam versijose) nelaikomos žaidimu ir išvardijamos sistemos komponentų ataskaitoje
- Bandomieji įrankiai (`testapp`) ir exe failai iš aplankų `dedicated`, `server`, `editor` nukeliami į eilės galą: žaidimuose su keliais exe failais aplanke `bin` pagrindinis parenkamas be papildomų klausimų
- Inno diegimo programos dalių tikrinimas (`name-1.bin`, `name-2.bin`…): trūkstamos, tuščios ir iki galo neatsisiųstos dalys įvardijamos žurnale prieš pradedant išpakuoti
- Jei aplanke `App` randama sistemos komponentų diegimo programų (Visual C++, PhysX, DirectX, OpenAL, .NET), šalia rezultato sukuriamas `Install_redist.bat`: jis tyliai įdiegia jas vieną po kitos (vieną kartą, administratoriaus teisėmis, kompiuteryje su žaidimu)

## v11.0

- Rekomendacijų skydelis po nesėkmės nebetyli: yra patarimai atvejams „diegimo programa diskuose nerasta“ ir „įdiegti nepavyko“, o jei paruošto patarimo nėra, skydelis tai pasako ir nurodo žurnalą
- Pavertus nešiojamuoju programa praneša, ar aplanke `App` yra sistemos komponentų diegimo programų (PhysX, Visual C++, DirectX, .NET): jas reikia vieną kartą įdiegti kompiuteryje, kuriame žaisite, ir tam reikia administratoriaus teisių
- Archyvas, kuriame nėra nei programos, nei diegimo programos, o tik diskų atvaizdai (`.iso`), dabar apdorojamas kaip žaidimo diskų rinkinys: atvaizdai išpakuojami numerių tvarka ir juose ieškoma diegimo programos. Anksčiau toks archyvas baigdavosi klaida „Pagrindinis exe nerastas“
- Žymimasis langelis „Išjungti viso ekrano optimizacijas (seni žaidimai)“ (`--nofso` komandų eilutėje): su juo seni žaidimai Windows 10/11 nebejuoduoja ir nemirga. `Launch.bat` nustato žaidimui suderinamumo sluoksnį tik veikimo metu, registras nekeičiamas ir administratoriaus teisių nereikia. Jei exe naudoja DirectDraw arba Direct3D 8, žurnale ir rekomendacijose atsiranda patarimas jį įjungti
- InstallShield: tokių grupių kaip `Common<Name>` poaplankis dabar nustatomas pagal kabinetų struktūrą (tuščias viršutinio lygio aplankas tokiu pavadinimu), o ne tik dviem žinomoms grupėms. Scenarijus `setup.inx` užšifruotas, todėl tai spėjimas: programa tai pažymi žurnale. Žinomos `CommonBundles` ir `CommonSettings` veikia kaip anksčiau
- 110 naujų frazių išversta į visas programos kalbas (patarimai po nesėkmės, ataskaita po pavertimo nešiojamuoju, suderinamumo langelis, režimas „Keli diskai“, NTFS glaudinimas ir kita). Anksčiau jos buvo rodomos rusiškai
- Iš saugyklos pašalinti `.pyc` failai ir `__pycache__` aplankai, pridėtas `.gitignore`: Python podėlis nebepatenka į įrašus (commits)
- Nuostatų eilutės kortelėje „Keitiklis“ (režimas, paleidimas, žymimieji langeliai) persikelia į naują eilutę, jei langas siauras: anksčiau kai kurie langeliai būdavo nukirpti ir nematomi

## v10.9

- Techniniai pakeitimai

## v10.8

- Atsarginiai `Portabilizer.bat` ir `Portabilizer (R).bat` tapo protingesni. Jie paleidžia `Portabilizer.exe`, o jei kompiuteris jį blokuoja (`Access is denied` mokyklų ir darbo kompiuteriuose), tai praneša ir patys atidaro Portabilizer per Python. Tam reikia Python su įdiegtu Tkinter ir `portabilizer_v8.py` šalia jų, poaplankyje `source`, aplanke `..\source` arba vienu lygiu aukščiau (paleidiklis pats įdeda pradinį kodą į `source`)
- `build.bat` ir laidos leidimo procesas šiuos bat failus ima iš `assets\bat`, todėl `dist` ir archyve yra vienodi failai
- Pataisyta versija programoje: laida 10.7 buvo sukurta su numeriu 10.6

## v10.7

- Techniniai pakeitimai

## v10.6

- Techniniai pakeitimai

## v10.5

- 7-Zip klaida „Cannot create symbolic link“ (archyvai iš macOS/Linux) nebestabdo išpakavimo, jei tai vienintelė nesėkmės priežastis: Windows be administratoriaus teisių tokių nuorodų nekuria, bet kiti failai išpakuojami ir to pakanka
- Atsarginis paleidimas: `Portabilizer.bat` ir `Portabilizer (R).bat` dabar yra šalia `Portabilizer.exe`. Kai kuriuose apribotuose kompiuteriuose (pavyzdžiui, darbo) exe dukart spustelėjus neatsidaro, bet atsidaro per bat failą

## v10.4

- Naujas diegimo programos tipas: InstallShield diskas (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Failai skaitomi tiesiai iš kabinetų, nepaleidžiant diegimo programos ir be administratoriaus teisių; kiekvienam failui tikrinamas MD5. Iš disko paimamas tik žaidimas (be DirectX, Adobe Reader, TeamSpeak ir kitų kalbų), tokios diegimo programos kaip PhysX įdedamos į `App\_redist` ir vieną kartą įdiegiamos žaidimų kompiuteryje

## v10.3

- Diskiniai žaidimai ir nauji diegimo programų tipai: žaidimas keliuose diskuose viena užduotimi mygtuku „Keli diskai...“ šalia lauko „Failas“. Pridėkite aplankus, archyvus (zip, 7z, rar) ir iso atvaizdus po vieną, tvarka nesvarbi. Diskai išdėstomi darbiniame aplanke lotyniškais pavadinimais (Disc1, Disc2...), ir tai pašalina klaidą 1311, kurią sukelia kirilica keliuose. Šaltinio aplankai nekeičiami (darbinė kopija daroma kietosiomis nuorodomis). Diegimo programa su diskų lentele randama automatiškai, antrojo disko .cab failai prijungiami automatiškai; po sėkmingo kūrimo darbinė kopija ištrinama
- Kiekvienam diskui sukuriamas atvaizdas `Discs\<label>.iso`, tomų žymos (TRAOD1, TRAOD2) imamos iš diegimo programos, o ne iš aplankų pavadinimų
- Žaidimo diskas be tomo žymos msi faile atpažįstamas pagal Setup.exe/AutoRun.exe šalia msi; disko msi ieškoma anksčiau nei įprastos diegimo programos. Vienas aplankas (žaidimo diskas) lauke „Failas“ apdorojamas taip pat kaip vienas diskas
- Nuostatų failai, kuriuos diegimo programa rašo INI komandomis (lentelė IniFile), sukuriami konvertuojant diską. Vienam žaidimui tai `Locale.ini`: be jo žaidimas užsidarydavo su klaida `Failed to load 'Locale.ini'`. Registro raktas failui `Registry\keys.txt` imamas iš `SOFTWARE\...`, o ne iš failų susiejimų
- Naujas tipas: Relic diegimo programa (gameInst.exe + Data\Install.lua). Žaidimas išdėstomas tiesiai iš Data pagal diegimo programos sąrašą (failai ir .zip), be 8 GB disko kopijos ir nepaleidžiant gameInst.exe; kiekvienam failui tikrinamas MD5. Įrašomas registras (HKCU) ir pridedama VC++ 2005 SP1 vykdymo aplinka. Veikia ir diskui archyvo viduje: failai perkeliami (po MD5 patikros), reikalinga laisva vieta yra maždaug žaidimo dydžio. Produkto raktas į atvaizdą neįtraukiamas; jei žaidimui reikia aktyvinimo internetu nebeegzistuojančiuose Relic serveriuose, turinys gali likti užrakintas
- DirectX ir Visual C++: Visual C++ 2005 ir 2008 (side-by-side): programa perskaito exe manifestą, sužino, kurios Microsoft.VC80/VC90 CRT ar OpenMP versijos reikia, ir, jei jos sistemoje nėra (WinSxS), įdeda tinkamą rinkinį iš aplanko dx šalia žaidimo. Administratoriaus teisių nereikia. Jei reikiamos versijos nėra, žurnale ir pastabose nurodoma, kuri tai versija. Įtaisyta: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) ir OpenMP joms
- Nauji moduliai pzp_lzx.py ir pzp_cab.py: cab failų su LZX glaudinimu (vcredist, msi, exe paketai) skaitymas grynu Python. tools/collect_sxs.py surenka rinkinius iš vcredist_*.exe, msi, merge modulių ir zip į aplanką dx: norėdami pridėti dar vieną versiją, duokite jam reikiamą vcredist
- Trūkstamų DirectX/VC++ bibliotekų ieškoma ne tik exe faile, bet ir šalia esančiuose dll failuose (viename žaidime `d3dx9_30.dll` reikia variklio dll failui). DX_fix.bat atsižvelgia į žaidimo bitų skaičių (x86/x64) ir įdeda tik trūkstamas bibliotekas (anksčiau visada imdavo x64 ir kopijuodavo visus 101 failus, o tai sugadindavo 32 bitų žaidimus)
- Aplanko dx ieškoma ir šalia Portabilizer.exe, ne tik exe viduje; build.bat įspėja, jei dx nerasta
- Režimas R ir rezultato dydis: režimas R veikia su aplankais ir keliais diskais. Patikrinus, kad pavyko, ištrinami šaltinio aplankai ir failai (archyvų visi tomai) bei laikinos kopijos. Disko šaknis ir naudotojo aplankai (Downloads, Desktop, Documents) niekada netrinami. Režime R Relic diskas ne kopijuojamas, o perkeliamas į App. Atnaujintas aprašas kortelėje „Versijos“ ir užuomina patvirtinimo lange
- Du neprivalomi žymimieji langeliai pagrindinėje kortelėje (pagal numatymą išjungti, pasirinkimas įsimenamas). „Pašalinti nereikalingus dalykus“: iš App pašalinamos VC++/DirectX/.NET diegimo programos, šalinimo programos, tarnybiniai msi failai ir Readme failai kitomis kalbomis (anglų lieka), žaidimo duomenys neliečiami. „Suglaudinti aplanką su NTFS“: compact /c, žaidimui nepastebima, administratoriaus teisių nereikia; praleidžiama, jei ne NTFS
- Kita: žaidimo ekrano kopijos: žymimasis langelis „Žaidimo ekrano kopijos: TGA į PNG išėjus“ (pagal numatymą išjungtas). Konvertuojama tik išėjus iš žaidimo, tik šio žaidimo ekrano kopijos, originalai paliekami, su 60 sekundžių riba. Išjungiama ištrinant `Screenshots_PNG.txt` šalia Launch.bat
- build.bat: jei Python nerastas, o aplanke python_installer (arba tools, arba šalia build.bat) yra diegimo programa python-*.exe, kūrimo metu pasiūloma ją įdiegti dabartiniam naudotojui be administratoriaus teisių. Paruoštam Portabilizer.exe Python nereikia. Pati diegimo programa nėra saugyklos dalis

## v10.2

- Diskiniai žaidimai: pagrindiniu exe pasirenkama pataisyta žaidimo versija (TRAOD_P4.exe), o ne `Launcher.exe`: be administratoriaus teisių paleidiklis tyliai užsidaro, ir Launch.bat „nieko nedarydavo“
- Disko atvaizdas `Discs\<label>.iso` dabar sukuriamas ir tada, kai žaidimas buvo archyve (anksčiau buvo praleidžiama, nes diegimo programos aplankas buvo išvesties aplanko viduje)

## v10.1

- Kelių diskų diegimo programos: trūkstamų `.cab` failų (pagal lentelę Media, pavyzdžiui, `Release.cab` ir `Common.cab` iš 2 disko) ieškoma šalia, gretimuose aplankuose ir archyvo viduje, ir jie automatiškai prijungiami prie diegimo programos; jei failo nėra, žurnale aiškiai pasakoma, kurio reikia ir kuriame diske jis yra
- ZIP/archyvas su keliais diskų aplankais (`диск 1`, `диск 2`) apdorojamas kaip viena užduotis: diegimo programa iš archyvo su diskiniu žaidimu nebepakeičiama `Launcher.exe` iš disko

## v10.0

- Diskinių žaidimų konvertavimas. Jei pasirinkote seno žaidimo iš disko `.msi` diegimo programą, Portabilizer dabar pats daro štai ką:
- perskaito jos lenteles (diskų žymas `TRAOD1`/`TRAOD2`, registro įrašus, aplankus „iš disko“);
- perkelia failus „iš disko“ (pavyzdžiui, `Data\Audio`) į žaidimo aplanką jų nekopijuodamas (vieta nešvaistoma);
- sukuria `Registry\<game>.reg` su nuostatomis, kurias įrašydavo diegimo programa (į naudotojo registrą, be administratoriaus teisių), ir `keys.txt`, kad žaidimo nuostatos išliktų;
- iš aplanko su diegimo programa (jei jame yra `Data`) sukuria pirmojo disko atvaizdą `Discs\<label>.iso`; Launch.bat jį prijungia prieš paleidimą ir po to atjungia;
- pritaiko exe failui patikrintas suderinamumo pataisas (šiuo metu: VMR9 vaizdo atkūrimas pagal numatymą vienam senam varikliui, be kurio žaidimas Windows 10/11 užlūžta per įžangą); originalas išsaugomas kaip `.bak`
- Jei diegimo programos nėra (paruoštas žaidimo aplankas), žurnale pateikiami patarimai apie exe: kuriuos registro raktus jis skaito ir ar tikrina diską
- Pataisyta: `{ROOT}` faile `.reg` buvo pakeičiamas viengubais atvirkštiniais brūkšniais (`.reg` reikia dvigubų); išsaugotos nuostatos dabar įkeliamos prieš pagrindinius `.reg` failus, todėl perkėlus aplanką keliai lieka teisingi
- Pastabos apie diskų konvertavimą: `docs/AoD_notes.md`

## v9.4

- Seni diskiniai žaidimai: darbinis aplankas paleidžiant. Jei exe yra aplanke `bin`, o šalia `bin` yra `data`, Launch.bat paleidžia žaidimą iš įdiegimo šaknies (kitaip jis neranda savo duomenų ir užlūžta įkeliant)
- Aplankas `Discs` šalia Launch.bat: jame esantys `*.iso` atvaizdai prijungiami prieš paleidimą ir atjungiami programai užsidarius (kaip „Mount“ programoje Explorer, be administratoriaus teisių)
- Aplankas `Registry` šalia Launch.bat: `*.reg` failai prieš paleidimą įkeliami į naudotojo registrą (`{ROOT}` juose pakeičiamas keliu į nešiojamąjį aplanką); raktai iš `Registry\keys.txt` išėjus išsaugomi į `Registry\saved` ir kitą kartą įkeliami
- Tam sukuriamas `Portable.ps1`; be aplankų `Discs` ir `Registry` Launch.bat veikia kaip anksčiau

## v9.3.5

- Pagrindinis exe: InstallShield tarnybinės pagalbinės programos (_ISDel.exe ir panašios) programa nebepasirenkamos

## v9.3.4

- MSI: prieš išpakuojant patikrinama, kurių nesuglaudintų failų trūksta šalia msi (pavyzdžiui, ne visi antrojo disko failai). Tokie failai praleidžiami, visa kita išpakuojama; praleistų failų sąrašas įrašomas į žurnalą

## v9.3.3

- MSI: komponento DirectX9 failai (aplankas DirectX9 diske) išpakuojant praleidžiami, be jų msiexec nutrūkdavo su klaida 1309

## v9.3.2

- MSI paketai, kuriems reikia InstallScript variklio (isscript.msi, reikia administratoriaus teisių): ištraukimas be diegimo dabar pakartojamas su laikina paketo kopija be InstallScript veiksmų. msiexec.log lieka rezultato aplanke

## v9.3.1

- Pataisytas MSI ištraukimas be diegimo: msiexec gaudavo neteisingai suformuotą parametrą TARGETDIR (su tarpais kelyje) ir vietoj darbo parodydavo žinyną

## v9.3

- Nauja kortelė „ISO atvaizdas“: iš aplanko su disko failais sukuria ISO atvaizdą su reikiama tomo žyma (pavyzdžiui, TRAOD1). Seniems žaidimams, kurie prašo įdėti diską: atvaizdas prijungiamas dešiniuoju spustelėjimu „Mount“ (Windows 10 ir 11), atsiranda kaip DVD įrenginys su ta žyma, ir žaidimas mato „diską“
- Atvaizdas daromas be trečiųjų šalių programų (ISO 9660 ir Joliet: ilgi pavadinimai ir Unicode, failai iki 4 GB)
- Išversta į visas 34 kalbas

## v9.2

- Darbalaukio šaukinys: po sukūrimo Portabilizer klausia, ar sukurti šaukinį. Dukart jį spustelėjus programa paleidžiama iš nešiojamojo aplanko
- Šaukinio piktograma imama iš pačios programos; jei exe neturi piktogramos, naudojamas šalia esantis .ico arba piktograma iš disko autorun.inf
- Rezultato aplanke yra Create_Shortcut.bat: jei aplankas perkeltas, paleiskite jį, ir šaukinys bus sukurtas iš naujo. Kortelėje „Istorija“ yra mygtukas „Darbalaukio šaukinys“ jau sukurtiems aplankams
- Pataisyta: langai „Atidaryti“/„Išsaugoti“ nešiojamosiose programose neberodo „Location is not available“. Launch.bat dabar aplanke Data sukuria aplankus Desktop, Downloads, Music, Pictures, Videos ir Saved Games (anksčiau jų nebuvo, o Windows atidarydavo dialogą būtent ten). Jau sukurtiems aplankams tiesiog iš naujo sukurkite Launch.bat režimu „Tik Launch.bat“ arba rankiniu būdu sukurkite šiuos aplankus aplanke Data
- Išversta į visas 34 kalbas

## v9.1

- Sąsajos kalba: skirtukas "Kalba" (su gaublio piktograma), kaip Windows nustatymuose: kiekviena kalba rodoma savo pavadinimu, o po juo yra pavadinimas sąsajos kalba. Langas, patarimai, žurnalas, dialogai ir istorija išversti. Pakeitus kalbą langas paleidžiamas iš naujo; nustatymai išsaugomi
- Kalbos: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Pirmą kartą paleidus naudojama Windows kalba (jei ji tarp išverstų), kitaip anglų
- Failas portabilizer.log vis dar rašomas rusų kalba, tad lengviau išsiaiškinti klaidas

## v9.0

- Bibliotekų diegti nereikia: programa mato, kurių reikia žaidimui ar programai, ir siūlo jas padėti šalia exe (failai įmontuoti į Portabilizer)
- DirectX: 2010 m. birželio ir senesni 2005-2009 m. leidimai (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) seniems žaidimams
- Visual C++ 2010, 2012, 2013 ir 2015-2022, OpenAL (kartu su wrap_oal.dll)
- Cab rinkiniai, kurių programa pati neperskaito, nebeaplenkiami: išskleidimą atlieka expand.exe (Windows)
- Bibliotekų rinkinys sudaromas scenarijumi tools/collect_redist.bat

## v8.9

- Režimas R: įprastas exe nebekopijuojamas, o perkeliamas į aplanką App. Viename diske tai vyksta akimirksniu ir nereikia papildomos vietos (anksčiau darbo metu reikėjo dvigubai daugiau vietos)
- Archyvams ir diegimo programoms režimui R vis dar reikia vietos: jie pirmiausia išskleidžiami ir tik tada ištrinamas šaltinis. Išskleisti galima į kitą diską naudojant lauką "Kur"
- Režimo R patarimas ir patvirtinimo langas atnaujinti
- Pikselių rašiklio piktogramos (mėlynos įprastai versijai, raudonos R) su tema "Klasikinė (sistemos)"; kitos temos išlaiko lygias piktogramas

## v8.8

- Naujinimų tikrinimas: programa pati tikrina GitHub Releases ir praneša, kai išleidžiama nauja versija (galima išjungti žymimuoju langeliu skirtuke "Versijos")
- Geresnis darbas su Portabilizer Launcher: versijos sąrašu, aprašas "kas naujo", diegimas vienu spustelėjimu

## v8.7

- Temos: šviesi, tamsi, raudonos temos režimui R, savo spalvos pasirinkimas
- Automatinė įdiegto 7-Zip paieška
- DirectX bibliotekos pačioje programoje (jei žaidimui jų trūksta, pasirodo dialogas)
- Paleidimas be UAC užklausos programoms, kurios prašo administratoriaus teisių
- Pašalintas pasikartojantis atminties patarimas
