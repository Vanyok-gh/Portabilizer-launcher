# Noutăți în Portabilizer

## v11.9

- Textele noi ale programului sunt traduse în toate limbile interfeței
- Fereastra Qt: etichetele, butoanele și dialogurile rămase în rusă sunt acum traduse

## v11.8

- Fereastra Qt: Modul R (radical) funcționează acum direct în fereastra nouă, fără a mai deschide fereastra veche. Versiunea se comută în fila "Versiuni", fereastra devine roșie și se cere confirmare înainte de ștergerea sursei. Mai multe foldere sau discuri se introduc în câmpul "Fișier sau folder", separate prin " | " (în Modul R butonul "Folder..." adaugă un folder la listă). Comanda rapidă "Portabilizer (R)" deschide fereastra Qt direct în Modul R
- Fereastra Qt: fundalul "Valuri" (valuri domoale ca la economizoarele de ecran ale consolelor, fără început sau sfârșit; este implicit și poate fi schimbat cu pete de culoare). Butonul "Mod complet" s-a mutat din colțul ferestrei în fila "Aspect" și se numește acum "Versiunea veche"
- Fereastra Qt: fundal animat. Un buton "Adaugă imagine animată" (GIF, WebP, APNG); opțional, sfârșitul clipului se topește lin în început, astfel încât să nu se vadă îmbinarea. Clipul se încarcă în memorie cu o limită de circa 256 MB
- Comanda rapidă: pictogramele de pe desktop se reîmprospătează după crearea ei, iar dacă nu a putut fi creată, motivul se scrie în jurnal
- Jocuri X-Ray de la GOG: limba jocului (voci și texte) se mută din `languages` în `localization`, așa cum face programul de instalare. Fără aceasta, jocul se bloca la intro cu ecran negru
- La sfârșitul lucrului, jurnalul arată cât a durat fiecare etapă
- Scanare antivirus mai rapidă: arhiva în sine nu se scanează (ce se despachetează din ea este scanat înainte de a fi rulat ceva din ea), iar un `Extracted_archive` deja scanat nu mai este scanat din nou la final
- Jocuri X-Ray dintr-un program de instalare GOG: jocul se închidea imediat după pornire deoarece `fsgame.ltx` nu are căi pentru salvări și jurnale (le adaugă programul de instalare). Portabilizer le adaugă acum singur, fișierul anterior se păstrează ca `fsgame.ltx.orig`. Pentru un folder deja construit, rulați modul "Doar Launch.bat"
- Conectarea unui antivirus extern (MalwareTrace și altele) prin protocolul 1-10, descris în `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer îi trimite fișiere (`--check <path> --json`), continuă la "curat", face pauză la "suspect" (deschideți antivirusul / continuați pe propriul risc / opriți) și se oprește la o amenințare. Dacă nu există antivirus sau acesta nu răspunde conform protocolului, scanarea cu Microsoft Defender funcționează ca înainte

## v11.7

- Arhiva de lansare conține acum un folder `source` cu codul sursă: dacă calculatorul blochează `Portabilizer.exe`, `Portabilizer.bat` rulează singur programul prin Python (înainte spunea că lipsește `portabilizer_v8.py`)
- Fereastra Qt: după schimbarea limbii repornește în Qt (înainte se deschidea fereastra veche); lista de limbi se poate citi cu orice temă
- Casetă nouă "X-Ray: înlocuiește fsgame.ltx cu cel standard" (în ambele ferestre, comutatorul `--force-fsgame`): o soluție de rezervă dacă jocul nu pornește din cauza căilor din fsgame.ltx, care diferă între distribuții. Fișierul anterior se salvează ca fsgame.ltx.orig, folderul de date se creează în App\\_appdata_
- Fereastra Qt: au fost adăugate filele "Diagnostic", "Versiuni" (verificarea actualizărilor), "Imagine ISO" și "Limbă". Limba se aplică acum și în fereastra nouă. Modul R și "Mai multe discuri" se deschid cu butonul "Mod complet"
- Jocuri X-Ray: dacă folderul de date din `fsgame.ltx` (`$app_data_root$`: salvări, jurnale, setări) nu există, Portabilizer îl creează. Fără el, jocul se închidea imediat după pornire cu eroarea `assertion failed: path_exist($app_data_root$)`. Pentru un folder deja construit, rulați modul "Doar Launch.bat"
- Fereastra Qt: aceleași setări ca în fereastra completă. "Aspect": teme (inclusiv ale dumneavoastră și cele roșii pentru R), "Culoare personalizată", dimensiunea interfeței, transparența ferestrei, potrivirea culorilor cu imaginea. "Convertor": modul de pornire (UAC) și casete (TGA în PNG, dezactivarea optimizărilor pe tot ecranul, eliminarea elementelor de prisos, compresie NTFS). Textele noi sunt deocamdată doar în rusă
- Portabilizer.exe deschide acum fereastra Qt nouă (PySide6 este inclus în exe). Butonul "Mod complet" deschide fereastra veche cu toate filele, de unde "Aspect" -> "Fereastră nouă (Qt)" vă aduce înapoi. Fereastra veche se deschide direct cu comutatorul `--classic`; versiunea R se deschide în fereastra veche. Dacă Qt nu pornește, se deschide fereastra veche
- Fereastra Qt nouă: fila "Istoric" (reîncercare, rulare, comandă rapidă, ștergerea copiei și a sursei)
- Imaginea de fundal din fereastra veche umple acum toată fereastra pe lățime și înălțime (decupată la margini, ajustată la redimensionare), în loc să stea mică pe alb
- Fereastră Qt nouă de probă (`Portabilizer-qt.bat`, necesită PySide6): filele "Convertor" și "Aspect", elemente translucide, propria imagine sau un fundal în mișcare. Fereastra veche rămâne cea principală, cea nouă nu este încă inclusă în `Portabilizer.exe`
- "Culoare personalizată": fundalul ferestrei ia cu adevărat culoarea aleasă, fundalul neutru nu mai bate în roșu
- "Aspect" în fereastra veche: dimensiunea interfeței, transparența ferestrei, imagine de fundal cu potrivirea culorilor
- Textele noi sunt deocamdată doar în rusă
- Programe de instalare GOG în care jocul se află în `-1.bin`, `-2.bin` (volume RAR): în modurile "Auto" și "Doar extragere" Portabilizer le despachetează singur, fără a rula programul de instalare și fără drepturi de administrator
- Scanare antivirus cu Microsoft Defender: înainte de începerea lucrului se scanează fișierul sursă (cu volume și `.bin`) sau folderul, iar după despachetare se scanează rezultatul. Un program de instalare imbricat este scanat înainte de a fi rulat
- La o amenințare puteți șterge fișierele, le puteți pune în carantină (decide Defender) sau puteți continua totuși, cu o a doua confirmare. Dacă scanarea eșuează, aceasta nu contează drept "curat": programul întreabă dacă să continue
- În linia de comandă: `--on-threat=stop|delete|quarantine|continue` (implicit `stop`, `continue` necesită `--yes`) și `--unscanned-ok`
- Textele noi sunt deocamdată doar în rusă

## v11.6

- Jocuri X-Ray 1.5: comenzile implicite se scriu în `_appdata_\user.ltx` în timpul construirii, astfel că tastele funcționează imediat, fără a intra în setări și a apăsa "Implicit". Comenzile pe care le-ați configurat deja nu se modifică
- Mici corecturi și modificări tehnice

## v11.5

- Repack-uri Inno Setup / ISDone: dacă ISDone afișa o fereastră de eroare (de exemplu, `Runtime error 202`), dar codul de ieșire rămânea zero, despachetarea era considerată reușită: programul reținea configurația în `archives.cfg` și ștergea folderul de lucru. Acum o astfel de rulare este considerată eșuată, iar folderul de lucru `ISDone_work` se păstrează pentru analiză
- Dacă Windows nu permite rularea despachetatorului construit (WinError 5, "Access is denied"), jurnalul arată acum o explicație clară în locul unei erori criptice: pe calculatoarele cu o politică ce interzice rularea programelor noi și modificate, despachetarea unui repack ISDone este imposibilă. Folderul portabil trebuie creat pe alt calculator și mutat

## v11.4

- Jocurile Unreal Engine într-un build Development (exe în `Binaries\Win64` fără `-Shipping` în nume) sunt acum recunoscute la fel ca Shipping: `Launch.bat` rulează direct exe-ul proiectului, nu lansatorul din rădăcină care cere instalarea DirectX și Visual C++ în sistem (o fundătură pe un calculator fără drepturi de administrator)
- Dacă sursa este un folder de proiect Unreal și lângă el se află un folder `Engine`, Portabilizer le ia pe amândouă: folderul proiectului (cu numele original) și `Engine` apar în `App`. Dacă lângă el nu există `Engine`, apare un avertisment în jurnal și în raport: fără el jocul se închide imediat după pornire, așa că alegeți rădăcina build-ului (folderul care conține atât `Engine`, cât și folderul proiectului) sau o arhivă a acesteia

## v11.3

- Parola arhivelor din repack-urile Inno Setup / ISDone se găsește automat: dacă lângă programul de instalare există arhive externe (`.bin`) și lipsește `archives.cfg`, Portabilizer extrage scriptul de instalare din programul de instalare cu `innounp`, găsește parola în el și scrie `archives.cfg` lângă programul de instalare. Variantele de rezervă ale parolei găsite se scriu în jurnal. Despachetarea continuă apoi singură
- Despachetarea repack-urilor nu mai eșuează din cauza memoriei: setarea srep `Memory` din `cls.ini` nu este redusă (la 50% despachetarea eșua cu eroarea "broken compressed data")
- Un folder gata făcut cu un program sau joc, fără program de instalare, poate fi folosit ca sursă: este copiat în `App` cu bară de progres și posibilitate de anulare, exe-ul principal se găsește ca de obicei (puteți indica unul propriu, inclusiv cu calea completă din interiorul folderului). Un folder cu program de instalare se procesează ca înainte
- A fost adăugat un buton "Alege folderul..." lângă "Mai multe discuri...": folderul se alege pentru portare, în loc să fie deschis ca arhivă
- Jocuri pe motorul X-Ray 1.6 (cu `xrRender_R4.dll`): dacă nu există încă fișierul de setări al jocului `_appdata_\user.ltx`, se creează unul cu randatorul DirectX 11. Vechiul randator DirectX 9 nu reușește să compileze shaderele pe unele plăci video (verificat pe Intel UHD 630 integrat), iar jocul se închide cu o eroare a plăcii video. Un `user.ltx` existent nu se modifică; pentru o placă fără DirectX 10/11 este suficient să puneți în el `renderer renderer_r1`
- Textul ferestrelor de eroare ale motorului de despachetare poate fi citit din nou în jurnal: literele chirilice nu se mai transformă în semne de întrebare

## v11.2

- Configurația de arhivare care a funcționat (`arc.ini`) este reținută în `archives.cfg`: data viitoare se încearcă prima și nu mai există încercări eșuate inutile cu ferestre de eroare
- Ferestrele de eroare ale motorului de despachetare sunt citite și închise automat, iar textul lor ajunge în jurnalul programului; la un mesaj despre o metodă de compresie neacceptată, programul trece singur la următoarea configurație
- Build-ul de lansare include acum în exe încă un instrument ajutător de despachetare (`innounp.exe`), la fel cum erau incluse înainte `innoextract.exe` și 7-Zip

## v11.1

- Dacă un joc pe un motor vechi nu are fișierul `fsgame.ltx` (scriptul de instalare îl creează la instalare, așa că lipsește în forma despachetată), Portabilizer creează unul standard în rădăcina jocului. Fără el, astfel de jocuri se blocau la pornire cu `Cannot open file "fsgame.ltx"`. Salvările și jurnalele ajung apoi în `App\_appdata_`, adică în interiorul folderului portabil. Setul a fost testat pe un singur joc; dacă aveți fișierul autentic, puneți-l în locul celui creat
- Alegere mai inteligentă a exe-ului principal într-un folder cu o duzină de fișiere: are prioritate un exe al cărui nume corespunde numelui programului; dacă există copii pe 32 și pe 64 de biți, se ia cea pe 64 de biți; editoarele, configuratoarele și serverele trec la coada listei. Vi se cere să alegeți doar când candidații sunt cu adevărat egali
- Folderele `redist`, `prereq`, `directx` și similare sunt tratate ca foldere de serviciu: programele de instalare din ele (de exemplu, `D3D11Install.exe` în versiunile Steam) nu sunt luate drept joc și sunt trecute în raportul componentelor de sistem
- Utilitarele de test (`testapp`) și fișierele exe din folderele `dedicated`, `server`, `editor` trec la coada listei: la jocurile cu mai multe fișiere exe în `bin`, cel principal este ales fără întrebări suplimentare
- Verificarea părților programului de instalare Inno (`name-1.bin`, `name-2.bin`…): părțile lipsă, goale și descărcate parțial sunt numite în jurnal înainte de începerea despachetării
- Dacă în `App` se găsesc programe de instalare pentru componente de sistem (Visual C++, PhysX, DirectX, OpenAL, .NET), lângă rezultat se creează `Install_redist.bat`: le instalează silențios, unul câte unul (o singură dată, ca administrator, pe calculatorul cu jocul)

## v11.0

- Panoul de recomandări nu mai tace după un eșec: există sfaturi pentru cazurile "programul de instalare nu a fost găsit pe discuri" și "instalarea a eșuat", iar dacă nu există un sfat pregătit, panoul spune acest lucru și trimite la jurnal
- După portare, programul vă spune dacă în `App` există programe de instalare pentru componente de sistem (PhysX, Visual C++, DirectX, .NET): trebuie instalate o dată pe calculatorul pe care veți juca, iar aceasta necesită drepturi de administrator
- O arhivă care nu conține nici program, nici program de instalare, ci doar imagini de disc (`.iso`), este acum tratată ca un set de discuri de joc: imaginile se despachetează în ordinea numerelor și se caută în ele un program de instalare. Înainte, o astfel de arhivă se termina cu eroarea "Exe-ul principal nu a fost găsit"
- Caseta "Dezactivează optimizările pe tot ecranul (jocuri vechi)" (`--nofso` în linia de comandă): cu ea, jocurile vechi pe Windows 10/11 nu se mai înnegresc și nu mai pâlpâie. `Launch.bat` setează stratul de compatibilitate pentru joc doar pe durata rulării, registrul nu se modifică și nu sunt necesare drepturi de administrator. Dacă exe-ul folosește DirectDraw sau Direct3D 8, în jurnal și recomandări apare un sfat de a o activa
- InstallShield: subfolderul pentru grupuri precum `Common<Name>` se deduce acum din structura cabinetelor (un folder gol de nivel superior cu acel nume), nu doar pentru două grupuri cunoscute. Scriptul `setup.inx` este criptat, deci aceasta este o presupunere: programul o notează în jurnal. Cele cunoscute, `CommonBundles` și `CommonSettings`, funcționează ca înainte
- 110 fraze noi au fost traduse în toate limbile programului (sfaturi la eșec, raportul de după portare, caseta de compatibilitate, modul "Mai multe discuri", compresia NTFS și altele). Înainte erau afișate în rusă
- Fișierele `.pyc` și folderele `__pycache__` au fost eliminate din depozit și a fost adăugat `.gitignore`: memoria cache Python nu mai ajunge în commit-uri
- Rândurile de setări din fila "Convertor" (mod, pornire, casete) trec pe un rând nou dacă fereastra este îngustă: înainte, unele casete erau tăiate și nu se vedeau

## v10.9

- Modificări tehnice

## v10.8

- Fișierele de rezervă `Portabilizer.bat` și `Portabilizer (R).bat` au devenit mai inteligente. Ele rulează `Portabilizer.exe`, iar dacă calculatorul îl blochează (`Access is denied` pe calculatoarele de la școală și de la serviciu), anunță acest lucru și deschid singure Portabilizer prin Python. Este nevoie de Python instalat cu Tkinter și de `portabilizer_v8.py` lângă ele, în subfolderul `source`, în `..\source` sau cu un nivel mai sus (lansatorul pune singur sursele în `source`)
- `build.bat` și procesul de lansare iau aceste fișiere bat din `assets\bat`, astfel că `dist` și arhiva conțin fișiere identice
- A fost corectată versiunea din program: lansarea 10.7 fusese construită cu numărul 10.6

## v10.7

- Modificări tehnice

## v10.6

- Modificări tehnice

## v10.5

- Eroarea 7-Zip "Cannot create symbolic link" (arhive din macOS/Linux) nu mai oprește despachetarea dacă este singura cauză a eșecului: Windows fără drepturi de administrator nu creează astfel de legături, dar celelalte fișiere se despachetează și este suficient
- Pornire de rezervă: `Portabilizer.bat` și `Portabilizer (R).bat` se află acum lângă `Portabilizer.exe`. Pe unele calculatoare cu restricții (de exemplu, de la serviciu) exe-ul nu se deschide la dublu clic, dar se deschide prin bat

## v10.4

- Tip nou de program de instalare: disc InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Fișierele se citesc direct din cabinete, fără a rula programul de instalare și fără drepturi de administrator; MD5 se verifică pentru fiecare fișier. De pe disc se ia doar jocul (fără DirectX, Adobe Reader, TeamSpeak și alte limbi), iar programele de instalare precum PhysX se pun în `App\_redist` și se instalează o dată pe calculatorul de joc

## v10.3

- Jocuri pe disc și tipuri noi de programe de instalare: un joc pe mai multe discuri într-o singură sarcină, cu butonul "Mai multe discuri..." de lângă câmpul "Fișier". Adăugați pe rând foldere, arhive (zip, 7z, rar) și imagini iso, ordinea nu contează. Discurile sunt așezate într-un folder de lucru sub nume latine (Disc1, Disc2...), ceea ce elimină eroarea 1311 cauzată de literele chirilice din căi. Folderele sursă nu se modifică (copia de lucru se face cu legături fixe). Programul de instalare cu tabelul de discuri se găsește automat, fișierele .cab de pe al doilea disc se atașează automat; copia de lucru se șterge după o construire reușită
- Pentru fiecare disc se construiește o imagine `Discs\<label>.iso`, etichetele de volum (TRAOD1, TRAOD2) se iau din programul de instalare, nu din numele folderelor
- Un disc de joc fără etichetă de volum în msi este recunoscut după Setup.exe/AutoRun.exe de lângă msi; msi-ul de disc se caută înaintea unui program de instalare obișnuit. Un singur folder (disc de joc) în câmpul "Fișier" se tratează la fel ca un singur disc
- Fișierele de setări pe care programul de instalare le scrie cu comenzi INI (tabelul IniFile) se creează în timpul conversiei discului. Pentru un joc acesta este `Locale.ini`: fără el, jocul se închidea cu eroarea `Failed to load 'Locale.ini'`. Cheia de registru pentru `Registry\keys.txt` se ia din `SOFTWARE\...`, nu din asocierile de fișiere
- Tip nou: program de instalare Relic (gameInst.exe + Data\Install.lua). Jocul se așază direct din Data după lista programului de instalare (fișiere și .zip), fără o copie de 8 GB a discului și fără a rula gameInst.exe; MD5 se verifică pentru fiecare fișier. Se scrie registrul (HKCU) și se adaugă runtime-ul VC++ 2005 SP1. Funcționează și pentru un disc aflat într-o arhivă: fișierele se mută (după verificarea MD5), spațiul liber necesar este aproximativ cât dimensiunea jocului. Cheia de produs nu este inclusă în imagine; dacă jocul cere activare online pe servere Relic care nu mai există, conținutul poate rămâne blocat
- DirectX și Visual C++: Visual C++ 2005 și 2008 (side-by-side): programul citește manifestul exe-ului, află ce versiune Microsoft.VC80/VC90 CRT sau OpenMP este necesară și, dacă nu există în sistem (WinSxS), pune lângă joc un set potrivit din folderul dx. Nu sunt necesare drepturi de administrator. Dacă versiunea cerută nu este disponibilă, jurnalul și notele spun care este. Incluse: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) și OpenMP pentru ele
- Module noi pzp_lzx.py și pzp_cab.py: citirea fișierelor cab cu compresie LZX (pachete vcredist, msi, exe) în Python pur. tools/collect_sxs.py adună seturi din vcredist_*.exe, msi, module de îmbinare și zip în folderul dx: pentru a adăuga altă versiune, dați-i vcredist-ul necesar
- Bibliotecile DirectX/VC++ lipsă se caută nu doar în exe, ci și în fișierele dll de lângă el (într-un joc, `d3dx9_30.dll` este necesar pentru dll-ul motorului). DX_fix.bat ține cont de arhitectura jocului (x86/x64) și pune doar bibliotecile lipsă (înainte lua mereu x64 și copia toate cele 101 fișiere, ceea ce strica jocurile pe 32 de biți)
- Folderul dx se caută și lângă Portabilizer.exe, nu doar în interiorul exe-ului; build.bat avertizează dacă dx nu este găsit
- Modul R și dimensiunea rezultatului: Modul R funcționează cu foldere și mai multe discuri. După un succes verificat se șterg folderele și fișierele sursă (toate volumele, în cazul arhivelor) și copiile temporare. Rădăcina unui disc și folderele utilizatorului (Downloads, Desktop, Documents) nu se șterg niciodată. În Modul R un disc Relic nu se copiază, ci se mută în App. Descrierea din fila "Versiuni" și indicația din fereastra de confirmare au fost actualizate
- Două casete opționale în fila principală (dezactivate implicit, alegerea se reține). "Elimină surplusul": scoate din App programele de instalare VC++/DirectX/.NET, programele de dezinstalare, fișierele msi de serviciu și fișierele Readme în alte limbi (engleza rămâne), datele jocului nu sunt atinse. "Comprimă folderul cu NTFS": compact /c, transparent pentru joc, fără drepturi de administrator; se omite pe altceva decât NTFS
- Altele: capturi de ecran din joc: caseta "Capturi din joc: TGA în PNG după ieșire" (dezactivată implicit). Conversia rulează doar după ce ieșiți din joc, doar pentru capturile acestui joc, originalele se păstrează, cu o limită de 60 de secunde. Se dezactivează ștergând `Screenshots_PNG.txt` de lângă Launch.bat
- build.bat: dacă Python nu este găsit și folderul python_installer (sau tools, sau lângă build.bat) conține un program de instalare python-*.exe, construirea propune instalarea lui pentru utilizatorul curent, fără drepturi de administrator. Portabilizer.exe gata făcut nu are nevoie de Python. Programul de instalare în sine nu face parte din depozit

## v10.2

- Jocuri pe disc: ca exe principal se alege build-ul corectat al jocului (TRAOD_P4.exe) în loc de `Launcher.exe`: fără drepturi de administrator, lansatorul se închide în tăcere, iar Launch.bat "nu făcea nimic"
- Imaginea de disc `Discs\<label>.iso` se creează acum și când jocul era într-o arhivă (înainte era omisă, deoarece folderul programului de instalare se afla în folderul de ieșire)

## v10.1

- Programe de instalare pe mai multe discuri: fișierele `.cab` lipsă (conform tabelului Media, de exemplu `Release.cab` și `Common.cab` de pe discul 2) se caută alături, în folderele vecine și în arhivă și se atașează automat la programul de instalare; dacă un fișier lipsește, jurnalul spune limpede care este necesar și pe ce disc se află
- Un ZIP/o arhivă cu mai multe foldere de disc (`диск 1`, `диск 2`) se procesează ca o singură sarcină: programul de instalare dintr-o arhivă cu un joc pe disc nu mai este înlocuit de `Launcher.exe` de pe disc

## v10.0

- Conversia jocurilor pe disc. Dacă ați ales programul de instalare `.msi` al unui joc vechi de pe disc, Portabilizer face acum singur următoarele:
- citește tabelele lui (etichetele de disc `TRAOD1`/`TRAOD2`, intrările de registru, folderele "de pe disc");
- mută fișierele "de pe disc" (de exemplu, `Data\Audio`) în folderul jocului fără a le copia (nu se irosește spațiu);
- creează `Registry\<game>.reg` cu setările pe care le scria programul de instalare (în registrul utilizatorului, fără drepturi de administrator) și `keys.txt`, ca setările jocului să se păstreze;
- construiește o imagine a primului disc `Discs\<label>.iso` din folderul cu programul de instalare (dacă are `Data`); Launch.bat o montează înainte de pornire și o demontează după aceea;
- aplică exe-ului corecturi de compatibilitate verificate (deocamdată: video VMR9 implicit pentru un motor vechi, fără de care jocul se blochează la intro pe Windows 10/11); originalul se salvează ca `.bak`
- Dacă nu există program de instalare (un folder de joc gata făcut), jurnalul arată indicii despre exe: ce chei de registru citește și dacă verifică prezența unui disc
- Corectat: `{ROOT}` din `.reg` era înlocuit cu bare oblice inverse simple (`.reg` necesită duble); setările salvate se încarcă acum înaintea fișierelor `.reg` principale, astfel că căile rămân corecte după mutarea folderului
- Note despre conversia discurilor: `docs/AoD_notes.md`

## v9.4

- Jocuri vechi pe disc: folderul de lucru la pornire. Dacă exe-ul este în `bin` și lângă `bin` există `data`, Launch.bat rulează jocul din rădăcina instalării (altfel nu își găsește datele și se blochează la încărcare)
- Un folder `Discs` lângă Launch.bat: imaginile `*.iso` din el se montează înainte de pornire și se demontează după închiderea programului (ca "Montare" în Explorer, fără drepturi de administrator)
- Un folder `Registry` lângă Launch.bat: fișierele `*.reg` se încarcă în registrul utilizatorului înainte de pornire (`{ROOT}` din ele se înlocuiește cu calea folderului portabil); cheile din `Registry\keys.txt` se salvează în `Registry\saved` după ieșire și se încarcă data următoare
- Pentru aceasta se creează `Portable.ps1`; fără folderele `Discs` și `Registry`, Launch.bat funcționează ca înainte

## v9.3.5

- Exe principal: programele auxiliare de serviciu InstallShield (_ISDel.exe și altele asemenea) nu mai sunt alese drept program

## v9.3.4

- MSI: înainte de despachetare se verifică ce fișiere necomprimate lipsesc lângă msi (de exemplu, nu toate fișierele de pe al doilea disc). Aceste fișiere sunt omise, restul se despachetează; lista fișierelor omise se scrie în jurnal

## v9.3.3

- MSI: fișierele componentei DirectX9 (folderul DirectX9 de pe disc) sunt omise la despachetare, cu ele msiexec eșua cu eroarea 1309

## v9.3.2

- Pachete MSI care au nevoie de motorul InstallScript (isscript.msi, necesită drepturi de administrator): extragerea fără instalare se reîncearcă acum pe o copie temporară a pachetului fără acțiunile InstallScript. msiexec.log rămâne în folderul rezultatului

## v9.3.1

- A fost corectată extragerea MSI fără instalare: msiexec primea un parametru TARGETDIR formatat greșit (cu spații în cale) și afișa ajutorul în loc să lucreze

## v9.3

- Filă nouă "Imagine ISO": construiește dintr-un folder cu fișierele discului o imagine ISO cu eticheta de volum necesară (de exemplu, TRAOD1). Pentru jocurile vechi care cer introducerea discului: imaginea se montează cu clic dreapta "Montare" (Windows 10 și 11), apare ca unitate DVD cu acea etichetă, iar jocul vede "discul"
- Imaginea se creează fără programe terțe (ISO 9660 și Joliet: nume lungi și Unicode, fișiere de până la 4 GB)
- Tradus în toate cele 34 de limbi

## v9.2

- Comandă rapidă pe desktop: după construire, Portabilizer întreabă dacă să creeze o comandă rapidă. Dublu clic pe ea rulează programul din folderul portabil
- Pictograma comenzii rapide se ia din programul însuși; dacă exe-ul nu are pictogramă, se folosește un .ico din apropiere sau pictograma din autorun.inf al discului
- Folderul rezultatului conține Create_Shortcut.bat: dacă folderul a fost mutat, rulați-l și comanda rapidă se creează din nou. Fila "Istoric" are un buton "Comandă rapidă pe desktop" pentru folderele deja construite
- Corectat: ferestrele "Deschidere"/"Salvare" din programele portabile nu mai afișează "Locația nu este disponibilă". Launch.bat creează acum în Data folderele Desktop, Downloads, Music, Pictures, Videos și Saved Games (înainte nu existau, iar Windows deschidea dialogul exact acolo). Pentru folderele deja construite, recreați Launch.bat cu modul "Doar Launch.bat" sau creați manual aceste foldere în Data
- Tradus în toate cele 34 de limbi

## v9.1

- Limba interfeței: o filă „Limbă” (cu un glob), ca în setările Windows: fiecare limbă este afișată cu numele ei, iar dedesubt apare numele în limba interfeței. Fereastra, indiciile, jurnalul, dialogurile și istoricul sunt traduse. La schimbarea limbii fereastra se repornește; setările sunt păstrate
- Limbi: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- La prima pornire se folosește limba Windows (dacă se află printre cele traduse), altfel engleza
- Fișierul portabilizer.log se scrie în continuare în rusă, ceea ce ușurează depistarea erorilor

## v9.0

- Nu mai e nevoie să instalați biblioteci: programul vede de care are nevoie un joc sau o aplicație și propune să le pună lângă exe (fișierele sunt încorporate în Portabilizer)
- DirectX: versiunea June 2010 și versiunile mai vechi 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) pentru jocuri vechi
- Visual C++ 2010, 2012, 2013 și 2015-2022, OpenAL (împreună cu wrap_oal.dll)
- Seturile Cab pe care programul nu le poate citi singur nu mai sunt omise: extragerea o face expand.exe (Windows)
- Setul de biblioteci este construit cu scriptul tools/collect_redist.bat

## v8.9

- Mod R: un exe obișnuit nu mai este copiat, ci mutat în folderul App. Pe același disc este instantaneu și nu cere spațiu suplimentar (înainte era nevoie de dublul spațiului pe durata lucrului)
- Pentru arhive și programe de instalare, Mod R tot are nevoie de spațiu: acestea se extrag mai întâi, abia apoi sursa este ștearsă. Puteți extrage pe alt disc folosind câmpul „Destinație”
- Indiciul și fereastra de confirmare pentru Mod R au fost actualizate
- Pictograme cu stilou în stil pixel (albastre pentru versiunea obișnuită, roșii pentru R) cu tema „Clasică (de sistem)”; celelalte teme păstrează pictogramele fine

## v8.8

- Verificarea actualizărilor: programul verifică singur GitHub Releases și anunță când apare o versiune nouă (poate fi dezactivată din caseta de pe fila „Versiuni”)
- Funcționează mai bine cu Portabilizer Launcher: versiuni într-o listă, descriere „noutăți”, instalare dintr-un clic

## v8.7

- Teme: luminoasă, întunecată, teme roșii pentru Mod R, alegerea propriei culori
- Căutare automată a unui 7-Zip instalat
- Biblioteci DirectX în interiorul programului (apare un dialog dacă unui joc îi lipsesc)
- Pornire fără solicitarea UAC pentru programele care cer drepturi de administrator
- Eliminat un indiciu duplicat despre memorie
