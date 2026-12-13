# Nytt i Portabilizer

## v11.9

- Nya programtexter är översatta till alla gränssnittsspråk
- Qt-fönstret: etiketter, knappar och dialogrutor som förblev på ryska översätts nu

## v11.8

- Qt-fönstret: läge R (radikalt) fungerar nu direkt i det nya fönstret, det gamla behöver inte öppnas. Versionen växlas på fliken "Versioner", fönstret blir rött och du får bekräfta innan källan tas bort. Flera mappar eller skivor anges i fältet "Fil eller mapp" åtskilda med " | " (i läge R lägger knappen "Mapp..." till en mapp i listan). Genvägen "Portabilizer (R)" öppnar Qt-fönstret direkt i läge R
- Qt-fönstret: bakgrunden "Vågor" (mjuka vågor som skärmsläckarna på konsoler, utan början eller slut; förvald, kan bytas till färgfläckar). Knappen "Fullständigt läge" har flyttats från fönstrets hörn till fliken "Utseende" och heter nu "Gamla versionen"
- Qt-fönstret: animerad bakgrund. En knapp "Lägg till animerad bild" (GIF, WebP, APNG); om man vill tonas slutet av klippet mjukt över i början så att ingen skarv syns. Klippet läses in i minnet med en gräns på cirka 256 MB
- Genväg: skrivbordsikonerna uppdateras efter att den skapats, och om den inte kunde skapas skrivs orsaken till loggen
- X-Ray-spel från GOG: spelspråket (röster och texter) läggs från `languages` till `localization`, på samma sätt som installationsprogrammet gör. Utan detta kraschade spelet vid introt med svart skärm
- När arbetet är klart visar loggen hur lång tid varje steg tog
- Snabbare virussökning: själva arkivet genomsöks inte (det som packas upp ur det genomsöks, innan något av det körs), och ett redan genomsökt `Extracted_archive` genomsöks inte igen i slutet
- X-Ray-spel från ett GOG-installationsprogram: spelet stängdes direkt efter start eftersom `fsgame.ltx` saknar sökvägar för sparfiler och loggar (installationsprogrammet lägger till dem). Portabilizer lägger nu till dem själv, den tidigare filen behålls som `fsgame.ltx.orig`. För en redan byggd mapp, kör läget "Endast Launch.bat"
- Anslutning av ett externt antivirusprogram (MalwareTrace och andra) via protokoll 1-10, beskrivet i `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer skickar filer till det (`--check <path> --json`), fortsätter vid "rent", pausar vid "misstänkt" (öppna antivirusprogrammet / fortsätt på egen risk / stoppa) och stoppar vid ett hot. Om det inte finns något antivirusprogram eller det inte svarar enligt protokollet fungerar genomsökningen med Microsoft Defender som förut

## v11.7

- Versionsarkivet innehåller nu en mapp `source` med källkoden: om datorn blockerar `Portabilizer.exe` kör `Portabilizer.bat` själv programmet via Python (tidigare meddelade den att `portabilizer_v8.py` saknades)
- Qt-fönstret: efter språkbyte startar det om i Qt (tidigare öppnades det gamla fönstret); språklistan går att läsa med alla teman
- Ny kryssruta "X-Ray: ersätt fsgame.ltx med standardfilen" (i båda fönstren, växeln `--force-fsgame`): en reservlösning om spelet inte startar på grund av sökvägar i fsgame.ltx, som skiljer sig mellan distributioner. Den tidigare filen sparas som fsgame.ltx.orig, datamappen skapas i App\\_appdata_
- Qt-fönstret: lade till flikarna "Diagnostik", "Versioner" (uppdateringskontroll), "ISO-avbild" och "Språk". Språket gäller nu även i det nya fönstret. Läge R och "Flera skivor" öppnas med knappen "Fullständigt läge"
- X-Ray-spel: om datamappen från `fsgame.ltx` (`$app_data_root$`: sparfiler, loggar, inställningar) inte finns skapar Portabilizer den. Utan den stängdes spelet direkt efter start med felet `assertion failed: path_exist($app_data_root$)`. För en redan byggd mapp, kör läget "Endast Launch.bat"
- Qt-fönstret: samma inställningar som i det fullständiga fönstret. "Utseende": teman (inklusive egna och röda för R), "Egen färg", gränssnittets storlek, fönstrets genomskinlighet, färganpassning efter bilden. "Konverterare": startläge (UAC) och kryssrutor (TGA till PNG, inaktivering av helskärmsoptimeringar, borttagning av överflödigt, NTFS-komprimering). De nya texterna finns tills vidare bara på ryska
- Portabilizer.exe öppnar nu det nya Qt-fönstret (PySide6 är inbyggt i exe-filen). Knappen "Fullständigt läge" öppnar det gamla fönstret med alla flikar, där "Utseende" -> "Nytt fönster (Qt)" tar dig tillbaka. För att öppna det gamla fönstret direkt: växeln `--classic`; R-versionen öppnas i det gamla fönstret. Om Qt inte startar öppnas det gamla fönstret
- Nytt Qt-fönster: fliken "Historik" (upprepa, kör, genväg, borttagning av kopian och källan)
- Bakgrundsbilden i det gamla fönstret fyller nu hela fönstret på bredden och höjden (beskärs vid kanterna, anpassas vid storleksändring) i stället för att ligga liten på vitt
- Nytt Qt-fönster på prov (`Portabilizer-qt.bat`, kräver PySide6): flikarna "Konverterare" och "Utseende", genomskinliga element, egen bild eller rörlig bakgrund. Det gamla fönstret är fortfarande huvudfönstret, det nya ingår ännu inte i `Portabilizer.exe`
- "Egen färg": fönsterbakgrunden får verkligen den valda färgen, den neutrala bakgrunden är inte längre rödaktig
- "Utseende" i det gamla fönstret: gränssnittets storlek, fönstrets genomskinlighet, bakgrundsbild med färganpassning
- De nya texterna finns tills vidare bara på ryska
- GOG-installationsprogram där spelet ligger i `-1.bin`, `-2.bin` (RAR-volymer): i lägena "Auto" och "Endast uppackning" packar Portabilizer upp dem själv, utan att köra installationsprogrammet och utan administratörsrättigheter
- Virussökning med Microsoft Defender: innan arbetet börjar genomsöks källfilen (med volymer och `.bin`) eller mappen, och efter uppackningen genomsöks resultatet. Ett nästlat installationsprogram genomsöks innan det körs
- Vid ett hot kan du ta bort filerna, sätta dem i karantän (Defender avgör) eller fortsätta ändå efter en andra bekräftelse. Om genomsökningen misslyckas räknas det inte som "rent": programmet frågar om det ska fortsätta
- På kommandoraden: `--on-threat=stop|delete|quarantine|continue` (standard `stop`, `continue` kräver `--yes`) och `--unscanned-ok`
- De nya texterna finns tills vidare bara på ryska

## v11.6

- X-Ray 1.5-spel: standardkontrollerna skrivs till `_appdata_\user.ltx` under bygget, så tangenterna fungerar direkt, utan att gå in i inställningarna och klicka på "Standard". Kontroller som du redan har ställt in ändras inte
- Mindre tekniska rättningar och ändringar

## v11.5

- Inno Setup / ISDone-repacks: om ISDone visade ett felfönster (till exempel `Runtime error 202`) men avslutningskoden förblev noll räknades uppackningen som lyckad: programmet kom ihåg konfigurationen i `archives.cfg` och tog bort arbetsmappen. Nu räknas en sådan körning som misslyckad, och arbetsmappen `ISDone_work` sparas för analys
- Om Windows inte tillåter att den byggda uppackaren körs (WinError 5, "Access is denied") visar loggen nu en tydlig förklaring i stället för ett kryptiskt fel: på datorer med en princip som förbjuder körning av nya och ändrade program går det inte att packa upp en ISDone-repack. Den portabla mappen måste skapas på en annan dator och flyttas över

## v11.4

- Unreal Engine-spel i ett Development-bygge (exe i `Binaries\Win64` utan `-Shipping` i namnet) känns nu igen på samma sätt som Shipping: `Launch.bat` kör projektets exe direkt, inte startprogrammet i roten som ber att få installera DirectX och Visual C++ i systemet (en återvändsgränd på en dator utan administratörsrättigheter)
- Om källan är en Unreal-projektmapp och det ligger en mapp `Engine` bredvid tar Portabilizer båda: projektmappen (med sitt ursprungliga namn) och `Engine` hamnar i `App`. Om det inte finns någon `Engine` bredvid visas en varning i loggen och rapporten: utan den stängs spelet direkt efter start, så välj byggets rot (mappen som innehåller både `Engine` och projektmappen) eller ett arkiv av den

## v11.3

- Lösenordet till arkiv i Inno Setup / ISDone-repacks hittas automatiskt: om det finns externa arkiv (`.bin`) bredvid installationsprogrammet och ingen `archives.cfg` extraherar Portabilizer installationsskriptet ur installationsprogrammet med `innounp`, hittar lösenordet i det och skriver `archives.cfg` bredvid installationsprogrammet. Hittade reservvarianter av lösenordet skrivs till loggen. Uppackningen fortsätter sedan av sig själv
- Uppackning av repacks misslyckas inte längre på grund av minnet: inställningen `Memory` för srep i `cls.ini` sänks inte (vid 50% misslyckades uppackningen med felet "broken compressed data")
- En färdig mapp med ett program eller spel, utan installationsprogram, kan användas som källa: den kopieras till `App` med förloppsindikator och avbryt, huvud-exe hittas som vanligt (du kan ange en egen, även med en fullständig sökväg inuti mappen). En mapp med ett installationsprogram hanteras fortfarande som förut
- En knapp "Välj mapp..." har lagts till bredvid "Flera skivor...": mappen väljs för portning i stället för att öppnas som arkiv
- Spel på motorn X-Ray 1.6 (med `xrRender_R4.dll`): om det ännu inte finns någon inställningsfil för spelet `_appdata_\user.ltx` skapas en med renderaren DirectX 11. Den gamla renderaren DirectX 9 kan inte kompilera shaders på vissa grafikkort (verifierat på integrerat Intel UHD 630), och spelet stängs med ett grafikkortsfel. En befintlig `user.ltx` ändras inte; för ett kort utan DirectX 10/11 räcker det att ange `renderer renderer_r1` i den
- Texten i uppackningsmotorernas felfönster går att läsa i loggen igen: kyrilliska tecken blir inte längre frågetecken

## v11.2

- Den arkivkonfiguration som fungerade (`arc.ini`) sparas i `archives.cfg`: nästa gång provas den först, och det blir inga fler onödiga misslyckade försök med felfönster
- Uppackningsmotorernas felfönster läses och stängs automatiskt, deras text hamnar i programmets logg; vid meddelande om en komprimeringsmetod som inte stöds går programmet själv vidare till nästa konfiguration
- Releasebygget bäddar nu in ytterligare ett hjälpverktyg för uppackning (`innounp.exe`) i exe-filen, precis som `innoextract.exe` och 7-Zip bäddades in tidigare

## v11.1

- Om ett spel på en gammal motor saknar filen `fsgame.ltx` (installationsskriptet skapar den under installationen, så den saknas i uppackad form) skapar Portabilizer en standardfil i spelets rot. Utan den kraschade sådana spel vid start med `Cannot open file "fsgame.ltx"`. Sparfiler och loggar hamnar då i `App\_appdata_`, det vill säga inuti den portabla mappen. Uppsättningen har testats på ett spel; om du har den riktiga filen, lägg den i stället för den skapade
- Smartare val av huvud-exe i en mapp med ett dussin filer: en exe vars namn stämmer med programnamnet har företräde; finns både 32-bitars och 64-bitars kopior väljs 64-bitars; redigerare, konfigurationsverktyg och servrar hamnar sist i kön. Du får välja bara när kandidaterna verkligen är likvärdiga
- Mapparna `redist`, `prereq`, `directx` och liknande behandlas som tjänstemappar: installationsprogram i dem (till exempel `D3D11Install.exe` i Steam-versioner) tas inte för spelet och listas i rapporten över systemkomponenter
- Testverktyg (`testapp`) och exe-filer från mapparna `dedicated`, `server`, `editor` hamnar sist i kön: för spel med flera exe-filer i `bin` väljs huvudfilen utan extra frågor
- Kontroll av delarna i ett Inno-installationsprogram (`name-1.bin`, `name-2.bin`…): saknade, tomma och delvis nedladdade delar namnges i loggen innan uppackningen börjar
- Om installationsprogram för systemkomponenter (Visual C++, PhysX, DirectX, OpenAL, .NET) hittas i `App` skapas `Install_redist.bat` bredvid resultatet: den installerar dem tyst en i taget (en gång, som administratör, på datorn med spelet)

## v11.0

- Rekommendationspanelen är inte längre tyst efter ett misslyckande: det finns tips för fallen "installationsprogrammet hittades inte på skivorna" och "installationen misslyckades", och om det inte finns något färdigt tips säger panelen det och hänvisar till loggen
- Efter portningen talar programmet om ifall det finns installationsprogram för systemkomponenter (PhysX, Visual C++, DirectX, .NET) i `App`: de måste installeras en gång på datorn du ska spela på, och det kräver administratörsrättigheter
- Ett arkiv som varken innehåller ett program eller ett installationsprogram, bara skivavbilder (`.iso`), hanteras nu som en uppsättning spelskivor: avbilderna packas upp i nummerordning och genomsöks efter ett installationsprogram. Tidigare slutade ett sådant arkiv med felet "Huvud-exe hittades inte"
- Kryssrutan "Inaktivera helskärmsoptimeringar (gamla spel)" (`--nofso` på kommandoraden): med den blir gamla spel i Windows 10/11 inte längre svarta och flimrar inte. `Launch.bat` ställer in kompatibilitetslagret för spelet bara så länge det körs, registret ändras inte och inga administratörsrättigheter behövs. Om exe-filen använder DirectDraw eller Direct3D 8 visas ett tips om att aktivera det i loggen och rekommendationerna
- InstallShield: undermappen för grupper som `Common<Name>` härleds nu ur cabinet-strukturen (en tom mapp på översta nivån med det namnet), inte bara för två kända grupper. Skriptet `setup.inx` är krypterat, så detta är en gissning: programmet noterar det i loggen. De kända `CommonBundles` och `CommonSettings` fungerar som förut
- 110 nya fraser har översatts till alla programspråk (tips vid fel, rapport efter portning, kompatibilitetsruta, läget "Flera skivor", NTFS-komprimering med mera). Tidigare visades de på ryska
- `.pyc`-filer och `__pycache__`-mappar har tagits bort från repositoriet och `.gitignore` har lagts till: Python-cachen hamnar inte längre i commits
- Inställningsraderna på fliken "Konverterare" (läge, start, kryssrutor) radbryts om fönstret är smalt: tidigare klipptes vissa kryssrutor av och syntes inte

## v10.9

- Tekniska ändringar

## v10.8

- Reservfilerna `Portabilizer.bat` och `Portabilizer (R).bat` har blivit smartare. De kör `Portabilizer.exe`, och om datorn blockerar den (`Access is denied` på skol- och arbetsdatorer) säger de det och öppnar själva Portabilizer via Python. Detta kräver att Python med Tkinter är installerat och att `portabilizer_v8.py` finns bredvid dem, i undermappen `source`, i `..\source` eller en nivå upp (startprogrammet lägger själv källfilerna i `source`)
- `build.bat` och releaseprocessen hämtar dessa bat-filer från `assets\bat`, så `dist` och arkivet innehåller identiska filer
- Versionen i programmet har rättats: version 10.7 byggdes med numret 10.6

## v10.7

- Tekniska ändringar

## v10.6

- Tekniska ändringar

## v10.5

- 7-Zip-felet "Cannot create symbolic link" (arkiv från macOS/Linux) stoppar inte längre uppackningen om det är den enda orsaken till felet: Windows utan administratörsrättigheter skapar inte sådana länkar, men övriga filer packas upp och det räcker
- Reservstart: `Portabilizer.bat` och `Portabilizer (R).bat` ligger nu bredvid `Portabilizer.exe`. På vissa begränsade datorer (till exempel på jobbet) öppnas inte exe-filen med dubbelklick men går att öppna via bat-filen

## v10.4

- Ny typ av installationsprogram: InstallShield-skiva (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Filerna läses direkt ur cabinet-arkiven, utan att installationsprogrammet körs och utan administratörsrättigheter; MD5 kontrolleras för varje fil. Endast spelet tas från skivan (utan DirectX, Adobe Reader, TeamSpeak och andra språk), installationsprogram som PhysX läggs i `App\_redist` och installeras en gång på speldatorn

## v10.3

- Skivspel och nya typer av installationsprogram: ett spel på flera skivor i en enda uppgift med knappen "Flera skivor..." bredvid fältet "Fil". Lägg till mappar, arkiv (zip, 7z, rar) och iso-avbilder en i taget, ordningen spelar ingen roll. Skivorna läggs upp i en arbetsmapp under latinska namn (Disc1, Disc2...), vilket undanröjer fel 1311 som orsakas av kyrilliska tecken i sökvägar. Källmapparna ändras inte (arbetskopian görs med hårda länkar). Installationsprogrammet med skivtabellen hittas automatiskt, .cab-filerna på den andra skivan ansluts automatiskt; arbetskopian tas bort efter ett lyckat bygge
- En avbild `Discs\<label>.iso` byggs för varje skiva, volymetiketterna (TRAOD1, TRAOD2) hämtas från installationsprogrammet, inte från mappnamnen
- En spelskiva utan volymetikett i msi-filen känns igen på Setup.exe/AutoRun.exe bredvid msi-filen; en skiv-msi söks före ett vanligt installationsprogram. En enstaka mapp (spelskiva) i fältet "Fil" går samma väg som en enstaka skiva
- Inställningsfiler som installationsprogrammet skriver med INI-kommandon (tabellen IniFile) skapas under skivkonverteringen. För ett spel är det `Locale.ini`: utan den stängdes spelet med felet `Failed to load 'Locale.ini'`. Registernyckeln för `Registry\keys.txt` hämtas från `SOFTWARE\...`, inte från filassociationer
- Ny typ: Relic-installationsprogram (gameInst.exe + Data\Install.lua). Spelet läggs upp direkt från Data enligt installationsprogrammets lista (filer och .zip), utan en 8 GB stor kopia av skivan och utan att gameInst.exe körs; MD5 kontrolleras för varje fil. Registret (HKCU) skrivs och körmiljön VC++ 2005 SP1 läggs till. Det fungerar även för en skiva inuti ett arkiv: filerna flyttas (efter MD5-kontrollen), det lediga utrymme som behövs är ungefär spelets storlek. Produktnyckeln ingår inte i avbilden; om spelet kräver onlineaktivering på Relic-servrar som inte längre finns kan innehållet förbli låst
- DirectX och Visual C++: Visual C++ 2005 och 2008 (side-by-side): programmet läser exe-filens manifest, tar reda på vilken Microsoft.VC80/VC90-version av CRT eller OpenMP som behövs och, om den inte finns i systemet (WinSxS), lägger en lämplig uppsättning från mappen dx bredvid spelet. Inga administratörsrättigheter behövs. Om den version som krävs inte finns anger loggen och anteckningarna vilken det är. Inbyggda: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) och OpenMP för dem
- Nya moduler pzp_lzx.py och pzp_cab.py: läsning av cab-filer med LZX-komprimering (vcredist, msi, exe-paket) i ren Python. tools/collect_sxs.py samlar uppsättningar från vcredist_*.exe, msi, merge modules och zip i mappen dx: för att lägga till en version till, ge den rätt vcredist
- Saknade DirectX/VC++-bibliotek söks inte bara i exe-filen utan även i dll-filerna bredvid den (i ett spel behövs `d3dx9_30.dll` av motorns dll). DX_fix.bat tar hänsyn till spelets bitversion (x86/x64) och lägger bara dit de saknade biblioteken (tidigare tog den alltid x64 och kopierade alla 101 filer, vilket förstörde 32-bitarsspel)
- Mappen dx söks även bredvid Portabilizer.exe, inte bara inuti exe-filen; build.bat varnar om dx inte hittas
- Läge R och resultatets storlek: läge R fungerar med mappar och flera skivor. Efter verifierad framgång tas källmapparna och källfilerna (för arkiv alla volymer) och tillfälliga kopior bort. En disks rot och användarmappar (Downloads, Desktop, Documents) tas aldrig bort. I läge R kopieras inte en Relic-skiva utan flyttas till App. Beskrivningen på fliken "Versioner" och tipset i bekräftelsefönstret har uppdaterats
- Två valfria kryssrutor på huvudfliken (avstängda som standard, valet sparas). "Ta bort överflödigt": tar bort VC++/DirectX/.NET-installationsprogram, avinstallationsprogram, msi-hjälpfiler och Readme-filer på andra språk (engelska blir kvar) från App, speldata rörs inte. "Komprimera mappen med NTFS": compact /c, transparent för spelet, inga administratörsrättigheter behövs; hoppas över på annat än NTFS
- Övrigt: skärmbilder från spelet: kryssrutan "Spelets skärmbilder: TGA till PNG efter avslut" (avstängd som standard). Konverteringen körs först när du har avslutat spelet, bara för detta spels skärmbilder, originalen behålls, med en gräns på 60 sekunder. Den stängs av genom att ta bort `Screenshots_PNG.txt` bredvid Launch.bat
- build.bat: om Python inte hittas och mappen python_installer (eller tools, eller bredvid build.bat) innehåller ett installationsprogram python-*.exe erbjuder bygget att installera det för den aktuella användaren utan administratörsrättigheter. Den färdiga Portabilizer.exe behöver inte Python. Själva installationsprogrammet ingår inte i repositoriet

## v10.2

- Skivspel: det patchade spelbygget (TRAOD_P4.exe) väljs som huvud-exe i stället för `Launcher.exe`: utan administratörsrättigheter stängs startprogrammet tyst, och Launch.bat "gjorde ingenting"
- Skivavbilden `Discs\<label>.iso` skapas nu även när spelet låg i ett arkiv (tidigare hoppades den över eftersom installationsprogrammets mapp låg inuti utdatamappen)

## v10.1

- Installationsprogram för flera skivor: saknade `.cab`-filer (enligt tabellen Media, till exempel `Release.cab` och `Common.cab` från skiva 2) söks bredvid, i angränsande mappar och inuti arkivet och ansluts automatiskt till installationsprogrammet; om en fil saknas säger loggen tydligt vilken som behövs och på vilken skiva den finns
- Ett ZIP-arkiv eller annat arkiv med flera skivmappar (`диск 1`, `диск 2`) behandlas som en enda uppgift: installationsprogrammet från ett arkiv med ett skivspel ersätts inte längre av `Launcher.exe` från skivan

## v10.0

- Konvertering av skivspel. Om du valt `.msi`-installationsprogrammet för ett gammalt spel på skiva gör Portabilizer nu följande själv:
- läser dess tabeller (skivetiketterna `TRAOD1`/`TRAOD2`, registerposter, mappar "från skiva");
- flyttar filerna "från skiva" (till exempel `Data\Audio`) till spelmappen utan att kopiera dem (inget utrymme går till spillo);
- skapar `Registry\<game>.reg` med de inställningar som installationsprogrammet brukade skriva (i användarregistret, utan administratörsrättigheter) och `keys.txt`, så att spelinställningarna behålls;
- bygger en avbild av den första skivan `Discs\<label>.iso` från mappen med installationsprogrammet (om den har `Data`); Launch.bat monterar den före start och avmonterar den efteråt;
- tillämpar verifierade kompatibilitetspatchar på exe-filen (för närvarande: VMR9-video som standard för en gammal motor, utan vilken spelet kraschar vid introt i Windows 10/11); originalet sparas som `.bak`
- Om det inte finns något installationsprogram (en färdig spelmapp) visar loggen ledtrådar om exe-filen: vilka registernycklar den läser och om den letar efter en skiva
- Rättat: `{ROOT}` i `.reg` ersattes med enkla omvända snedstreck (`.reg` kräver dubbla); sparade inställningar läses nu in före de huvudsakliga `.reg`-filerna, så att sökvägarna förblir korrekta när mappen flyttats
- Anteckningar om skivkonvertering: `docs/AoD_notes.md`

## v9.4

- Gamla skivspel: arbetsmapp vid start. Om exe-filen ligger i `bin` och det finns `data` bredvid `bin` kör Launch.bat spelet från installationens rot (annars hittar det inte sina data och kraschar under inläsningen)
- En mapp `Discs` bredvid Launch.bat: `*.iso`-avbilder i den monteras före start och avmonteras när programmet avslutats (som "Montera" i Utforskaren, utan administratörsrättigheter)
- En mapp `Registry` bredvid Launch.bat: `*.reg`-filer läses in i användarregistret före start (`{ROOT}` i dem ersätts med sökvägen till den portabla mappen); nycklar från `Registry\keys.txt` sparas i `Registry\saved` efter avslut och läses in nästa gång
- `Portable.ps1` skapas för detta; utan mapparna `Discs` och `Registry` fungerar Launch.bat som förut

## v9.3.5

- Huvud-exe: InstallShields hjälpprogram (_ISDel.exe och liknande) väljs inte längre som programmet

## v9.3.4

- MSI: före uppackningen kontrolleras vilka okomprimerade filer som saknas bredvid msi-filen (till exempel inte alla filer på den andra skivan). Sådana filer hoppas över, allt annat packas upp; listan över överhoppade filer skrivs till loggen

## v9.3.3

- MSI: filer i komponenten DirectX9 (mappen DirectX9 på skivan) hoppas över vid uppackningen, utan dem misslyckades msiexec med fel 1309

## v9.3.2

- MSI-paket som behöver InstallScript-motorn (isscript.msi, kräver administratörsrättigheter): extrahering utan installation görs nu om på en tillfällig kopia av paketet utan InstallScript-åtgärderna. msiexec.log ligger kvar i resultatmappen

## v9.3.1

- Rättat extrahering av MSI utan installation: msiexec fick en felaktigt formaterad parameter TARGETDIR (med blanksteg i sökvägen) och visade hjälpen i stället för att arbeta

## v9.3

- Ny flik "ISO-avbild": bygger en ISO-avbild med önskad volymetikett (till exempel TRAOD1) från en mapp med skivfiler. För gamla spel som ber dig sätta in skivan: avbilden monteras med högerklick "Montera" (Windows 10 och 11), visas som en DVD-enhet med den etiketten, och spelet ser "skivan"
- Avbilden skapas utan program från tredje part (ISO 9660 och Joliet: långa namn och Unicode, filer upp till 4 GB)
- Översatt till alla 34 språk

## v9.2

- Genväg på skrivbordet: efter bygget frågar Portabilizer om en genväg ska skapas. Dubbelklick på den kör programmet från den portabla mappen
- Genvägens ikon hämtas från programmet självt; om exe-filen saknar ikon används en närliggande .ico eller ikonen från skivans autorun.inf
- Resultatmappen innehåller Create_Shortcut.bat: om mappen har flyttats, kör den så skapas genvägen igen. Fliken "Historik" har en knapp "Genväg på skrivbordet" för redan byggda mappar
- Rättat: fönstren "Öppna"/"Spara" i portabla program visar inte längre "Location is not available". Launch.bat skapar nu mapparna Desktop, Downloads, Music, Pictures, Videos och Saved Games i Data (tidigare fanns de inte, och Windows öppnade dialogrutan just där). För redan byggda mappar räcker det att skapa Launch.bat på nytt med läget "Endast Launch.bat" eller skapa dessa mappar i Data manuellt
- Översatt till alla 34 språk

## v9.1

- Gränssnittsspråk: fliken "Språk" (med en jordglob), som i Windows-inställningarna: varje språk visas med sitt eget namn och under det namnet på gränssnittsspråket. Fönstret, tipsen, loggen, dialogrutorna och historiken är översatta. När du byter språk startas fönstret om; dina inställningar behålls
- Språk: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Vid första starten används Windows-språket (om det finns bland de översatta), annars engelska
- Filen portabilizer.log skrivs fortfarande på ryska, vilket gör det lättare att reda ut fel

## v9.0

- Inget behov av att installera bibliotek: programmet ser vilka som behövs för ett spel eller en app och erbjuder sig att lägga dem bredvid exe-filen (filerna är inbyggda i Portabilizer)
- DirectX: juni 2010 och äldre utgåvor från 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) för gamla spel
- Visual C++ 2010, 2012, 2013 och 2015-2022, OpenAL (tillsammans med wrap_oal.dll)
- Cab-uppsättningar som programmet inte kan läsa själv hoppas inte längre över: uppackningen sköts av expand.exe (Windows)
- Biblioteksuppsättningen byggs av skriptet tools/collect_redist.bat

## v8.9

- Läge R: en vanlig exe kopieras inte längre utan flyttas till mappen App. På en och samma enhet går det direkt och kräver inget extra utrymme (förut behövdes dubbelt så mycket utrymme medan det pågick)
- För arkiv och installationsprogram kräver läge R fortfarande utrymme: de packas först upp och först därefter tas källan bort. Du kan packa upp till en annan enhet med fältet "Till"
- Tipset och bekräftelsefönstret för läge R har uppdaterats
- Pennikoner i pixelstil (blå för den vanliga versionen, röda för R) med temat "Klassiskt (system)"; andra teman behåller mjuka ikoner

## v8.8

- Uppdateringskontroll: programmet kontrollerar GitHub Releases själv och talar om när en ny version finns (kan stängas av med kryssrutan på fliken "Versioner")
- Fungerar bättre med Portabilizer Launcher: versioner som lista, en beskrivning av "nytt", installation med ett klick

## v8.7

- Teman: ljust, mörkt, röda teman för läge R, välj en egen färg
- Automatisk sökning efter ett installerat 7-Zip
- DirectX-bibliotek inuti programmet (en dialogruta visas om ett spel saknar dem)
- Start utan UAC-fråga för program som begär administratörsrättigheter
- En dubblerad minnesnotis har tagits bort
