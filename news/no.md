# Hva er nytt i Portabilizer

## v11.9

- Nye programtekster er oversatt til alle grensesnittspråk
- Qt-vinduet: etiketter, knapper og dialoger som forble på russisk, oversettes nå

## v11.8

- Qt-vinduet: Modus R (radikal) virker nå direkte i det nye vinduet, det gamle trenger ikke å åpnes. Versjonen byttes på fanen "Versjoner", vinduet blir rødt, og det bes om bekreftelse før kilden slettes. Flere mapper eller disker skrives inn i feltet "Fil eller mappe" atskilt med " | " (i Modus R legger knappen "Mappe..." til en mappe i listen). Snarveien "Portabilizer (R)" åpner Qt-vinduet direkte i Modus R
- Qt-vinduet: bakgrunnen "Bølger" (myke bølger som konsollskjermsparere, uten begynnelse eller slutt; standard, kan byttes til fargeklatter). Knappen "Full modus" er flyttet fra hjørnet av vinduet til fanen "Utseende" og heter nå "Gammel versjon"
- Qt-vinduet: animert bakgrunn. En knapp "Legg til animert bilde" (GIF, WebP, APNG); man kan velge at slutten av klippet går mykt over i begynnelsen, så ingen skjøt synes. Klippet lastes inn i minnet med en grense på omtrent 256 MB
- Snarvei: skrivebordsikonene oppdateres etter at den er opprettet, og hvis den ikke kunne opprettes, skrives årsaken i loggen
- X-Ray-spill fra GOG: spillspråket (tale og tekster) legges fra `languages` inn i `localization`, slik installasjonsprogrammet gjør. Uten dette krasjet spillet ved introen med svart skjerm
- Når arbeidet er ferdig, viser loggen hvor lang tid hvert trinn tok
- Raskere virusskanning: selve arkivet skannes ikke (det som pakkes ut av det, skannes før noe av det kjøres), og et allerede skannet `Extracted_archive` skannes ikke på nytt til slutt
- X-Ray-spill fra et GOG-installasjonsprogram: spillet lukket seg rett etter start fordi `fsgame.ltx` ikke har stier for lagringer og logger (installasjonsprogrammet legger dem til). Portabilizer legger dem nå til selv, den forrige filen beholdes som `fsgame.ltx.orig`. For en allerede bygget mappe kjører du modusen "Bare Launch.bat"
- Tilkobling av et eksternt antivirus (MalwareTrace og andre) via protokoll 1-10, beskrevet i `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer sender filer til det (`--check <path> --json`), fortsetter ved "ren", tar pause ved "mistenkelig" (åpne antivirusprogrammet / fortsett på egen risiko / stopp) og stopper ved en trussel. Hvis det ikke finnes noe antivirus eller det ikke svarer etter protokollen, virker skanningen med Microsoft Defender som før

## v11.7

- Utgivelsesarkivet inneholder nå en mappe `source` med kildekoden: hvis datamaskinen blokkerer `Portabilizer.exe`, kjører `Portabilizer.bat` selv programmet gjennom Python (før meldte den at `portabilizer_v8.py` manglet)
- Qt-vinduet: etter språkbytte starter det på nytt i Qt (før åpnet det gamle vinduet seg); språklisten er lesbar med alle temaer
- Ny avkrysningsboks "X-Ray: erstatt fsgame.ltx med standardfilen" (i begge vinduene, parameteren `--force-fsgame`): en reserveløsning hvis spillet ikke starter på grunn av stiene i fsgame.ltx, som er ulike fra distribusjon til distribusjon. Den forrige filen lagres som fsgame.ltx.orig, datamappen opprettes i App\\_appdata_
- Qt-vinduet: fanene "Diagnostikk", "Versjoner" (oppdateringssjekk), "ISO-avbildning" og "Språk" er lagt til. Språket gjelder nå også i det nye vinduet. Modus R og "Flere disker" åpnes med knappen "Full modus"
- X-Ray-spill: hvis datamappen fra `fsgame.ltx` (`$app_data_root$`: lagringer, logger, innstillinger) ikke finnes, oppretter Portabilizer den. Uten den lukket spillet seg rett etter start med feilen `assertion failed: path_exist($app_data_root$)`. For en allerede bygget mappe kjører du modusen "Bare Launch.bat"
- Qt-vinduet: de samme innstillingene som i det fulle vinduet. "Utseende": temaer (inkludert dine egne og røde for R), "Egendefinert farge", grensesnittstørrelse, vindusgjennomsiktighet, fargetilpasning til bildet. "Konverterer": startmodus (UAC) og avkrysningsbokser (TGA til PNG, deaktivering av fullskjermoptimaliseringer, fjerning av overflødig innhold, NTFS-komprimering). De nye tekstene finnes foreløpig bare på russisk
- Portabilizer.exe åpner nå det nye Qt-vinduet (PySide6 er bygget inn i exe-filen). Knappen "Full modus" åpner det gamle vinduet med alle faner, der "Utseende" -> "Nytt vindu (Qt)" tar deg tilbake. Det gamle vinduet åpnes direkte med parameteren `--classic`; R-versjonen åpnes i det gamle vinduet. Hvis Qt ikke starter, åpnes det gamle vinduet
- Nytt Qt-vindu: fanen "Historikk" (prøv igjen, kjør, snarvei, sletting av kopien og kilden)
- Bakgrunnsbildet i det gamle vinduet fyller nå hele vinduet i bredde og høyde (beskjæres i kantene, justeres ved størrelsesendring) i stedet for å ligge lite på hvitt
- Nytt Qt-vindu på prøve (`Portabilizer-qt.bat`, krever PySide6): fanene "Konverterer" og "Utseende", gjennomskinnelige elementer, ditt eget bilde eller en bevegelig bakgrunn. Det gamle vinduet er fortsatt hovedvinduet, det nye er ennå ikke med i `Portabilizer.exe`
- "Egendefinert farge": vindusbakgrunnen får nå virkelig den valgte fargen, den nøytrale bakgrunnen er ikke lenger rødlig
- "Utseende" i det gamle vinduet: grensesnittstørrelse, vindusgjennomsiktighet, bakgrunnsbilde med fargetilpasning
- De nye tekstene finnes foreløpig bare på russisk
- GOG-installasjonsprogrammer der spillet ligger i `-1.bin`, `-2.bin` (RAR-volumer): i modusene "Auto" og "Bare utpakking" pakker Portabilizer dem ut selv, uten å kjøre installasjonsprogrammet og uten administratorrettigheter
- Virusskanning med Microsoft Defender: før arbeidet starter, skannes kildefilen (med volumer og `.bin`) eller mappen, og etter utpakking skannes resultatet. Et nøstet installasjonsprogram skannes før det kjøres
- Ved en trussel kan du slette filene, sette dem i karantene (Defender avgjør) eller likevel fortsette etter en bekreftelse til. Hvis skanningen mislykkes, regnes det ikke som "ren": programmet spør om det skal fortsette
- På kommandolinjen: `--on-threat=stop|delete|quarantine|continue` (standard `stop`, `continue` krever `--yes`) og `--unscanned-ok`
- De nye tekstene finnes foreløpig bare på russisk

## v11.6

- X-Ray 1.5-spill: standardkontrollene skrives til `_appdata_\user.ltx` under byggingen, slik at tastene virker med en gang, uten å gå inn i innstillingene og klikke "Standard". Kontroller du allerede har satt opp, endres ikke
- Mindre tekniske rettelser og endringer

## v11.5

- Inno Setup / ISDone-repacks: hvis ISDone viste et feilvindu (for eksempel `Runtime error 202`), men avslutningskoden forble null, ble utpakkingen før regnet som vellykket: programmet husket konfigurasjonen i `archives.cfg` og slettet arbeidsmappen. Nå regnes en slik kjøring som mislykket, og arbeidsmappen `ISDone_work` beholdes for analyse
- Hvis Windows ikke tillater at det bygde utpakkingsprogrammet kjøres (WinError 5, "Access is denied"), viser loggen nå en tydelig forklaring i stedet for en kryptisk feil: på datamaskiner med en policy som forbyr kjøring av nye og endrede programmer, er det umulig å pakke ut en ISDone-repack. Den portable mappen må lages på en annen datamaskin og flyttes over

## v11.4

- Unreal Engine-spill i en Development-build (exe i `Binaries\Win64` uten `-Shipping` i navnet) gjenkjennes nå på samme måte som Shipping: `Launch.bat` kjører prosjektets exe direkte, ikke startprogrammet i roten som ber om å installere DirectX og Visual C++ i systemet (en blindvei på en datamaskin uten administratorrettigheter)
- Hvis kilden er en Unreal-prosjektmappe og det ligger en `Engine`-mappe ved siden av, tar Portabilizer begge: prosjektmappen (med sitt opprinnelige navn) og `Engine` vises i `App`. Hvis det ikke finnes noen `Engine` ved siden av, vises en advarsel i loggen og rapporten: uten den lukker spillet seg rett etter start, så velg build-roten (mappen som inneholder både `Engine` og prosjektmappen) eller et arkiv av den

## v11.3

- Passordet til Inno Setup / ISDone-repackarkiver finnes automatisk: hvis det ligger eksterne arkiver (`.bin`) ved siden av installasjonsprogrammet og ingen `archives.cfg`, henter Portabilizer ut installasjonsskriptet fra installasjonsprogrammet med `innounp`, finner passordet i det og skriver `archives.cfg` ved siden av installasjonsprogrammet. Reservevarianter av passordet som blir funnet, skrives i loggen. Deretter fortsetter utpakkingen av seg selv
- Utpakking av repacks mislykkes ikke lenger på grunn av minne: srep-innstillingen `Memory` i `cls.ini` senkes ikke (ved 50% mislyktes utpakkingen med feilen "broken compressed data")
- En ferdig mappe med et program eller spill, uten installasjonsprogram, kan brukes som kilde: den kopieres til `App` med fremdriftslinje og mulighet til å avbryte, hoved-exe-filen finnes som vanlig (du kan angi din egen, også med full sti inne i mappen). En mappe med installasjonsprogram behandles fortsatt som før
- En knapp "Velg mappe..." er lagt til ved siden av "Flere disker...": mappen velges for portering i stedet for å åpnes som et arkiv
- Spill på X-Ray 1.6-motoren (med `xrRender_R4.dll`): hvis det ennå ikke finnes en fil med spillinnstillinger `_appdata_\user.ltx`, opprettes en med DirectX 11-rendereren. Den gamle DirectX 9-rendereren klarer ikke å kompilere shadere på enkelte skjermkort (bekreftet på integrert Intel UHD 630), og spillet lukker seg med en skjermkortfeil. En eksisterende `user.ltx` endres ikke; for et kort uten DirectX 10/11 setter du bare `renderer renderer_r1` i den
- Teksten i utpakkingsmotorens feilvinduer er igjen lesbar i loggen: kyrilliske tegn blir ikke lenger til spørsmålstegn

## v11.2

- Arkivkonfigurasjonen som virket (`arc.ini`), huskes i `archives.cfg`: neste gang prøves den først, og det blir ikke flere unødvendige mislykkede forsøk med feilvinduer
- Utpakkingsmotorens feilvinduer leses og lukkes automatisk, og teksten havner i programloggen; ved melding om en komprimeringsmetode som ikke støttes, går programmet selv videre til neste konfigurasjon
- Utgivelsesbyggingen bygger nå inn enda et hjelpeverktøy for utpakking (`innounp.exe`) i exe-filen, slik `innoextract.exe` og 7-Zip ble bygget inn før

## v11.1

- Hvis et spill på en gammel motor ikke har noen `fsgame.ltx`-fil (installasjonsskriptet oppretter den under installasjonen, så den mangler i utpakket form), oppretter Portabilizer en standardfil i spillets rot. Uten den krasjet slike spill ved start med `Cannot open file "fsgame.ltx"`. Lagringer og logger havner da i `App\_appdata_`, altså inne i den portable mappen. Settet er testet på ett spill; har du den ekte filen, legger du den inn i stedet for den opprettede
- Smartere valg av hoved-exe i en mappe med et dusin filer: en exe med navn som samsvarer med programnavnet har forrang; finnes det både 32-bit og 64-bit kopier, velges 64-bit; editorer, konfiguratorer og servere havner bakerst i køen. Du blir bare bedt om å velge når kandidatene virkelig står likt
- Mappene `redist`, `prereq`, `directx` og lignende behandles som tjenestemapper: installasjonsprogrammer i dem (for eksempel `D3D11Install.exe` i Steam-versjoner) tas ikke for å være spillet og føres opp i rapporten over systemkomponenter
- Testverktøy (`testapp`) og exe-filer fra mappene `dedicated`, `server`, `editor` havner bakerst i køen: for spill med flere exe-filer i `bin` velges hovedfilen uten ekstra spørsmål
- Kontroll av delene til Inno-installasjonsprogrammer (`name-1.bin`, `name-2.bin`…): manglende, tomme og delvis nedlastede deler navngis i loggen før utpakkingen starter
- Hvis det finnes installasjonsprogrammer for systemkomponenter (Visual C++, PhysX, DirectX, OpenAL, .NET) i `App`, opprettes `Install_redist.bat` ved siden av resultatet: den installerer dem stille ett etter ett (én gang, som administrator, på datamaskinen med spillet)

## v11.0

- Anbefalingspanelet er ikke lenger taust etter en feil: det finnes råd for tilfellene "installasjonsprogrammet ble ikke funnet på diskene" og "installasjonen mislyktes", og hvis det ikke finnes et ferdig råd, sier panelet det og viser til loggen
- Etter porteringen forteller programmet om det finnes installasjonsprogrammer for systemkomponenter (PhysX, Visual C++, DirectX, .NET) i `App`: de må installeres én gang på datamaskinen du skal spille på, og det krever administratorrettigheter
- Et arkiv som verken inneholder program eller installasjonsprogram, bare diskavbildninger (`.iso`), behandles nå som et sett med spilldisker: avbildningene pakkes ut i nummerrekkefølge og gjennomsøkes etter et installasjonsprogram. Før endte et slikt arkiv med feilen "Fant ikke hoved-exe"
- Avkrysningsboksen "Deaktiver fullskjermoptimaliseringer (gamle spill)" (`--nofso` på kommandolinjen): gamle spill på Windows 10/11 blir ikke lenger svarte eller flimrer med den. `Launch.bat` setter kompatibilitetslaget for spillet bare mens det kjører, registeret endres ikke, og ingen administratorrettigheter trengs. Hvis exe-filen bruker DirectDraw eller Direct3D 8, vises et råd om å slå den på i loggen og anbefalingene
- InstallShield: undermappen for grupper som `Common<Name>` utledes nå av kabinettstrukturen (en tom mappe på øverste nivå med det navnet), ikke bare for to kjente grupper. Skriptet `setup.inx` er kryptert, så dette er en gjetning: programmet noterer det i loggen. De kjente `CommonBundles` og `CommonSettings` virker som før
- 110 nye fraser er oversatt til alle programspråkene (råd ved feil, rapport etter portering, kompatibilitetsboksen, modusen "Flere disker", NTFS-komprimering og mer). Før ble de vist på russisk
- `.pyc`-filer og `__pycache__`-mapper er fjernet fra repositoriet, og `.gitignore` er lagt til: Python-mellomlageret kommer ikke lenger med i commits
- Innstillingsradene på fanen "Konverterer" (modus, start, avkrysningsbokser) brytes til ny linje hvis vinduet er smalt: før ble noen avkrysningsbokser kuttet av og var ikke synlige

## v10.9

- Tekniske endringer

## v10.8

- Reservefilene `Portabilizer.bat` og `Portabilizer (R).bat` er blitt smartere. De kjører `Portabilizer.exe`, og hvis datamaskinen blokkerer den (`Access is denied` på skole- og jobbmaskiner), sier de fra og åpner selv Portabilizer gjennom Python. Dette krever at Python med Tkinter er installert, og at `portabilizer_v8.py` ligger ved siden av dem, i undermappen `source`, i `..\source` eller ett nivå opp (startprogrammet legger selv kildefilene i `source`)
- `build.bat` og utgivelsesprosessen henter disse bat-filene fra `assets\bat`, slik at `dist` og arkivet inneholder identiske filer
- Versjonen i programmet er rettet: utgivelse 10.7 ble bygget med nummeret 10.6

## v10.7

- Tekniske endringer

## v10.6

- Tekniske endringer

## v10.5

- 7-Zip-feilen "Cannot create symbolic link" (arkiver fra macOS/Linux) stopper ikke lenger utpakkingen hvis den er eneste årsak til feilen: Windows uten administratorrettigheter oppretter ikke slike lenker, men de andre filene pakkes ut, og det er nok
- Reservestart: `Portabilizer.bat` og `Portabilizer (R).bat` ligger nå ved siden av `Portabilizer.exe`. På noen begrensede datamaskiner (for eksempel jobbmaskiner) åpnes ikke exe-filen ved dobbeltklikk, men den åpnes gjennom bat-filen

## v10.4

- Ny type installasjonsprogram: InstallShield-disk (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Filene leses direkte fra kabinettfilene, uten å kjøre installasjonsprogrammet og uten administratorrettigheter; MD5 kontrolleres for hver fil. Bare spillet hentes fra disken (uten DirectX, Adobe Reader, TeamSpeak og andre språk), installasjonsprogrammer som PhysX legges i `App\_redist` og installeres én gang på spillmaskinen

## v10.3

- Diskspill og nye typer installasjonsprogrammer: et spill på flere disker i én oppgave med knappen "Flere disker..." ved siden av feltet "Fil". Legg til mapper, arkiver (zip, 7z, rar) og iso-avbildninger en om gangen, rekkefølgen spiller ingen rolle. Diskene legges ut i en arbeidsmappe under latinske navn (Disc1, Disc2...), noe som fjerner feil 1311 forårsaket av kyrilliske tegn i stier. Kildemappene endres ikke (arbeidskopien lages med harde lenker). Installasjonsprogrammet med disktabellen finnes automatisk, .cab-filene fra den andre disken kobles til automatisk; arbeidskopien slettes etter en vellykket bygging
- Det bygges en avbildning `Discs\<label>.iso` for hver disk, volumetikettene (TRAOD1, TRAOD2) hentes fra installasjonsprogrammet, ikke fra mappenavn
- En spilldisk uten volumetikett i msi-filen gjenkjennes på Setup.exe/AutoRun.exe ved siden av msi-filen; en disk-msi søkes opp før et vanlig installasjonsprogram. En enkelt mappe (spilldisk) i feltet "Fil" behandles på samme måte som en enkelt disk
- Innstillingsfiler som installasjonsprogrammet skriver med INI-kommandoer (tabellen IniFile), opprettes under diskkonverteringen. For ett spill er dette `Locale.ini`: uten den lukket spillet seg med feilen `Failed to load 'Locale.ini'`. Registernøkkelen til `Registry\keys.txt` hentes fra `SOFTWARE\...`, ikke fra filtilknytninger
- Ny type: Relic-installasjonsprogram (gameInst.exe + Data\Install.lua). Spillet legges ut direkte fra Data etter installasjonsprogrammets liste (filer og .zip), uten en kopi av disken på 8 GB og uten å kjøre gameInst.exe; MD5 kontrolleres for hver fil. Registeret (HKCU) skrives, og kjøretidsbiblioteket VC++ 2005 SP1 legges til. Det virker også for en disk inne i et arkiv: filene flyttes (etter MD5-kontrollen), den ledige plassen som trengs er omtrent like stor som spillet. Produktnøkkelen er ikke med i avbildningen; hvis spillet krever nettaktivering på Relic-servere som ikke lenger finnes, kan innholdet forbli låst
- DirectX og Visual C++: Visual C++ 2005 og 2008 (side-by-side): programmet leser exe-filens manifest, finner ut hvilken Microsoft.VC80/VC90 CRT- eller OpenMP-versjon som trengs, og hvis den ikke finnes i systemet (WinSxS), legges et passende sett fra mappen dx ved siden av spillet. Ingen administratorrettigheter trengs. Hvis den nødvendige versjonen ikke er tilgjengelig, står det i loggen og notatene hvilken det er. Innebygd: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) og OpenMP for dem
- Nye moduler pzp_lzx.py og pzp_cab.py: lesing av cab-filer med LZX-komprimering (vcredist-, msi- og exe-pakker) i ren Python. tools/collect_sxs.py samler sett fra vcredist_*.exe, msi, merge-moduler og zip i mappen dx: for å legge til en annen versjon gir du den den nødvendige vcredist
- Manglende DirectX/VC++-biblioteker søkes ikke bare i exe-filen, men også i dll-filene ved siden av den (i ett spill trengs `d3dx9_30.dll` av motorens dll). DX_fix.bat tar hensyn til spillets bitversjon (x86/x64) og legger bare inn de manglende bibliotekene (før tok den alltid x64 og kopierte alle 101 filer, noe som ødela 32-bit spill)
- Mappen dx søkes også ved siden av Portabilizer.exe, ikke bare inne i exe-filen; build.bat varsler hvis dx ikke blir funnet
- Modus R og størrelsen på resultatet: Modus R virker med mapper og flere disker. Etter bekreftet suksess slettes kildemappene og -filene (alle volumer for arkiver) og midlertidige kopier. En diskrot og brukermapper (Downloads, Desktop, Documents) slettes aldri. I Modus R kopieres ikke en Relic-disk, men flyttes inn i App. Beskrivelsen på fanen "Versjoner" og teksten i bekreftelsesvinduet er oppdatert
- To valgfrie avkrysningsbokser på hovedfanen (av som standard, valget huskes). "Fjern overflødig innhold": fjerner VC++/DirectX/.NET-installasjonsprogrammer, avinstallasjonsprogrammer, tjeneste-msi-filer og Readme-filer på andre språk (engelsk beholdes) fra App, spilldata røres ikke. "Komprimer mappen med NTFS": compact /c, usynlig for spillet, ingen administratorrettigheter trengs; hoppes over på annet enn NTFS
- Annet: skjermbilder fra spill: avkrysningsboksen "Skjermbilder fra spill: TGA til PNG etter avslutning" (av som standard). Konverteringen kjøres først etter at du har avsluttet spillet, bare for dette spillets skjermbilder, originalene beholdes, med en grense på 60 sekunder. Den slås av ved å slette `Screenshots_PNG.txt` ved siden av Launch.bat
- build.bat: hvis Python ikke blir funnet og mappen python_installer (eller tools, eller ved siden av build.bat) inneholder et python-*.exe-installasjonsprogram, tilbyr byggingen å installere det for gjeldende bruker uten administratorrettigheter. Den ferdige Portabilizer.exe trenger ikke Python. Selve installasjonsprogrammet er ikke en del av repositoriet

## v10.2

- Diskspill: den patchede spillbuilden (TRAOD_P4.exe) velges som hoved-exe i stedet for `Launcher.exe`: uten administratorrettigheter lukker startprogrammet seg stille, og Launch.bat "gjorde ingenting"
- Diskavbildningen `Discs\<label>.iso` opprettes nå også når spillet lå inne i et arkiv (før ble den hoppet over fordi installasjonsmappen lå inne i utdatamappen)

## v10.1

- Installasjonsprogrammer for flere disker: manglende `.cab`-filer (ifølge tabellen Media, for eksempel `Release.cab` og `Common.cab` fra disk 2) søkes ved siden av, i nabomapper og inne i arkivet og kobles automatisk til installasjonsprogrammet; hvis en fil mangler, sier loggen tydelig hvilken som trengs og på hvilken disk den er
- En ZIP/et arkiv med flere diskmapper (`диск 1`, `диск 2`) behandles som én oppgave: installasjonsprogrammet fra et arkiv med et diskspill erstattes ikke lenger av `Launcher.exe` fra disken

## v10.0

- Konvertering av diskspill. Hvis du har valgt `.msi`-installasjonsprogrammet til et gammelt spill fra en disk, gjør Portabilizer nå følgende selv:
- leser tabellene (volumetikettene `TRAOD1`/`TRAOD2`, registeroppføringer, "fra disk"-mapper);
- flytter "fra disk"-filene (for eksempel `Data\Audio`) inn i spillmappen uten å kopiere dem (ingen bortkastet plass);
- oppretter `Registry\<game>.reg` med innstillingene installasjonsprogrammet pleide å skrive (i brukerregisteret, ingen administratorrettigheter trengs) og `keys.txt`, slik at spillinnstillingene beholdes;
- bygger en avbildning av den første disken `Discs\<label>.iso` fra mappen med installasjonsprogrammet (hvis den har `Data`); Launch.bat monterer den før start og avmonterer den etterpå;
- bruker verifiserte kompatibilitetsrettelser på exe-filen (foreløpig: VMR9-video som standard for én gammel motor, uten dette krasjer spillet ved introen på Windows 10/11); originalen lagres som `.bak`
- Hvis det ikke finnes noe installasjonsprogram (en ferdig spillmappe), viser loggen opplysninger om exe-filen: hvilke registernøkler den leser, og om den ser etter en disk
- Rettet: `{ROOT}` i `.reg` ble erstattet med enkle omvendte skråstreker (`.reg` krever doble); lagrede innstillinger lastes nå inn før de viktigste `.reg`-filene, så stiene forblir riktige etter at mappen er flyttet
- Notater om diskkonvertering: `docs/AoD_notes.md`

## v9.4

- Gamle diskspill: arbeidsmappe ved start. Hvis exe-filen ligger i `bin` og det finnes en `data` ved siden av `bin`, kjører Launch.bat spillet fra installasjonsroten (ellers finner det ikke dataene sine og krasjer under innlastingen)
- En `Discs`-mappe ved siden av Launch.bat: `*.iso`-avbildninger fra den monteres før start og avmonteres når programmet avsluttes (som "Monter" i Filutforsker, ingen administratorrettigheter trengs)
- En `Registry`-mappe ved siden av Launch.bat: `*.reg`-filer lastes inn i brukerregisteret før start (`{ROOT}` i dem erstattes med stien til den portable mappen); nøklene fra `Registry\keys.txt` lagres i `Registry\saved` etter avslutning og lastes inn neste gang
- `Portable.ps1` opprettes for dette; uten mappene `Discs` og `Registry` virker Launch.bat som før

## v9.3.5

- Hoved-exe: InstallShields hjelpeprogrammer (_ISDel.exe og lignende) velges ikke lenger som programmet

## v9.3.4

- MSI: før utpakking kontrolleres det hvilke ukomprimerte filer som mangler ved siden av msi-filen (for eksempel ikke alle filene fra den andre disken). Slike filer hoppes over, alt annet pakkes ut; listen over overhoppede filer skrives i loggen

## v9.3.3

- MSI: filene i komponenten DirectX9 (mappen DirectX9 på disken) hoppes over under utpakking, med dem mislyktes msiexec med feil 1309

## v9.3.2

- MSI-pakker som trenger InstallScript-motoren (isscript.msi, administratorrettigheter kreves): uttrekking uten installasjon prøves nå på nytt på en midlertidig kopi av pakken uten InstallScript-handlingene. msiexec.log blir liggende i resultatmappen

## v9.3.1

- Rettet uttrekking av MSI uten installasjon: msiexec fikk en feil formatert TARGETDIR-parameter (med mellomrom i stien) og viste hjelp i stedet for å arbeide

## v9.3

- Ny fane "ISO-avbildning": bygger en ISO-avbildning med den nødvendige volumetiketten (for eksempel TRAOD1) fra en mappe med diskfiler. For gamle spill som ber om at disken settes inn: avbildningen monteres med "Monter" i høyreklikkmenyen (Windows 10 og 11), vises som en DVD-stasjon med den etiketten, og spillet ser "disken"
- Avbildningen lages uten tredjepartsprogrammer (ISO 9660 og Joliet: lange navn og Unicode, filer på opptil 4 GB)
- Oversatt til alle 34 språk

## v9.2

- Skrivebordssnarvei: etter byggingen spør Portabilizer om det skal opprettes en snarvei. Dobbeltklikk på den kjører programmet fra den portable mappen
- Snarveiens ikon hentes fra selve programmet; hvis exe-filen ikke har noe ikon, brukes en .ico i nærheten eller ikonet fra diskens autorun.inf
- Resultatmappen inneholder Create_Shortcut.bat: hvis mappen er flyttet, kjører du den, så opprettes snarveien på nytt. Fanen "Historikk" har en knapp "Skrivebordssnarvei" for allerede bygde mapper
- Rettet: vinduene "Åpne"/"Lagre" i portable programmer viser ikke lenger "Plasseringen er ikke tilgjengelig". Launch.bat oppretter nå mappene Desktop, Downloads, Music, Pictures, Videos og Saved Games i Data (før fantes de ikke, og Windows åpnet dialogen nettopp der). For allerede bygde mapper lager du bare Launch.bat på nytt med modusen "Bare Launch.bat" eller oppretter disse mappene i Data manuelt
- Oversatt til alle 34 språk

## v9.1

- Grensesnittspråk: fanen "Språk" (med en globus), som i Windows-innstillinger: hvert språk vises med sitt eget navn, og under det står navnet på grensesnittspråket. Vinduet, tipsene, loggen, dialogene og historikken er oversatt. Når språket endres, starter vinduet på nytt; innstillingene beholdes
- Språk: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Ved første oppstart brukes Windows-språket (hvis det er blant de oversatte), ellers engelsk
- Filen portabilizer.log skrives fortsatt på russisk, noe som gjør det lettere å finne ut av feil

## v9.0

- Du trenger ikke installere biblioteker: programmet ser hvilke et spill eller en app trenger, og tilbyr å legge dem ved siden av exe (filene er bygd inn i Portabilizer)
- DirectX: juni 2010 og eldre utgaver fra 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) for gamle spill
- Visual C++ 2010, 2012, 2013 og 2015-2022, OpenAL (sammen med wrap_oal.dll)
- Cab-sett som programmet ikke kan lese selv, hoppes ikke lenger over: utpakkingen tas av expand.exe (Windows)
- Biblioteksettet bygges med skriptet tools/collect_redist.bat

## v8.9

- Modus R: en vanlig exe kopieres ikke lenger, men flyttes til mappen App. På én disk skjer det umiddelbart og krever ingen ekstra plass (før trengtes dobbelt så mye plass mens det pågikk)
- For arkiver og installasjonsprogrammer krever modus R fortsatt plass: de pakkes først ut, og først deretter slettes kilden. Du kan pakke ut til en annen disk via feltet "Til"
- Tipset og bekreftelsesvinduet for modus R er oppdatert
- Piksel-penneikoner (blå for vanlig versjon, røde for R) med temaet "Klassisk (system)"; andre temaer beholder de myke ikonene

## v8.8

- Oppdateringssjekk: programmet sjekker GitHub Releases selv og sier fra når en ny versjon er ute (kan slås av med avkrysningsboksen på fanen "Versjoner")
- Bedre samspill med Portabilizer Launcher: versjoner som liste, en "hva er nytt"-beskrivelse, installasjon med ett klikk

## v8.7

- Temaer: lys, mørk, røde temaer for modus R, velg din egen farge
- Automatisk søk etter installert 7-Zip
- DirectX-biblioteker inne i programmet (en dialog vises hvis et spill mangler dem)
- Start uten UAC-forespørsel for programmer som ber om administratorrettigheter
- Fjernet et duplisert minnetips
