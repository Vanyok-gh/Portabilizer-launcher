# Nyheder i Portabilizer

## v11.9

- Nye programtekster er oversat til alle grænsefladesprog
- Qt-vinduet: etiketter, knapper og dialoger, der forblev på russisk, bliver nu oversat

## v11.8

- Qt-vinduet: Tilstand R (radikal) virker nu direkte i det nye vindue, det gamle behøver ikke at blive åbnet. Versionen skiftes på fanen "Versioner", vinduet bliver rødt, og der bedes om bekræftelse, før kilden slettes. Flere mapper eller diske indtastes i feltet "Fil eller mappe" adskilt af " | " (i Tilstand R føjer knappen "Mappe..." en mappe til listen). Genvejen "Portabilizer (R)" åbner Qt-vinduet direkte i Tilstand R
- Qt-vinduet: baggrunden "Bølger" (bløde bølger som konsolpauseskærme, uden begyndelse eller slutning; standard, kan skiftes til farveklatter). Knappen "Fuld tilstand" er flyttet fra vinduets hjørne til fanen "Udseende" og hedder nu "Gammel version"
- Qt-vinduet: animeret baggrund. En knap "Tilføj animeret billede" (GIF, WebP, APNG); man kan vælge, at slutningen af klippet glider blødt over i begyndelsen, så der ikke ses nogen samling. Klippet indlæses i hukommelsen med en grænse på cirka 256 MB
- Genvej: skrivebordsikonerne opdateres, efter at den er oprettet, og hvis den ikke kunne oprettes, skrives årsagen i loggen
- X-Ray-spil fra GOG: spillets sprog (tale og tekster) lægges fra `languages` over i `localization`, ligesom installationsprogrammet gør. Uden dette gik spillet ned ved introen med sort skærm
- Når arbejdet er færdigt, viser loggen, hvor lang tid hvert trin tog
- Hurtigere virusscanning: selve arkivet scannes ikke (det, der pakkes ud af det, scannes, før noget af det køres), og et allerede scannet `Extracted_archive` scannes ikke igen til sidst
- X-Ray-spil fra et GOG-installationsprogram: spillet lukkede lige efter start, fordi `fsgame.ltx` ikke har stier til gemte spil og logfiler (installationsprogrammet tilføjer dem). Portabilizer tilføjer dem nu selv, den tidligere fil gemmes som `fsgame.ltx.orig`. For en allerede bygget mappe skal du køre tilstanden "Kun Launch.bat"
- Tilslutning af et eksternt antivirus (MalwareTrace og andre) via protokol 1-10, beskrevet i `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer sender filer til det (`--check <path> --json`), fortsætter ved "ren", holder pause ved "mistænkelig" (åbn antivirusprogrammet / fortsæt på eget ansvar / stop) og stopper ved en trussel. Hvis der ikke er noget antivirus, eller det ikke svarer efter protokollen, virker scanningen med Microsoft Defender som før

## v11.7

- Udgivelsesarkivet indeholder nu en mappe `source` med kildekoden: hvis computeren blokerer `Portabilizer.exe`, kører `Portabilizer.bat` selv programmet gennem Python (før meldte den, at `portabilizer_v8.py` manglede)
- Qt-vinduet: efter sprogskift genstarter det i Qt (før åbnede det gamle vindue); sproglisten kan læses med alle temaer
- Nyt afkrydsningsfelt "X-Ray: erstat fsgame.ltx med standardfilen" (i begge vinduer, parameteren `--force-fsgame`): en nødløsning, hvis spillet ikke starter på grund af stierne i fsgame.ltx, som er forskellige fra distribution til distribution. Den tidligere fil gemmes som fsgame.ltx.orig, datamappen oprettes i App\\_appdata_
- Qt-vinduet: fanerne "Diagnostik", "Versioner" (opdateringstjek), "ISO-aftryk" og "Sprog" er tilføjet. Sproget gælder nu også i det nye vindue. Tilstand R og "Flere diske" åbnes med knappen "Fuld tilstand"
- X-Ray-spil: hvis datamappen fra `fsgame.ltx` (`$app_data_root$`: gemte spil, logfiler, indstillinger) ikke findes, opretter Portabilizer den. Uden den lukkede spillet lige efter start med fejlen `assertion failed: path_exist($app_data_root$)`. For en allerede bygget mappe skal du køre tilstanden "Kun Launch.bat"
- Qt-vinduet: de samme indstillinger som i det fulde vindue. "Udseende": temaer (herunder dine egne og røde til R), "Egen farve", grænsefladens størrelse, vinduets gennemsigtighed, farvetilpasning til billedet. "Konverter": starttilstand (UAC) og afkrydsningsfelter (TGA til PNG, deaktivering af fuldskærmsoptimeringer, fjernelse af overflødigt, NTFS-komprimering). De nye tekster findes foreløbig kun på russisk
- Portabilizer.exe åbner nu det nye Qt-vindue (PySide6 er bygget ind i exe-filen). Knappen "Fuld tilstand" åbner det gamle vindue med alle faner, hvor "Udseende" -> "Nyt vindue (Qt)" fører dig tilbage. Det gamle vindue åbnes direkte med parameteren `--classic`; R-versionen åbner i det gamle vindue. Hvis Qt ikke kan starte, åbnes det gamle vindue
- Nyt Qt-vindue: fanen "Historik" (prøv igen, kør, genvej, sletning af kopien og kilden)
- Baggrundsbilledet i det gamle vindue fylder nu hele vinduet i bredden og højden (beskæres i kanterne, tilpasses ved størrelsesændring) i stedet for at sidde lille på hvidt
- Nyt Qt-vindue på prøve (`Portabilizer-qt.bat`, kræver PySide6): fanerne "Konverter" og "Udseende", gennemskinnelige elementer, dit eget billede eller en bevægelig baggrund. Det gamle vindue er fortsat det primære, det nye er endnu ikke med i `Portabilizer.exe`
- "Egen farve": vinduets baggrund får nu virkelig den valgte farve, den neutrale baggrund er ikke længere rødlig
- "Udseende" i det gamle vindue: grænsefladens størrelse, vinduets gennemsigtighed, baggrundsbillede med farvetilpasning
- De nye tekster findes foreløbig kun på russisk
- GOG-installationsprogrammer, hvor spillet ligger i `-1.bin`, `-2.bin` (RAR-diskenheder): i tilstandene "Auto" og "Kun udpakning" pakker Portabilizer dem selv ud uden at køre installationsprogrammet og uden administratorrettigheder
- Virusscanning med Microsoft Defender: før arbejdet begynder, scannes kildefilen (med diskenheder og `.bin`) eller mappen, og efter udpakningen scannes resultatet. Et indlejret installationsprogram scannes, før det køres
- Ved en trussel kan du slette filerne, sætte dem i karantæne (Defender afgør det) eller fortsætte alligevel efter endnu en bekræftelse. Hvis scanningen mislykkes, regnes det ikke som "ren": programmet spørger, om der skal fortsættes
- På kommandolinjen: `--on-threat=stop|delete|quarantine|continue` (standard `stop`, `continue` kræver `--yes`) og `--unscanned-ok`
- De nye tekster findes foreløbig kun på russisk

## v11.6

- X-Ray 1.5-spil: standardstyringen skrives til `_appdata_\user.ltx` under bygningen, så tasterne virker med det samme, uden at gå ind i indstillingerne og klikke på "Standard". Styring, du allerede har konfigureret, ændres ikke
- Mindre tekniske rettelser og ændringer

## v11.5

- Inno Setup / ISDone-repacks: hvis ISDone viste et fejlvindue (for eksempel `Runtime error 202`), men afslutningskoden forblev nul, blev udpakningen tidligere regnet som vellykket: programmet huskede konfigurationen i `archives.cfg` og slettede arbejdsmappen. Nu regnes en sådan kørsel som mislykket, og arbejdsmappen `ISDone_work` beholdes til analyse
- Hvis Windows ikke tillader, at det byggede udpakningsprogram køres (WinError 5, "Access is denied"), viser loggen nu en klar forklaring i stedet for en kryptisk fejl: på computere med en politik, der forbyder kørsel af nye og ændrede programmer, er det umuligt at udpakke en ISDone-repack. Den bærbare mappe må laves på en anden computer og flyttes over

## v11.4

- Unreal Engine-spil i en Development-build (exe i `Binaries\Win64` uden `-Shipping` i navnet) genkendes nu på samme måde som Shipping: `Launch.bat` kører projektets exe direkte, ikke startprogrammet i roden, som beder om at installere DirectX og Visual C++ i systemet (en blindgyde på en computer uden administratorrettigheder)
- Hvis kilden er en Unreal-projektmappe, og der ligger en `Engine`-mappe ved siden af, tager Portabilizer begge: projektmappen (med sit oprindelige navn) og `Engine` vises i `App`. Hvis der ikke er nogen `Engine` ved siden af, vises en advarsel i loggen og rapporten: uden den lukker spillet lige efter start, så vælg build-roden (mappen med både `Engine` og projektmappen) eller et arkiv af den

## v11.3

- Adgangskoden til Inno Setup / ISDone-repackarkiver findes automatisk: hvis der er eksterne arkiver (`.bin`) ved siden af installationsprogrammet og ingen `archives.cfg`, udtrækker Portabilizer installationsskriptet fra installationsprogrammet med `innounp`, finder adgangskoden i det og skriver `archives.cfg` ved siden af installationsprogrammet. Fundne reservevarianter af adgangskoden skrives i loggen. Derefter fortsætter udpakningen af sig selv
- Udpakning af repacks mislykkes ikke længere på grund af hukommelsen: srep-indstillingen `Memory` i `cls.ini` sænkes ikke (ved 50% mislykkedes udpakningen med fejlen "broken compressed data")
- En færdig mappe med et program eller spil, uden installationsprogram, kan bruges som kilde: den kopieres til `App` med statuslinje og mulighed for at annullere, hoved-exe-filen findes som sædvanligt (du kan angive din egen, også med fuld sti inde i mappen). En mappe med et installationsprogram behandles stadig som før
- Der er tilføjet en knap "Vælg mappe..." ved siden af "Flere diske...": mappen vælges til portering i stedet for at blive åbnet som arkiv
- Spil på X-Ray 1.6-motoren (med `xrRender_R4.dll`): hvis der endnu ikke findes en fil med spilindstillinger `_appdata_\user.ltx`, oprettes en med DirectX 11-rendereren. Den gamle DirectX 9-renderer kan ikke kompilere shadere på visse grafikkort (bekræftet på integreret Intel UHD 630), og spillet lukker med en grafikkortfejl. En eksisterende `user.ltx` ændres ikke; til et kort uden DirectX 10/11 skal du blot sætte `renderer renderer_r1` i den
- Teksten i udpakningsmotorens fejlvinduer kan igen læses i loggen: kyrilliske tegn bliver ikke længere til spørgsmålstegn

## v11.2

- Den arkivkonfiguration, der virkede (`arc.ini`), huskes i `archives.cfg`: næste gang prøves den først, og der er ikke flere unødvendige mislykkede forsøg med fejlvinduer
- Udpakningsmotorens fejlvinduer læses og lukkes automatisk, og deres tekst kommer i programmets log; ved en meddelelse om en ikke understøttet komprimeringsmetode går programmet selv videre til næste konfiguration
- Udgivelsesbygningen indlejrer nu endnu et hjælpeværktøj til udpakning (`innounp.exe`) i exe-filen, ligesom `innoextract.exe` og 7-Zip blev indlejret tidligere

## v11.1

- Hvis et spil på en gammel motor ikke har nogen `fsgame.ltx`-fil (installationsskriptet opretter den under installationen, så den mangler i udpakket form), opretter Portabilizer en standardfil i spillets rod. Uden den gik sådanne spil ned ved start med `Cannot open file "fsgame.ltx"`. Gemte spil og logfiler havner så i `App\_appdata_`, altså inde i den bærbare mappe. Sættet er testet på ét spil; hvis du har den ægte fil, så læg den i stedet for den oprettede
- Klogere valg af hoved-exe i en mappe med et dusin filer: en exe, hvis navn matcher programmets navn, har forrang; findes der både 32-bit og 64-bit udgaver, tages 64-bit udgaven; editorer, konfiguratorer og servere sættes bagerst i køen. Du bliver kun bedt om at vælge, når kandidaterne virkelig står lige
- Mapperne `redist`, `prereq`, `directx` og lignende behandles som servicemapper: installationsprogrammer i dem (for eksempel `D3D11Install.exe` i Steam-versioner) tages ikke for spillet og opføres i rapporten over systemkomponenter
- Testværktøjer (`testapp`) og exe-filer fra mapperne `dedicated`, `server`, `editor` sættes bagerst i køen: for spil med flere exe-filer i `bin` vælges den primære uden ekstra spørgsmål
- Kontrol af dele til Inno-installationsprogrammer (`name-1.bin`, `name-2.bin`…): manglende, tomme og delvist downloadede dele nævnes i loggen, før udpakningen begynder
- Hvis der findes installationsprogrammer til systemkomponenter (Visual C++, PhysX, DirectX, OpenAL, .NET) i `App`, oprettes `Install_redist.bat` ved siden af resultatet: den installerer dem lydløst et efter et (én gang, som administrator, på computeren med spillet)

## v11.0

- Anbefalingspanelet er ikke længere tavst efter en fejl: der er råd til tilfældene "installationsprogrammet blev ikke fundet på diskene" og "installationen mislykkedes", og hvis der ikke er et færdigt råd, siger panelet det og henviser til loggen
- Efter porteringen fortæller programmet, om der er installationsprogrammer til systemkomponenter (PhysX, Visual C++, DirectX, .NET) i `App`: de skal installeres én gang på den computer, du vil spille på, og det kræver administratorrettigheder
- Et arkiv, der hverken indeholder et program eller et installationsprogram, kun diskaftryk (`.iso`), behandles nu som et sæt spildiske: aftrykkene pakkes ud i nummerrækkefølge og gennemsøges for et installationsprogram. Før endte et sådant arkiv med fejlen "Hoved-exe ikke fundet"
- Afkrydsningsfeltet "Deaktiver fuldskærmsoptimeringer (gamle spil)" (`--nofso` på kommandolinjen): gamle spil på Windows 10/11 bliver ikke længere sorte eller flimrer, når det er slået til. `Launch.bat` sætter kun kompatibilitetslaget for spillet, mens det kører, registreringsdatabasen ændres ikke, og der kræves ingen administratorrettigheder. Hvis exe-filen bruger DirectDraw eller Direct3D 8, vises et råd om at slå det til i loggen og anbefalingerne
- InstallShield: undermappen til grupper som `Common<Name>` udledes nu af cabinet-strukturen (en tom mappe på øverste niveau med det navn), ikke kun for to kendte grupper. Skriptet `setup.inx` er krypteret, så det er et gæt: programmet noterer det i loggen. De kendte `CommonBundles` og `CommonSettings` virker som før
- 110 nye sætninger er oversat til alle programmets sprog (råd ved fejl, rapport efter portering, kompatibilitetsfeltet, tilstanden "Flere diske", NTFS-komprimering og mere). Før blev de vist på russisk
- `.pyc`-filer og `__pycache__`-mapper er fjernet fra repositoriet, og `.gitignore` er tilføjet: Python-cachen kommer ikke længere med i commits
- Indstillingsrækkerne på fanen "Konverter" (tilstand, start, afkrydsningsfelter) ombrydes til en ny linje, hvis vinduet er smalt: før blev nogle afkrydsningsfelter skåret af og kunne ikke ses

## v10.9

- Tekniske ændringer

## v10.8

- Reservefilerne `Portabilizer.bat` og `Portabilizer (R).bat` er blevet klogere. De kører `Portabilizer.exe`, og hvis computeren blokerer den (`Access is denied` på skole- og arbejdscomputere), siger de det og åbner selv Portabilizer gennem Python. Det kræver, at Python med Tkinter er installeret, og at `portabilizer_v8.py` ligger ved siden af dem, i undermappen `source`, i `..\source` eller et niveau højere (startprogrammet lægger selv kildefilerne i `source`)
- `build.bat` og udgivelsesprocessen henter disse bat-filer fra `assets\bat`, så `dist` og arkivet indeholder identiske filer
- Versionen i programmet er rettet: udgivelse 10.7 blev bygget med nummeret 10.6

## v10.7

- Tekniske ændringer

## v10.6

- Tekniske ændringer

## v10.5

- 7-Zip-fejlen "Cannot create symbolic link" (arkiver fra macOS/Linux) stopper ikke længere udpakningen, hvis den er den eneste årsag til fejlen: Windows uden administratorrettigheder opretter ikke sådanne links, men de øvrige filer pakkes ud, og det er nok
- Reservestart: `Portabilizer.bat` og `Portabilizer (R).bat` ligger nu ved siden af `Portabilizer.exe`. På nogle begrænsede computere (for eksempel arbejdscomputere) åbner exe-filen ikke ved dobbeltklik, men åbner gennem bat-filen

## v10.4

- Ny type installationsprogram: InstallShield-disk (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Filerne læses direkte fra cabinet-filerne uden at køre installationsprogrammet og uden administratorrettigheder; MD5 kontrolleres for hver fil. Kun spillet tages fra disken (uden DirectX, Adobe Reader, TeamSpeak og andre sprog), installationsprogrammer som PhysX lægges i `App\_redist` og installeres én gang på spillecomputeren

## v10.3

- Diskspil og nye typer installationsprogrammer: et spil på flere diske i én opgave med knappen "Flere diske..." ved siden af feltet "Fil". Tilføj mapper, arkiver (zip, 7z, rar) og iso-aftryk et ad gangen, rækkefølgen er ligegyldig. Diskene lægges ud i en arbejdsmappe under latinske navne (Disc1, Disc2...), hvilket fjerner fejl 1311, der skyldes kyrilliske tegn i stier. Kildemapperne ændres ikke (arbejdskopien laves med hårde links). Installationsprogrammet med disktabellen findes automatisk, .cab-filerne fra den anden disk tilknyttes automatisk; arbejdskopien slettes efter en vellykket bygning
- Der bygges et aftryk `Discs\<label>.iso` for hver disk, diskenhedsnavnene (TRAOD1, TRAOD2) tages fra installationsprogrammet, ikke fra mappenavne
- En spildisk uden diskenhedsnavn i msi-filen genkendes på Setup.exe/AutoRun.exe ved siden af msi-filen; en disk-msi søges før et almindeligt installationsprogram. En enkelt mappe (spildisk) i feltet "Fil" behandles på samme måde som en enkelt disk
- Indstillingsfiler, som installationsprogrammet skriver med INI-kommandoer (tabellen IniFile), oprettes under diskkonverteringen. For ét spil er det `Locale.ini`: uden den lukkede spillet med fejlen `Failed to load 'Locale.ini'`. Registreringsnøglen til `Registry\keys.txt` tages fra `SOFTWARE\...`, ikke fra filtilknytninger
- Ny type: Relic-installationsprogram (gameInst.exe + Data\Install.lua). Spillet lægges ud direkte fra Data efter installationsprogrammets liste (filer og .zip), uden en kopi af disken på 8 GB og uden at køre gameInst.exe; MD5 kontrolleres for hver fil. Registreringsdatabasen (HKCU) skrives, og VC++ 2005 SP1-runtime tilføjes. Det virker også for en disk inde i et arkiv: filerne flyttes (efter MD5-kontrollen), den nødvendige ledige plads svarer omtrent til spillets størrelse. Produktnøglen er ikke med i aftrykket; hvis spillet kræver onlineaktivering på Relic-servere, der ikke længere findes, kan indholdet forblive låst
- DirectX og Visual C++: Visual C++ 2005 og 2008 (side-by-side): programmet læser exe-filens manifest, finder ud af, hvilken Microsoft.VC80/VC90 CRT- eller OpenMP-version der kræves, og hvis den ikke findes i systemet (WinSxS), lægges et passende sæt fra mappen dx ved siden af spillet. Der kræves ingen administratorrettigheder. Hvis den krævede version ikke er tilgængelig, fremgår det af loggen og noterne, hvilken det er. Indbygget: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) og OpenMP til dem
- Nye moduler pzp_lzx.py og pzp_cab.py: læsning af cab-filer med LZX-komprimering (vcredist-, msi- og exe-pakker) i ren Python. tools/collect_sxs.py samler sæt fra vcredist_*.exe, msi, merge-moduler og zip i mappen dx: for at tilføje en anden version skal du give den det ønskede vcredist
- Manglende DirectX/VC++-biblioteker søges ikke kun i exe-filen, men også i dll-filerne ved siden af den (i ét spil bruges `d3dx9_30.dll` af motorens dll). DX_fix.bat tager hensyn til spillets bitversion (x86/x64) og lægger kun de manglende biblioteker ind (før tog den altid x64 og kopierede alle 101 filer, hvilket ødelagde 32-bit spil)
- Mappen dx søges også ved siden af Portabilizer.exe, ikke kun inde i exe-filen; build.bat advarer, hvis dx ikke findes
- Tilstand R og resultatets størrelse: Tilstand R virker med mapper og flere diske. Efter bekræftet succes slettes kildemapperne og -filerne (alle diskenheder for arkiver) samt midlertidige kopier. En diskrod og brugermapper (Downloads, Desktop, Documents) slettes aldrig. I Tilstand R kopieres en Relic-disk ikke, men flyttes til App. Beskrivelsen på fanen "Versioner" og teksten i bekræftelsesvinduet er opdateret
- To valgfri afkrydsningsfelter på hovedfanen (slået fra som standard, valget huskes). "Fjern overflødigt": fjerner VC++/DirectX/.NET-installationsprogrammer, afinstallationsprogrammer, service-msi-filer og Readme-filer på andre sprog (engelsk bevares) fra App, spildata røres ikke. "Komprimer mappen med NTFS": compact /c, usynligt for spillet, kræver ingen administratorrettigheder; springes over på andet end NTFS
- Andet: skærmbilleder fra spil: afkrydsningsfeltet "Skærmbilleder fra spil: TGA til PNG efter afslutning" (slået fra som standard). Konverteringen kører først, når du har afsluttet spillet, kun for dette spils skærmbilleder, originalerne beholdes, med en grænse på 60 sekunder. Den slås fra ved at slette `Screenshots_PNG.txt` ved siden af Launch.bat
- build.bat: hvis Python ikke findes, og mappen python_installer (eller tools, eller ved siden af build.bat) indeholder et python-*.exe-installationsprogram, tilbyder bygningen at installere det for den aktuelle bruger uden administratorrettigheder. Den færdige Portabilizer.exe kræver ikke Python. Selve installationsprogrammet er ikke en del af repositoriet

## v10.2

- Diskspil: den patchede spilbuild (TRAOD_P4.exe) vælges som hoved-exe i stedet for `Launcher.exe`: uden administratorrettigheder lukker startprogrammet lydløst, og Launch.bat "gjorde ingenting"
- Diskaftrykket `Discs\<label>.iso` oprettes nu også, når spillet lå inde i et arkiv (før blev det sprunget over, fordi installationsmappen lå inde i outputmappen)

## v10.1

- Installationsprogrammer til flere diske: manglende `.cab`-filer (ifølge tabellen Media, for eksempel `Release.cab` og `Common.cab` fra disk 2) søges ved siden af, i nabomapper og inde i arkivet og tilknyttes automatisk til installationsprogrammet; hvis en fil ikke findes, siger loggen tydeligt, hvilken der mangler, og på hvilken disk den ligger
- En ZIP/et arkiv med flere diskmapper (`диск 1`, `диск 2`) behandles som én opgave: installationsprogrammet fra et arkiv med et diskspil erstattes ikke længere af `Launcher.exe` fra disken

## v10.0

- Konvertering af diskspil. Hvis du har valgt `.msi`-installationsprogrammet til et gammelt spil fra en disk, gør Portabilizer nu selv følgende:
- læser dets tabeller (diskenhedsnavnene `TRAOD1`/`TRAOD2`, poster i registreringsdatabasen, "fra disk"-mapper);
- flytter "fra disk"-filerne (for eksempel `Data\Audio`) ind i spilmappen uden at kopiere dem (ingen spildt plads);
- opretter `Registry\<game>.reg` med de indstillinger, installationsprogrammet plejede at skrive (i brugerens registreringsdatabase, ingen administratorrettigheder nødvendige), og `keys.txt`, så spillets indstillinger bevares;
- bygger et aftryk af den første disk `Discs\<label>.iso` fra mappen med installationsprogrammet (hvis den har `Data`); Launch.bat monterer det før start og afmonterer det bagefter;
- anvender verificerede kompatibilitetsrettelser på exe-filen (i øjeblikket: VMR9-video som standard for én gammel motor, uden hvilket spillet går ned ved introen på Windows 10/11); originalen gemmes som `.bak`
- Hvis der ikke er noget installationsprogram (en færdig spilmappe), viser loggen oplysninger om exe-filen: hvilke registreringsnøgler den læser, og om den kontrollerer, at der er en disk
- Rettet: `{ROOT}` i `.reg` blev erstattet med enkelte omvendte skråstreger (`.reg` kræver dobbelte); gemte indstillinger indlæses nu før de vigtigste `.reg`-filer, så stierne forbliver korrekte, når mappen er flyttet
- Noter om diskkonvertering: `docs/AoD_notes.md`

## v9.4

- Gamle diskspil: arbejdsmappe ved start. Hvis exe-filen ligger i `bin`, og der er en `data` ved siden af `bin`, kører Launch.bat spillet fra installationens rod (ellers finder det ikke sine data og går ned under indlæsningen)
- En `Discs`-mappe ved siden af Launch.bat: `*.iso`-aftryk fra den monteres før start og afmonteres, når programmet lukkes (som "Montér" i Stifinder, ingen administratorrettigheder nødvendige)
- En `Registry`-mappe ved siden af Launch.bat: `*.reg`-filer indlæses i brugerens registreringsdatabase før start (`{ROOT}` i dem erstattes med stien til den bærbare mappe); nøglerne fra `Registry\keys.txt` gemmes i `Registry\saved` efter afslutning og indlæses næste gang
- `Portable.ps1` oprettes til dette; uden mapperne `Discs` og `Registry` virker Launch.bat som før

## v9.3.5

- Hoved-exe: InstallShields hjælpeprogrammer (_ISDel.exe og lignende) vælges ikke længere som programmet

## v9.3.4

- MSI: før udpakningen kontrolleres det, hvilke ukomprimerede filer der mangler ved siden af msi-filen (for eksempel ikke alle filer fra den anden disk). Sådanne filer springes over, alt andet pakkes ud; listen over oversprungne filer skrives i loggen

## v9.3.3

- MSI: filerne i komponenten DirectX9 (mappen DirectX9 på disken) springes over under udpakningen, med dem mislykkedes msiexec med fejl 1309

## v9.3.2

- MSI-pakker, der kræver InstallScript-motoren (isscript.msi, administratorrettigheder påkrævet): udtrækning uden installation prøves nu igen på en midlertidig kopi af pakken uden InstallScript-handlingerne. msiexec.log bliver i resultatmappen

## v9.3.1

- Rettet udtrækning af MSI uden installation: msiexec modtog en forkert formateret parameter TARGETDIR (med mellemrum i stien) og viste hjælp i stedet for at arbejde

## v9.3

- Ny fane "ISO-aftryk": bygger et ISO-aftryk med det krævede diskenhedsnavn (for eksempel TRAOD1) af en mappe med diskfiler. Til gamle spil, der beder om at få disken sat i: aftrykket monteres med "Montér" i højreklikmenuen (Windows 10 og 11), vises som et dvd-drev med det navn, og spillet ser "disken"
- Aftrykket laves uden tredjepartsprogrammer (ISO 9660 og Joliet: lange navne og Unicode, filer op til 4 GB)
- Oversat til alle 34 sprog

## v9.2

- Skrivebordsgenvej: efter bygningen spørger Portabilizer, om der skal oprettes en genvej. Et dobbeltklik på den kører programmet fra den bærbare mappe
- Genvejens ikon tages fra selve programmet; hvis exe-filen ikke har et ikon, bruges en .ico i nærheden eller ikonet fra diskens autorun.inf
- Resultatmappen indeholder Create_Shortcut.bat: hvis mappen er blevet flyttet, så kør den, og genvejen oprettes igen. Fanen "Historik" har en knap "Skrivebordsgenvej" til allerede byggede mapper
- Rettet: vinduerne "Åbn"/"Gem" i bærbare programmer viser ikke længere "Placeringen er ikke tilgængelig". Launch.bat opretter nu mapperne Desktop, Downloads, Music, Pictures, Videos og Saved Games i Data (før fandtes de ikke, og Windows åbnede dialogen netop dér). For allerede byggede mapper skal du blot genskabe Launch.bat med tilstanden "Kun Launch.bat" eller oprette disse mapper i Data manuelt
- Oversat til alle 34 sprog

## v9.1

- Grænsefladesprog: fanen "Sprog" (med en globus), som i Windows-indstillinger: hvert sprog vises med sit eget navn, og under det står navnet på grænsefladesproget. Vinduet, tips, loggen, dialogerne og historikken er oversat. Når sproget skiftes, genstarter vinduet; dine indstillinger bevares
- Sprog: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Ved første start bruges Windows-sproget (hvis det er blandt de oversatte), ellers engelsk
- Filen portabilizer.log skrives stadig på russisk, hvilket gør det nemmere at finde ud af fejl

## v9.0

- Du behøver ikke installere biblioteker: programmet ser, hvilke et spil eller en app har brug for, og tilbyder at lægge dem ved siden af exe (filerne er indbygget i Portabilizer)
- DirectX: juni 2010 og ældre udgaver fra 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) til gamle spil
- Visual C++ 2010, 2012, 2013 og 2015-2022, OpenAL (sammen med wrap_oal.dll)
- Cab-sæt, som programmet ikke selv kan læse, springes ikke længere over: udpakningen klares af expand.exe (Windows)
- Bibliotekssættet bygges med scriptet tools/collect_redist.bat

## v8.9

- Tilstand R: en almindelig exe kopieres ikke længere, men flyttes til mappen App. På ét drev sker det øjeblikkeligt og kræver ingen ekstra plads (før krævedes dobbelt plads, mens det kørte)
- Til arkiver og installationsprogrammer kræver tilstand R stadig plads: de pakkes først ud, og først derefter slettes kilden. Du kan pakke ud til et andet drev via feltet "Til"
- Tippet og bekræftelsesvinduet for tilstand R er opdateret
- Pixel-penneikoner (blå til den almindelige version, røde til R) med temaet "Klassisk (system)"; andre temaer beholder de bløde ikoner

## v8.8

- Opdateringstjek: programmet tjekker selv GitHub Releases og giver besked, når en ny version er udkommet (kan slås fra med afkrydsningsfeltet på fanen "Versioner")
- Bedre samspil med Portabilizer Launcher: versioner som liste, en "nyheder"-beskrivelse, installation med ét klik

## v8.7

- Temaer: lys, mørk, røde temaer til tilstand R, vælg din egen farve
- Automatisk søgning efter installeret 7-Zip
- DirectX-biblioteker inde i programmet (en dialog vises, hvis et spil mangler dem)
- Start uden UAC-forespørgsel til programmer, der beder om administratorrettigheder
- Fjernet et duplikeret hukommelsestip
