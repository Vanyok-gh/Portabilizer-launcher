# Što je novo u Portabilizeru

## v11.9

- Novi tekstovi programa prevedeni su na sve jezike sučelja
- Qt prozor: natpisi, gumbi i dijalozi koji su ostajali na ruskom sada se prevode

## v11.8

- Qt prozor: način R (radikalni) sada radi izravno u novom prozoru, ne treba otvarati stari. Verzija se prebacuje na kartici „Verzije“, prozor postaje crven, a prije brisanja izvora traži se potvrda. Više mapa ili diskova unosi se u polje „Datoteka ili mapa“ odvojeno znakom " | " (u načinu R gumb „Mapa...“ dodaje mapu na popis). Prečac „Portabilizer (R)“ otvara Qt prozor izravno u načinu R
- Qt prozor: pozadina „Valovi“ (meki valovi poput konzolnih čuvara zaslona, bez početka i kraja; zadana je, može se prebaciti na mrlje u boji). Gumb „Puni način“ premješten je iz kuta prozora na karticu „Izgled“ i sada se zove „Stara verzija“
- Qt prozor: animirana pozadina. Gumb „Dodaj animiranu sliku“ (GIF, WebP, APNG); po želji se kraj isječka glatko pretapa u početak tako da se spoj ne vidi. Isječak se učitava u memoriju uz ograničenje od oko 256 MB
- Prečac: nakon njegove izrade osvježavaju se ikone na radnoj površini, a ako ga nije bilo moguće izraditi, razlog se zapisuje u zapisnik
- X-Ray igre s GOG: jezik igre (glasovi i tekstovi) postavlja se iz `languages` u `localization`, kao što to radi instalacijski program. Bez toga se igra rušila na uvodu s crnim zaslonom
- Na kraju rada zapisnik pokazuje koliko je trajala svaka faza
- Brža provjera virusa: sama arhiva se ne provjerava (provjerava se ono što se iz nje raspakira, prije nego što se išta iz toga pokrene), a već provjerena mapa `Extracted_archive` ne provjerava se ponovno na kraju
- X-Ray igre iz GOG instalacijskog programa: igra se zatvarala odmah nakon pokretanja jer `fsgame.ltx` nema putanje za spremljene pozicije i zapisnike (instalacijski program ih dodaje). Portabilizer ih sada sam dodaje, a prethodna datoteka čuva se kao `fsgame.ltx.orig`. Za već izrađenu mapu pokrenite način „Samo Launch.bat“
- Povezivanje vanjskog antivirusa (MalwareTrace i drugi) putem protokola 1-10, opisanog u `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer mu šalje datoteke (`--check <path> --json`), nastavlja ako je „čisto“, pauzira ako je „sumnjivo“ (otvori antivirus / nastavi na vlastitu odgovornost / zaustavi), a na prijetnju se zaustavlja. Ako antivirusa nema ili ne odgovara prema protokolu, provjera programom Microsoft Defender radi kao i prije

## v11.7

- Arhiva izdanja sada sadrži mapu `source` s izvornim kodom: ako računalo blokira `Portabilizer.exe`, `Portabilizer.bat` sam pokreće program putem Python (prije je javljao da nedostaje `portabilizer_v8.py`)
- Qt prozor: nakon promjene jezika ponovno se pokreće u Qt (prije se otvarao stari prozor); popis jezika čitljiv je uz bilo koju temu
- Novi potvrdni okvir „X-Ray: zamijeni fsgame.ltx standardnim“ (u oba prozora, prekidač `--force-fsgame`): rezervno rješenje ako se igra ne može pokrenuti zbog putanja u fsgame.ltx, koje se razlikuju među distribucijama. Prethodna datoteka sprema se kao fsgame.ltx.orig, a mapa s podacima izrađuje se u App\\_appdata_
- Qt prozor: dodane su kartice „Dijagnostika“, „Verzije“ (provjera ažuriranja), „ISO slika“ i „Jezik“. Jezik se sada primjenjuje i u novom prozoru. Način R i „Više diskova“ otvaraju se gumbom „Puni način“
- X-Ray igre: ako mapa s podacima iz `fsgame.ltx` (`$app_data_root$`: spremljene pozicije, zapisnici, postavke) ne postoji, Portabilizer je izrađuje. Bez nje se igra zatvarala odmah nakon pokretanja uz pogrešku `assertion failed: path_exist($app_data_root$)`. Za već izrađenu mapu pokrenite način „Samo Launch.bat“
- Qt prozor: iste postavke kao u punom prozoru. „Izgled“: teme (uključujući vaše i crvene za R), „Vlastita boja“, veličina sučelja, prozirnost prozora, usklađivanje boja sa slikom. „Pretvarač“: način pokretanja (UAC) i potvrdni okviri (TGA u PNG, isključivanje optimizacija cijelog zaslona, uklanjanje suvišnog, NTFS kompresija). Novi natpisi zasad su samo na ruskom
- Portabilizer.exe sada otvara novi Qt prozor (PySide6 je ugrađen u exe). Gumb „Puni način“ otvara stari prozor sa svim karticama, gdje vas „Izgled“ -> „Novi prozor (Qt)“ vraća natrag. Za izravno otvaranje starog prozora: prekidač `--classic`; R verzija otvara se u starom prozoru. Ako se Qt ne uspije pokrenuti, otvara se stari prozor
- Novi Qt prozor: kartica „Povijest“ (ponovi, pokreni, prečac, brisanje kopije i izvora)
- Pozadinska slika u starom prozoru sada ispunjava cijeli prozor po širini i visini (obrezuje se po rubovima i prilagođava pri promjeni veličine) umjesto da stoji mala na bijelom
- Probni novi Qt prozor (`Portabilizer-qt.bat`, zahtijeva PySide6): kartice „Pretvarač“ i „Izgled“, prozirni elementi, vlastita slika ili pokretna pozadina. Stari prozor ostaje glavni, a novi još nije uključen u `Portabilizer.exe`
- „Vlastita boja“: pozadina prozora doista poprima odabranu boju, a neutralna pozadina više nije crvenkasta
- „Izgled“ u starom prozoru: veličina sučelja, prozirnost prozora, pozadinska slika s usklađivanjem boja
- Novi natpisi zasad su samo na ruskom
- GOG instalacijski programi kod kojih je igra u `-1.bin`, `-2.bin` (RAR svesci): u načinima „Automatski“ i „Samo raspakiravanje“ Portabilizer ih sam raspakira, bez pokretanja instalacijskog programa i bez administratorskih prava
- Provjera virusa pomoću Microsoft Defender: prije početka rada provjerava se izvorna datoteka (sa svescima i `.bin`) ili mapa, a nakon raspakiravanja provjerava se rezultat. Ugniježđeni instalacijski program provjerava se prije pokretanja
- U slučaju prijetnje možete izbrisati datoteke, staviti ih u karantenu (o tome odlučuje Defender) ili ipak nastaviti uz drugu potvrdu. Ako provjera ne uspije, to se ne računa kao „čisto“: program pita želite li nastaviti
- U naredbenom retku: `--on-threat=stop|delete|quarantine|continue` (zadano `stop`, `continue` zahtijeva `--yes`) i `--unscanned-ok`
- Novi natpisi zasad su samo na ruskom

## v11.6

- X-Ray 1.5 igre: zadane kontrole zapisuju se u `_appdata_\user.ltx` tijekom izgradnje, tako da tipke rade odmah, bez ulaska u postavke i klika na „Zadano“. Kontrole koje ste već postavili ne mijenjaju se
- Manji tehnički popravci i izmjene

## v11.5

- Inno Setup / ISDone repackovi: ako je ISDone prikazao prozor s pogreškom (na primjer, `Runtime error 202`), a izlazni kod ostao nula, raspakiravanje se prije računalo kao uspješno: program je zapamtio konfiguraciju u `archives.cfg` i izbrisao radnu mapu. Sada se takvo pokretanje računa kao neuspjelo, a radna mapa `ISDone_work` zadržava se radi analize
- Ako Windows ne dopušta pokretanje izrađenog raspakirača (WinError 5, „Access is denied“), zapisnik sada prikazuje jasno objašnjenje umjesto nerazumljive pogreške: na računalima s pravilom koje zabranjuje pokretanje novih i izmijenjenih programa raspakiravanje ISDone repacka nije moguće. Prijenosnu mapu treba izraditi na drugom računalu i prenijeti

## v11.4

- Unreal Engine igre u Development verziji (exe u `Binaries\Win64` bez `-Shipping` u nazivu) sada se prepoznaju jednako kao Shipping: `Launch.bat` izravno pokreće exe projekta, a ne korijenski pokretač koji traži da se DirectX i Visual C++ instaliraju u sustav (slijepa ulica na računalu bez administratorskih prava)
- Ako je izvor mapa Unreal projekta, a pokraj nje se nalazi mapa `Engine`, Portabilizer uzima obje: mapa projekta (s izvornim nazivom) i `Engine` pojavljuju se u `App`. Ako pokraj nema `Engine`, u zapisniku i izvješću pojavljuje se upozorenje: bez nje se igra zatvara odmah nakon pokretanja, pa odaberite korijen izgradnje (mapu koja sadrži i `Engine` i mapu projekta) ili njegovu arhivu

## v11.3

- Lozinka za Inno Setup / ISDone repack arhive pronalazi se automatski: ako pokraj instalacijskog programa postoje vanjske arhive (`.bin`), a nema `archives.cfg`, Portabilizer pomoću `innounp` izdvaja instalacijsku skriptu iz instalacijskog programa, u njoj pronalazi lozinku i zapisuje `archives.cfg` pokraj instalacijskog programa. Pronađene rezervne inačice lozinke zapisuju se u zapisnik. Raspakiravanje se zatim nastavlja samo
- Raspakiravanje repackova više ne propada zbog memorije: srep postavka `Memory` u `cls.ini` ne snižava se (na 50% raspakiravanje je propadalo uz pogrešku „broken compressed data“)
- Kao izvor može se upotrijebiti gotova mapa s programom ili igrom, bez instalacijskog programa: kopira se u `App` uz traku napretka i mogućnost otkazivanja, a glavni exe pronalazi se kao i obično (možete navesti vlastiti, uključujući punu putanju unutar mape). Mapa s instalacijskim programom obrađuje se kao i prije
- Pokraj „Više diskova...“ dodan je gumb „Odaberi mapu...“: mapa se odabire za pretvaranje u prijenosni oblik, a ne otvara se kao arhiva
- Igre na X-Ray 1.6 (s `xrRender_R4.dll`): ako datoteka postavki igre `_appdata_\user.ltx` još ne postoji, izrađuje se s DirectX 11 rendererom. Stari DirectX 9 renderer ne uspijeva kompilirati shadere na nekim grafičkim karticama (provjereno na integriranoj Intel UHD 630), pa se igra zatvara uz pogrešku grafičke kartice. Postojeći `user.ltx` ne mijenja se; za karticu bez DirectX 10/11 samo u njemu postavite `renderer renderer_r1`
- Tekst iz prozora s pogreškama mehanizma za raspakiravanje ponovno je čitljiv u zapisniku: ćirilica se više ne pretvara u upitnike

## v11.2

- Konfiguracija arhive koja je uspjela (`arc.ini`) pamti se u `archives.cfg`: idući put isprobava se prva, pa više nema nepotrebnih neuspjelih pokušaja s prozorima pogrešaka
- Prozori s pogreškama mehanizma za raspakiravanje automatski se čitaju i zatvaraju, a njihov tekst ide u zapisnik programa; na poruku o nepodržanoj metodi kompresije program sam prelazi na sljedeću konfiguraciju
- Izgradnja izdanja sada u exe ugrađuje još jedan pomoćni alat za raspakiravanje (`innounp.exe`), kao što su se prije ugrađivali `innoextract.exe` i 7-Zip

## v11.1

- Ako igra na starom mehanizmu nema datoteku `fsgame.ltx` (skripta instalacijskog programa izrađuje je tijekom instalacije, pa je u raspakiranom obliku nema), Portabilizer izrađuje standardnu u korijenu igre. Bez nje su se takve igre rušile pri pokretanju uz `Cannot open file "fsgame.ltx"`. Spremljene pozicije i zapisnici tada idu u `App\_appdata_`, to jest unutar prijenosne mape. Skup je isproban na jednoj igri; ako imate pravu datoteku, stavite je umjesto izrađene
- Pametniji odabir glavnog exe u mapi s desetak datoteka: prednost ima exe čiji se naziv podudara s nazivom programa; ako postoje i 32-bitna i 64-bitna kopija, uzima se 64-bitna; uređivači, konfiguratori i poslužitelji idu na kraj reda. Od vas se traži da odaberete samo kada su kandidati doista ravnopravni
- Mape `redist`, `prereq`, `directx` i slične smatraju se pomoćnima: instalacijski programi u njima (na primjer, `D3D11Install.exe` u Steam verzijama) ne uzimaju se za igru i navode se u izvješću o komponentama sustava
- Probni alati (`testapp`) i exe datoteke iz mapa `dedicated`, `server`, `editor` idu na kraj reda: za igre s više exe datoteka u `bin` glavna se odabire bez dodatnih pitanja
- Provjera dijelova Inno instalacijskog programa (`name-1.bin`, `name-2.bin`…): nedostajući, prazni i djelomično preuzeti dijelovi navode se u zapisniku prije početka raspakiravanja
- Ako se unutar `App` pronađu instalacijski programi komponenti sustava (Visual C++, PhysX, DirectX, OpenAL, .NET), pokraj rezultata izrađuje se `Install_redist.bat`: on ih tiho instalira jedan po jedan (jednom, kao administrator, na računalu s igrom)

## v11.0

- Ploča s preporukama više ne šuti nakon neuspjeha: postoje savjeti za slučajeve „instalacijski program nije pronađen na diskovima“ i „instalacija nije uspjela“, a ako gotovog savjeta nema, ploča to kaže i upućuje na zapisnik
- Nakon pretvaranja u prijenosni oblik program vas obavještava postoje li unutar `App` instalacijski programi komponenti sustava (PhysX, Visual C++, DirectX, .NET): treba ih jednom instalirati na računalu na kojem ćete igrati, a za to su potrebna administratorska prava
- Arhiva koja ne sadrži ni program ni instalacijski program, nego samo slike diskova (`.iso`), sada se obrađuje kao komplet diskova igre: slike se raspakiravaju redom po brojevima i u njima se traži instalacijski program. Prije je takva arhiva završavala pogreškom „Glavni exe nije pronađen“
- Potvrdni okvir „Isključi optimizacije cijelog zaslona (stare igre)“ (`--nofso` u naredbenom retku): uz njega stare igre na Windows 10/11 više ne pocrne niti trepere. `Launch.bat` postavlja sloj kompatibilnosti za igru samo dok ona radi, registar se ne mijenja i nisu potrebna administratorska prava. Ako exe koristi DirectDraw ili Direct3D 8, u zapisniku i preporukama pojavljuje se savjet da ga uključite
- InstallShield: podmapa za grupe poput `Common<Name>` sada se izvodi iz strukture kabineta (prazna mapa najviše razine s tim nazivom), a ne samo za dvije poznate grupe. Skripta `setup.inx` je šifrirana, pa je ovo pretpostavka: program to bilježi u zapisniku. Poznate `CommonBundles` i `CommonSettings` rade kao i prije
- 110 novih fraza prevedeno je na sve jezike programa (savjeti pri neuspjehu, izvješće nakon pretvaranja, okvir za kompatibilnost, način „Više diskova“, NTFS kompresija i drugo). Prije su se prikazivale na ruskom
- Datoteke `.pyc` i mape `__pycache__` uklonjene su iz repozitorija i dodan je `.gitignore`: Python predmemorija više ne ulazi u commitove
- Redci postavki na kartici „Pretvarač“ (način, pokretanje, potvrdni okviri) prelaze u novi redak ako je prozor uzak: prije su neki okviri bili odrezani i nevidljivi

## v10.9

- Tehničke izmjene

## v10.8

- Rezervni `Portabilizer.bat` i `Portabilizer (R).bat` postali su pametniji. Oni pokreću `Portabilizer.exe`, a ako ga računalo blokira (`Access is denied` na školskim i poslovnim računalima), to javljaju i sami otvaraju Portabilizer putem Python. Za to je potreban Python s instaliranim Tkinter i `portabilizer_v8.py` pokraj njih, u podmapi `source`, u `..\source` ili jednu razinu više (pokretač sam stavlja izvorne datoteke u `source`)
- `build.bat` i postupak izdavanja uzimaju te bat datoteke iz `assets\bat`, tako da `dist` i arhiva sadrže istovjetne datoteke
- Ispravljena je verzija u programu: izdanje 10.7 izgrađeno je s brojem 10.6

## v10.7

- Tehničke izmjene

## v10.6

- Tehničke izmjene

## v10.5

- Pogreška 7-Zip „Cannot create symbolic link“ (arhive s macOS/Linux) više ne zaustavlja raspakiravanje ako je ona jedini uzrok neuspjeha: Windows bez administratorskih prava ne izrađuje takve poveznice, ali ostale se datoteke raspakiraju i to je dovoljno
- Rezervno pokretanje: `Portabilizer.bat` i `Portabilizer (R).bat` sada se nalaze pokraj `Portabilizer.exe`. Na nekim ograničenim računalima (na primjer, poslovnima) exe se ne otvara dvoklikom, ali se otvara putem bat datoteke

## v10.4

- Nova vrsta instalacijskog programa: InstallShield disk (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Datoteke se čitaju izravno iz kabineta, bez pokretanja instalacijskog programa i bez administratorskih prava; za svaku se datoteku provjerava MD5. S diska se uzima samo igra (bez DirectX, Adobe Reader, TeamSpeak i drugih jezika), a instalacijski programi poput PhysX stavljaju se u `App\_redist` i instaliraju jednom na računalu za igranje

## v10.3

- Igre na diskovima i nove vrste instalacijskih programa: igra na više diskova u jednom zadatku pomoću gumba „Više diskova...“ pokraj polja „Datoteka“. Dodajte mape, arhive (zip, 7z, rar) i iso slike jednu po jednu, redoslijed nije važan. Diskovi se raspoređuju u radnoj mapi pod latiničnim nazivima (Disc1, Disc2...), čime se uklanja pogreška 1311 koju uzrokuje ćirilica u putanjama. Izvorne mape ne mijenjaju se (radna kopija izrađuje se tvrdim vezama). Instalacijski program s tablicom diskova pronalazi se automatski, .cab datoteke drugog diska automatski se priključuju; radna kopija briše se nakon uspješne izgradnje
- Za svaki se disk izrađuje slika `Discs\<label>.iso`, a oznake jedinica (TRAOD1, TRAOD2) uzimaju se iz instalacijskog programa, a ne iz naziva mapa
- Disk igre bez oznake jedinice u msi prepoznaje se po Setup.exe/AutoRun.exe pokraj msi; msi s diska traži se prije običnog instalacijskog programa. Jedna mapa (disk igre) u polju „Datoteka“ obrađuje se jednako kao jedan disk
- Datoteke postavki koje instalacijski program zapisuje INI naredbama (tablica IniFile) izrađuju se tijekom pretvorbe diska. Za jednu igru to je `Locale.ini`: bez nje se igra zatvarala uz pogrešku `Failed to load 'Locale.ini'`. Ključ registra za `Registry\keys.txt` uzima se iz `SOFTWARE\...`, a ne iz povezivanja vrsta datoteka
- Nova vrsta: Relic instalacijski program (gameInst.exe + Data\Install.lua). Igra se raspoređuje izravno iz Data prema popisu instalacijskog programa (datoteke i .zip), bez kopije diska od 8 GB i bez pokretanja gameInst.exe; za svaku se datoteku provjerava MD5. Upisuje se registar (HKCU) i dodaje VC++ 2005 SP1 okruženje. Radi i za disk unutar arhive: datoteke se premještaju (nakon MD5 provjere), a potreban slobodan prostor približno je veličine igre. Ključ proizvoda nije uključen u sliku; ako igra zahtijeva mrežnu aktivaciju na Relic poslužiteljima kojih više nema, sadržaj može ostati zaključan
- DirectX i Visual C++: Visual C++ 2005 i 2008 (side-by-side): program čita manifest exe datoteke, utvrđuje koja je verzija Microsoft.VC80/VC90 CRT ili OpenMP potrebna i, ako je nema u sustavu (WinSxS), stavlja odgovarajući skup iz mape dx pokraj igre. Nisu potrebna administratorska prava. Ako tražena verzija nije dostupna, zapisnik i napomene kažu koja je. Ugrađeno: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) i OpenMP za njih
- Novi moduli pzp_lzx.py i pzp_cab.py: čitanje cab datoteka s LZX kompresijom (vcredist, msi, exe paketi) u čistom Python. tools/collect_sxs.py prikuplja skupove iz vcredist_*.exe, msi, merge modula i zip u mapu dx: za dodavanje još jedne verzije dajte mu potreban vcredist
- Nedostajuće DirectX/VC++ biblioteke traže se ne samo u exe nego i u dll datotekama pokraj njega (u jednoj igri `d3dx9_30.dll` treba dll datoteci mehanizma). DX_fix.bat uzima u obzir bitnost igre (x86/x64) i stavlja samo nedostajuće biblioteke (prije je uvijek uzimao x64 i kopirao svih 101 datoteka, što je kvarilo 32-bitne igre)
- Mapa dx traži se i pokraj Portabilizer.exe, a ne samo unutar exe; build.bat upozorava ako dx nije pronađen
- Način R i veličina rezultata: način R radi s mapama i više diskova. Nakon potvrđeno uspješnog rada brišu se izvorne mape i datoteke (svi svesci kod arhiva) i privremene kopije. Korijen diska i korisničke mape (Downloads, Desktop, Documents) nikada se ne brišu. U načinu R Relic disk ne kopira se nego premješta u App. Ažurirani su opis na kartici „Verzije“ i savjet u prozoru za potvrdu
- Dva neobavezna potvrdna okvira na glavnoj kartici (zadano isključena, izbor se pamti). „Ukloni suvišno“: uklanja iz App instalacijske programe za VC++/DirectX/.NET, programe za deinstalaciju, pomoćne msi datoteke i Readme datoteke na drugim jezicima (engleski ostaje), a podaci igre ne diraju se. „Komprimiraj mapu pomoću NTFS“: compact /c, neprimjetno za igru, nisu potrebna administratorska prava; preskače se ako nije NTFS
- Ostalo: snimke zaslona iz igre: potvrdni okvir „Snimke zaslona iz igre: TGA u PNG nakon izlaska“ (zadano isključen). Pretvorba se pokreće tek nakon izlaska iz igre, samo za snimke te igre, izvornici se čuvaju, uz ograničenje od 60 sekundi. Isključuje se brisanjem `Screenshots_PNG.txt` pokraj Launch.bat
- build.bat: ako Python nije pronađen, a mapa python_installer (ili tools, ili mjesto pokraj build.bat) sadrži instalacijski program python-*.exe, izgradnja nudi da ga instalira za trenutnog korisnika bez administratorskih prava. Gotovom Portabilizer.exe Python nije potreban. Sam instalacijski program nije dio repozitorija

## v10.2

- Igre na diskovima: kao glavni exe odabire se zakrpana verzija igre (TRAOD_P4.exe) umjesto `Launcher.exe`: bez administratorskih prava pokretač se tiho zatvara, pa Launch.bat „nije radio ništa“
- Slika diska `Discs\<label>.iso` sada se izrađuje i kada je igra bila unutar arhive (prije se preskakala jer je mapa instalacijskog programa bila unutar izlazne mape)

## v10.1

- Instalacijski programi na više diskova: nedostajuće `.cab` datoteke (prema tablici Media, na primjer `Release.cab` i `Common.cab` s diska 2) traže se pokraj, u susjednim mapama i unutar arhive te se automatski priključuju instalacijskom programu; ako datoteke nema, zapisnik jasno kaže koja je potrebna i na kojem je disku
- ZIP/arhiva s nekoliko mapa diskova (`диск 1`, `диск 2`) obrađuje se kao jedan zadatak: instalacijski program iz arhive s igrom na disku više se ne zamjenjuje datotekom `Launcher.exe` s diska

## v10.0

- Pretvorba igara na diskovima. Ako odaberete `.msi` instalacijski program stare igre s diska, Portabilizer sada sam radi sljedeće:
- čita njegove tablice (oznake diskova `TRAOD1`/`TRAOD2`, unose registra, mape „s diska“);
- premješta datoteke „s diska“ (na primjer, `Data\Audio`) u mapu igre bez kopiranja (prostor se ne troši uzalud);
- izrađuje `Registry\<game>.reg` s postavkama koje je instalacijski program zapisivao (u korisnički registar, bez administratorskih prava) i `keys.txt`, kako bi se postavke igre čuvale;
- izrađuje sliku prvog diska `Discs\<label>.iso` od mape s instalacijskim programom (ako sadrži `Data`); Launch.bat montira je prije pokretanja i demontira nakon toga;
- primjenjuje provjerene zakrpe za kompatibilnost na exe (trenutačno: VMR9 video kao zadani za jedan stari mehanizam, bez čega se igra ruši na uvodu na Windows 10/11); izvornik se sprema kao `.bak`
- Ako nema instalacijskog programa (gotova mapa igre), zapisnik prikazuje savjete o exe datoteci: koje ključeve registra čita i provjerava li disk
- Ispravljeno: `{ROOT}` u `.reg` zamjenjivao se jednostrukim obrnutim kosim crtama (`.reg` traži dvostruke); spremljene postavke sada se učitavaju prije glavnih `.reg` datoteka, pa putanje ostaju točne nakon premještanja mape
- Bilješke o pretvorbi diskova: `docs/AoD_notes.md`

## v9.4

- Stare igre na diskovima: radna mapa pri pokretanju. Ako je exe u `bin`, a pokraj `bin` postoji `data`, Launch.bat pokreće igru iz korijena instalacije (inače ne nalazi svoje podatke i ruši se pri učitavanju)
- Mapa `Discs` pokraj Launch.bat: `*.iso` slike iz nje montiraju se prije pokretanja i demontiraju nakon izlaska iz programa (kao „Mount“ u Explorer, bez administratorskih prava)
- Mapa `Registry` pokraj Launch.bat: `*.reg` datoteke učitavaju se u korisnički registar prije pokretanja (`{ROOT}` u njima zamjenjuje se putanjom do prijenosne mape); ključevi iz `Registry\keys.txt` spremaju se u `Registry\saved` nakon izlaska i učitavaju idući put
- Za to se izrađuje `Portable.ps1`; bez mapa `Discs` i `Registry` Launch.bat radi kao i prije

## v9.3.5

- Glavni exe: pomoćni InstallShield programi (_ISDel.exe i slični) više se ne odabiru kao program

## v9.3.4

- MSI: prije raspakiravanja provjerava se koje nekomprimirane datoteke nedostaju pokraj msi (na primjer, nisu sve datoteke drugog diska). Takve se datoteke preskaču, sve ostalo se raspakira; popis preskočenih datoteka zapisuje se u zapisnik

## v9.3.3

- MSI: datoteke komponente DirectX9 (mapa DirectX9 na disku) preskaču se pri raspakiravanju, bez njih je msiexec propadao uz pogrešku 1309

## v9.3.2

- MSI paketi kojima treba InstallScript mehanizam (isscript.msi, potrebna administratorska prava): izdvajanje bez instalacije sada se ponovno pokušava na privremenoj kopiji paketa bez InstallScript radnji. msiexec.log ostaje u mapi rezultata

## v9.3.1

- Ispravljeno izdvajanje MSI bez instalacije: msiexec je dobivao neispravno oblikovan parametar TARGETDIR (s razmacima u putanji) i prikazivao pomoć umjesto da radi

## v9.3

- Nova kartica „ISO slika“: od mape s datotekama diska izrađuje ISO sliku s potrebnom oznakom jedinice (na primjer, TRAOD1). Za stare igre koje traže da umetnete disk: slika se montira desnim klikom „Mount“ (Windows 10 i 11), pojavljuje se kao DVD pogon s tom oznakom i igra vidi „disk“
- Slika se izrađuje bez programa trećih strana (ISO 9660 i Joliet: dugi nazivi i Unicode, datoteke do 4 GB)
- Prevedeno na svih 34 jezika

## v9.2

- Prečac na radnoj površini: nakon izgradnje Portabilizer pita želite li izraditi prečac. Dvoklik na njega pokreće program iz prijenosne mape
- Ikona prečaca uzima se iz samog programa; ako exe nema ikonu, koristi se obližnji .ico ili ikona iz autorun.inf diska
- Mapa rezultata sadrži Create_Shortcut.bat: ako je mapa premještena, pokrenite ga i prečac će se ponovno izraditi. Kartica „Povijest“ ima gumb „Prečac na radnoj površini“ za već izrađene mape
- Ispravljeno: prozori „Otvori“/„Spremi“ u prijenosnim programima više ne prikazuju „Location is not available“. Launch.bat sada izrađuje mape Desktop, Downloads, Music, Pictures, Videos i Saved Games u Data (prije nisu postojale, a Windows je otvarao dijalog upravo tamo). Za već izrađene mape samo ponovno izradite Launch.bat načinom „Samo Launch.bat“ ili te mape ručno izradite u Data
- Prevedeno na svih 34 jezika

## v9.1

- Jezik sučelja: kartica "Jezik" (sa globusom), kao u postavkama Windowsa: svaki je jezik prikazan svojim imenom, a ispod njega je ime na jeziku sučelja. Prozor, savjeti, zapisnik, dijalozi i povijest su prevedeni. Pri promjeni jezika prozor se ponovno pokreće; postavke se čuvaju
- Jezici: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Pri prvom pokretanju koristi se jezik Windowsa (ako je među prevedenima), inače engleski
- Datoteka portabilizer.log i dalje se piše na ruskom, što olakšava razumijevanje pogrešaka

## v9.0

- Nije potrebno instalirati biblioteke: program vidi koje treba igra ili aplikacija i nudi da ih stavi pored exe (datoteke su ugrađene u Portabilizer)
- DirectX: lipanj 2010 i starija izdanja 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) za stare igre
- Visual C++ 2010, 2012, 2013 i 2015-2022, OpenAL (zajedno s wrap_oal.dll)
- Cab skupovi koje program ne može sam pročitati više se ne preskaču: raspakiravanje obavlja expand.exe (Windows)
- Skup biblioteka gradi se skriptom tools/collect_redist.bat

## v8.9

- Način R: običan exe više se ne kopira, nego premješta u mapu App. Na jednom disku to je trenutno i ne traži dodatan prostor (prije je tijekom rada trebalo dvostruko više prostora)
- Za arhive i instalacijske programe način R i dalje traži prostor: prvo se raspakiraju, a tek zatim se izvor briše. Možete raspakirati na drugi disk putem polja "Kamo"
- Savjet i prozor potvrde načina R su ažurirani
- Pikselne ikone olovke (plava za običnu verziju, crvena za R) uz temu "Klasična (sustavna)"; ostale teme zadržavaju glatke ikone

## v8.8

- Provjera ažuriranja: program sam provjerava GitHub Releases i javlja kad izađe nova verzija (može se isključiti potvrdnim okvirom na kartici "Verzije")
- Bolji rad s Portabilizer Launcherom: verzije kao popis, opis "što je novo", instalacija jednim klikom

## v8.7

- Teme: svijetla, tamna, crvene teme za način R, odabir vlastite boje
- Automatsko traženje instaliranog 7-Zipa
- DirectX biblioteke unutar programa (ako igri nedostaju, pojavljuje se dijalog)
- Pokretanje bez UAC upita za programe koji traže administratorska prava
- Uklonjen je dupli savjet o memoriji
