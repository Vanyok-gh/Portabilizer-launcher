# Nieuw in Portabilizer

## v11.9

- Nieuwe programmateksten zijn vertaald in alle interfacetalen
- Qt-venster: labels, knoppen en dialogen die Russisch bleven, worden nu vertaald

## v11.8

- Qt-venster: modus R (radicaal) werkt nu rechtstreeks in het nieuwe venster, het oude hoeft niet meer geopend te worden. De versie wordt gewisseld op het tabblad "Versies", het venster wordt rood en er wordt om bevestiging gevraagd voordat de bron wordt verwijderd. Meerdere mappen of schijven voert u in het veld "Bestand of map" in, gescheiden door " | " (in modus R voegt de knop "Map..." een map aan de lijst toe). De snelkoppeling "Portabilizer (R)" opent het Qt-venster direct in modus R
- Qt-venster: achtergrond "Golven" (zachte golven zoals bij screensavers van spelcomputers, zonder begin of einde; dit is de standaard, u kunt overschakelen op kleurvlekken). De knop "Volledige modus" is van de hoek van het venster verplaatst naar het tabblad "Weergave" en heet nu "Oude versie"
- Qt-venster: geanimeerde achtergrond. Een knop "Geanimeerde afbeelding toevoegen" (GIF, WebP, APNG); optioneel vloeit het einde van de clip zacht over in het begin, zodat er geen naad zichtbaar is. De clip wordt in het geheugen geladen met een limiet van ongeveer 256 MB
- Snelkoppeling: de bureaubladpictogrammen worden na het maken vernieuwd, en als maken niet lukte, wordt de reden in het logboek geschreven
- X-Ray-games van GOG: de taal van de game (stemmen en teksten) wordt van `languages` naar `localization` geplaatst, zoals het installatieprogramma doet. Zonder dit crashte de game bij de intro met een zwart scherm
- Aan het einde van het werk toont het logboek hoe lang elke fase duurde
- Snellere virusscan: het archief zelf wordt niet gescand (wat eruit wordt uitgepakt wel, voordat er iets van wordt uitgevoerd), en een al gescande `Extracted_archive` wordt aan het einde niet opnieuw gescand
- X-Ray-games uit een GOG-installatieprogramma: de game sloot direct na het starten omdat `fsgame.ltx` geen paden voor saves en logboeken bevat (het installatieprogramma voegt die toe). Portabilizer voegt ze nu zelf toe, het vorige bestand wordt bewaard als `fsgame.ltx.orig`. Voer voor een al gebouwde map de modus "Alleen Launch.bat" uit
- Een externe antivirus (MalwareTrace en andere) koppelen via protocol 1-10, beschreven in `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer stuurt er bestanden naartoe (`--check <path> --json`), gaat door bij "schoon", pauzeert bij "verdacht" (antivirus openen / op eigen risico doorgaan / stoppen) en stopt bij een bedreiging. Als er geen antivirus is of die niet volgens het protocol antwoordt, werkt de scan van Microsoft Defender zoals voorheen

## v11.7

- Het releasearchief bevat nu een map `source` met de broncode: als de computer `Portabilizer.exe` blokkeert, start `Portabilizer.bat` het programma zelf via Python (voorheen meldde het dat `portabilizer_v8.py` ontbrak)
- Qt-venster: na het wijzigen van de taal herstart het in Qt (voorheen opende het oude venster); de talenlijst is leesbaar met elk thema
- Nieuw selectievakje "X-Ray: fsgame.ltx vervangen door het standaardbestand" (in beide vensters, optie `--force-fsgame`): een uitwijkmogelijkheid als de game niet start door paden in fsgame.ltx, die per distributie verschillen. Het vorige bestand wordt opgeslagen als fsgame.ltx.orig, de gegevensmap wordt aangemaakt in App\\_appdata_
- Qt-venster: de tabbladen "Diagnostiek", "Versies" (controle op updates), "ISO-image" en "Taal" toegevoegd. De taal geldt nu ook in het nieuwe venster. Modus R en "Meerdere schijven" worden geopend met de knop "Volledige modus"
- X-Ray-games: als de gegevensmap uit `fsgame.ltx` (`$app_data_root$`: saves, logboeken, instellingen) niet bestaat, maakt Portabilizer die aan. Zonder die map sloot de game direct na de start met de fout `assertion failed: path_exist($app_data_root$)`. Voer voor een al gebouwde map de modus "Alleen Launch.bat" uit
- Qt-venster: dezelfde instellingen als in het volledige venster. "Weergave": thema's (waaronder eigen thema's en rode voor R), "Eigen kleur", grootte van de interface, transparantie van het venster, kleuren afstemmen op de afbeelding. "Converter": startmodus (UAC) en selectievakjes (TGA naar PNG, optimalisaties voor volledig scherm uitschakelen, overbodige bestanden verwijderen, NTFS-compressie). De nieuwe teksten zijn voorlopig alleen in het Russisch
- Portabilizer.exe opent nu het nieuwe Qt-venster (PySide6 is in de exe ingebouwd). De knop "Volledige modus" opent het oude venster met alle tabbladen, waar "Weergave" -> "Nieuw venster (Qt)" u terugbrengt. Om het oude venster direct te openen: optie `--classic`; de R-versie opent in het oude venster. Als Qt niet start, opent het oude venster
- Nieuw Qt-venster: tabblad "Geschiedenis" (herhalen, starten, snelkoppeling, de kopie en de bron verwijderen)
- De achtergrondafbeelding in het oude venster vult nu het hele venster in breedte en hoogte (bijgesneden aan de randen, aangepast bij formaatwijziging) in plaats van klein op wit te staan
- Nieuw Qt-venster op proef (`Portabilizer-qt.bat`, vereist PySide6): tabbladen "Converter" en "Weergave", doorschijnende elementen, een eigen afbeelding of een bewegende achtergrond. Het oude venster blijft het hoofdvenster, het nieuwe zit nog niet in `Portabilizer.exe`
- "Eigen kleur": de achtergrond van het venster neemt echt de gekozen kleur aan, de neutrale achtergrond is niet langer roodachtig
- "Weergave" in het oude venster: grootte van de interface, transparantie van het venster, achtergrondafbeelding met kleurafstemming
- De nieuwe teksten zijn voorlopig alleen in het Russisch
- GOG-installatieprogramma's waarbij de game in `-1.bin`, `-2.bin` zit (RAR-volumes): in de modi "Automatisch" en "Alleen uitpakken" pakt Portabilizer ze zelf uit, zonder het installatieprogramma uit te voeren en zonder beheerdersrechten
- Virusscan met Microsoft Defender: voordat het werk begint wordt het bronbestand (met volumes en `.bin`) of de bronmap gescand, en na het uitpakken wordt het resultaat gescand. Een genest installatieprogramma wordt gescand voordat het wordt uitgevoerd
- Bij een bedreiging kunt u de bestanden verwijderen, in quarantaine plaatsen (Defender beslist) of toch doorgaan na een tweede bevestiging. Als de scan mislukt, telt dit niet als "schoon": het programma vraagt of het moet doorgaan
- Op de opdrachtregel: `--on-threat=stop|delete|quarantine|continue` (standaard `stop`, `continue` vereist `--yes`) en `--unscanned-ok`
- De nieuwe teksten zijn voorlopig alleen in het Russisch

## v11.6

- X-Ray 1.5-games: de standaardbesturing wordt tijdens het bouwen naar `_appdata_\user.ltx` geschreven, zodat de toetsen meteen werken, zonder naar de instellingen te gaan en op "Standaard" te klikken. Besturing die u al hebt ingesteld, wordt niet gewijzigd
- Kleine technische oplossingen en wijzigingen

## v11.5

- Inno Setup / ISDone-repacks: als ISDone een foutvenster toonde (bijvoorbeeld `Runtime error 202`) maar de afsluitcode nul bleef, telde het uitpakken als geslaagd: het programma onthield de configuratie in `archives.cfg` en verwijderde de werkmap. Nu telt zo'n uitvoering als mislukt, en de werkmap `ISDone_work` wordt bewaard voor analyse
- Als Windows niet toestaat dat de gebouwde uitpakker wordt uitgevoerd (WinError 5, "Access is denied"), toont het logboek nu een duidelijke uitleg in plaats van een cryptische fout: op computers met een beleid dat het uitvoeren van nieuwe en gewijzigde programma's verbiedt, is het uitpakken van een ISDone-repack onmogelijk. De portable map moet op een andere computer worden gemaakt en overgezet

## v11.4

- Unreal Engine-games in een Development-build (exe in `Binaries\Win64` zonder `-Shipping` in de naam) worden nu op dezelfde manier herkend als Shipping: `Launch.bat` start de exe van het project rechtstreeks, niet de launcher in de hoofdmap die vraagt om DirectX en Visual C++ in het systeem te installeren (een doodlopende weg op een computer zonder beheerdersrechten)
- Als de bron een Unreal-projectmap is en er een map `Engine` naast staat, neemt Portabilizer beide mee: de projectmap (met de oorspronkelijke naam) en `Engine` verschijnen in `App`. Als er geen `Engine` naast staat, verschijnt er een waarschuwing in het logboek en het rapport: zonder die map sluit de game direct na het starten, kies dus de hoofdmap van de build (de map met zowel `Engine` als de projectmap) of een archief ervan

## v11.3

- Het wachtwoord voor archieven van Inno Setup / ISDone-repacks wordt automatisch gevonden: als er externe archieven (`.bin`) naast het installatieprogramma staan en geen `archives.cfg`, haalt Portabilizer met `innounp` het installatiescript uit het installatieprogramma, zoekt daarin het wachtwoord en schrijft `archives.cfg` naast het installatieprogramma. Gevonden reservevarianten van het wachtwoord worden in het logboek geschreven. Het uitpakken gaat daarna vanzelf verder
- Het uitpakken van repacks mislukt niet meer door geheugen: de instelling `Memory` van srep in `cls.ini` wordt niet verlaagd (op 50% mislukte het uitpakken met de fout "broken compressed data")
- Een kant-en-klare map met een programma of game, zonder installatieprogramma, kan als bron worden gebruikt: die wordt naar `App` gekopieerd met een voortgangsbalk en annuleren, de hoofd-exe wordt zoals gewoonlijk gevonden (u kunt zelf een exe opgeven, ook met een volledig pad binnen de map). Een map met een installatieprogramma wordt nog steeds zoals voorheen verwerkt
- Naast "Meerdere schijven..." is een knop "Map kiezen..." toegevoegd: de map wordt gekozen om te porten in plaats van als archief geopend
- Games op de X-Ray 1.6-engine (met `xrRender_R4.dll`): als er nog geen bestand met game-instellingen `_appdata_\user.ltx` is, wordt er een aangemaakt met de DirectX 11-renderer. De oude DirectX 9-renderer kan op sommige grafische kaarten geen shaders compileren (geverifieerd op een geïntegreerde Intel UHD 630), en de game sluit met een grafische-kaartfout. Een bestaande `user.ltx` wordt niet gewijzigd; stel voor een kaart zonder DirectX 10/11 daarin gewoon `renderer renderer_r1` in
- De tekst van foutvensters van de uitpak-engines is weer leesbaar in het logboek: Cyrillisch verandert niet meer in vraagtekens

## v11.2

- De archiefconfiguratie die werkte (`arc.ini`) wordt onthouden in `archives.cfg`: de volgende keer wordt die als eerste geprobeerd en zijn er geen onnodige mislukte pogingen met foutvensters meer
- Foutvensters van de uitpak-engines worden automatisch gelezen en gesloten, hun tekst gaat naar het programmalogboek; bij een melding over een niet-ondersteunde compressiemethode gaat het programma vanzelf door naar de volgende configuratie
- De release-build bouwt nu nog een hulpprogramma voor uitpakken (`innounp.exe`) in de exe in, net zoals `innoextract.exe` en 7-Zip al eerder werden ingebouwd

## v11.1

- Als een game op een oude engine geen bestand `fsgame.ltx` heeft (het installatiescript maakt het tijdens de installatie aan, dus in uitgepakte vorm ontbreekt het), maakt Portabilizer een standaardbestand in de hoofdmap van de game. Zonder dit bestand crashten zulke games bij het starten met `Cannot open file "fsgame.ltx"`. Saves en logboeken komen dan in `App\_appdata_`, dus binnen de portable map. De set is op één game getest; als u het echte bestand hebt, zet het dan op de plaats van het aangemaakte
- Slimmere keuze van de hoofd-exe in een map met een dozijn bestanden: een exe waarvan de naam overeenkomt met de programmanaam heeft voorrang; bij zowel 32-bits als 64-bits kopieën wordt de 64-bits genomen; editors, configuratieprogramma's en servers gaan achteraan in de rij. U hoeft alleen te kiezen als de kandidaten echt gelijkwaardig zijn
- De mappen `redist`, `prereq`, `directx` en vergelijkbare worden als dienstmappen behandeld: installatieprogramma's daarin (bijvoorbeeld `D3D11Install.exe` in Steam-versies) worden niet voor de game aangezien en staan in het rapport over systeemonderdelen
- Testhulpprogramma's (`testapp`) en exe-bestanden uit de mappen `dedicated`, `server`, `editor` gaan achteraan in de rij: bij games met meerdere exe-bestanden in `bin` wordt de hoofd-exe zonder extra vragen gekozen
- Controle van de delen van een Inno-installatieprogramma (`name-1.bin`, `name-2.bin`…): ontbrekende, lege en gedeeltelijk gedownloade delen worden in het logboek genoemd voordat het uitpakken begint
- Als er in `App` installatieprogramma's van systeemonderdelen (Visual C++, PhysX, DirectX, OpenAL, .NET) worden gevonden, wordt naast het resultaat `Install_redist.bat` aangemaakt: dat installeert ze stil een voor een (eenmalig, als beheerder, op de computer met de game)

## v11.0

- Het aanbevelingenpaneel zwijgt niet meer na een mislukking: er zijn tips voor de gevallen "installatieprogramma niet gevonden op de schijven" en "installatie mislukt", en als er geen kant-en-klare tip is, meldt het paneel dat en verwijst het naar het logboek
- Na het porten meldt het programma of er installatieprogramma's van systeemonderdelen (PhysX, Visual C++, DirectX, .NET) in `App` staan: die moeten eenmalig worden geïnstalleerd op de computer waarop u gaat spelen, en daarvoor zijn beheerdersrechten nodig
- Een archief dat geen programma en geen installatieprogramma bevat, alleen schijfimages (`.iso`), wordt nu als een set gameschijven behandeld: de images worden op nummervolgorde uitgepakt en doorzocht op een installatieprogramma. Voorheen eindigde zo'n archief met de fout "Hoofd-exe niet gevonden"
- Selectievakje "Optimalisaties voor volledig scherm uitschakelen (oude games)" (`--nofso` op de opdrachtregel): hiermee worden oude games op Windows 10/11 niet meer zwart en flikkeren ze niet. `Launch.bat` stelt de compatibiliteitslaag voor de game alleen in voor de duur van de uitvoering, het register wordt niet gewijzigd en er zijn geen beheerdersrechten nodig. Als de exe DirectDraw of Direct3D 8 gebruikt, verschijnt in het logboek en de aanbevelingen een tip om dit in te schakelen
- InstallShield: de submap voor groepen als `Common<Name>` wordt nu afgeleid uit de structuur van het cabinet (een lege map op het hoogste niveau met die naam), niet alleen voor twee bekende groepen. Het script `setup.inx` is versleuteld, dus dit is een gok: het programma vermeldt dat in het logboek. De bekende `CommonBundles` en `CommonSettings` werken zoals voorheen
- 110 nieuwe zinnen zijn vertaald in alle programmatalen (tips bij fouten, rapport na het porten, compatibiliteitsvakje, modus "Meerdere schijven", NTFS-compressie en meer). Voorheen werden ze in het Russisch getoond
- `.pyc`-bestanden en `__pycache__`-mappen zijn uit de repository verwijderd en `.gitignore` is toegevoegd: de Python-cache komt niet meer in commits terecht
- Instellingenrijen op het tabblad "Converter" (modus, starten, selectievakjes) lopen door op een nieuwe regel als het venster smal is: voorheen werden sommige vakjes afgesneden en waren ze niet zichtbaar

## v10.9

- Technische wijzigingen

## v10.8

- De reservebestanden `Portabilizer.bat` en `Portabilizer (R).bat` zijn slimmer geworden. Ze starten `Portabilizer.exe`, en als de computer dit blokkeert (`Access is denied` op school- en werkcomputers), melden ze dat en openen ze Portabilizer zelf via Python. Hiervoor zijn een geïnstalleerde Python met Tkinter en `portabilizer_v8.py` ernaast nodig, in de submap `source`, in `..\source` of een niveau hoger (de launcher zet de bronbestanden zelf in `source`)
- `build.bat` en het releaseproces halen deze bat-bestanden uit `assets\bat`, zodat `dist` en het archief identieke bestanden bevatten
- De versie in het programma is gecorrigeerd: release 10.7 was gebouwd met het nummer 10.6

## v10.7

- Technische wijzigingen

## v10.6

- Technische wijzigingen

## v10.5

- De 7-Zip-fout "Cannot create symbolic link" (archieven van macOS/Linux) stopt het uitpakken niet meer als dit de enige oorzaak van de mislukking is: Windows maakt zulke koppelingen niet zonder beheerdersrechten, maar de overige bestanden worden uitgepakt en dat is genoeg
- Reservestart: `Portabilizer.bat` en `Portabilizer (R).bat` staan nu naast `Portabilizer.exe`. Op sommige beperkte computers (bijvoorbeeld op het werk) opent de exe niet met dubbelklikken, maar wel via het bat-bestand

## v10.4

- Nieuw type installatieprogramma: InstallShield-schijf (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). De bestanden worden rechtstreeks uit de cabinets gelezen, zonder het installatieprogramma uit te voeren en zonder beheerdersrechten; van elk bestand wordt de MD5 gecontroleerd. Van de schijf wordt alleen de game genomen (zonder DirectX, Adobe Reader, TeamSpeak en andere talen), installatieprogramma's zoals PhysX worden in `App\_redist` gezet en eenmalig op de gamecomputer geïnstalleerd

## v10.3

- Schijfgames en nieuwe typen installatieprogramma's: een game op meerdere schijven in één taak met de knop "Meerdere schijven..." naast het veld "Bestand". Voeg mappen, archieven (zip, 7z, rar) en iso-images een voor een toe, de volgorde maakt niet uit. De schijven worden in een werkmap onder Latijnse namen (Disc1, Disc2...) geplaatst, wat fout 1311 door Cyrillisch in paden wegneemt. Bronmappen worden niet gewijzigd (de werkkopie wordt met harde koppelingen gemaakt). Het installatieprogramma met de schijftabel wordt automatisch gevonden, de .cab-bestanden van de tweede schijf worden automatisch gekoppeld; de werkkopie wordt na een geslaagde build verwijderd
- Voor elke schijf wordt een image `Discs\<label>.iso` gebouwd, de volumelabels (TRAOD1, TRAOD2) komen uit het installatieprogramma, niet uit mapnamen
- Een gameschijf zonder volumelabel in de msi wordt herkend aan Setup.exe/AutoRun.exe naast de msi; naar een schijf-msi wordt eerder gezocht dan naar een gewoon installatieprogramma. Een enkele map (gameschijf) in het veld "Bestand" gaat dezelfde weg als een enkele schijf
- Instellingenbestanden die het installatieprogramma met INI-opdrachten schrijft (de tabel IniFile) worden tijdens de schijfconversie aangemaakt. Bij één game is dit `Locale.ini`: zonder dat bestand sloot de game met de fout `Failed to load 'Locale.ini'`. De registersleutel voor `Registry\keys.txt` wordt uit `SOFTWARE\...` gehaald, niet uit bestandskoppelingen
- Nieuw type: Relic-installatieprogramma (gameInst.exe + Data\Install.lua). De game wordt rechtstreeks vanuit Data opgebouwd volgens de lijst van het installatieprogramma (bestanden en .zip), zonder een kopie van 8 GB van de schijf en zonder gameInst.exe uit te voeren; van elk bestand wordt de MD5 gecontroleerd. Het register (HKCU) wordt geschreven en de VC++ 2005 SP1-runtime wordt toegevoegd. Het werkt ook voor een schijf binnen een archief: de bestanden worden verplaatst (na de MD5-controle), de benodigde vrije ruimte is ongeveer de grootte van de game. De productsleutel wordt niet in de image opgenomen; als de game online activering nodig heeft op Relic-servers die niet meer bestaan, kan de inhoud vergrendeld blijven
- DirectX en Visual C++: Visual C++ 2005 en 2008 (side-by-side): het programma leest het manifest van de exe, bepaalt welke Microsoft.VC80/VC90-versie van CRT of OpenMP nodig is en zet, als die niet in het systeem (WinSxS) zit, een passende set uit de map dx naast de game. Beheerdersrechten zijn niet nodig. Als de vereiste versie niet beschikbaar is, vermelden het logboek en de notities welke dat is. Ingebouwd: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) en OpenMP daarvoor
- Nieuwe modules pzp_lzx.py en pzp_cab.py: cab-bestanden met LZX-compressie (vcredist, msi, exe-pakketten) lezen in puur Python. tools/collect_sxs.py verzamelt sets uit vcredist_*.exe, msi, merge modules en zip in de map dx: geef het de benodigde vcredist om nog een versie toe te voegen
- Ontbrekende DirectX/VC++-bibliotheken worden niet alleen in de exe gezocht, maar ook in de dll-bestanden ernaast (in één game is `d3dx9_30.dll` nodig voor de dll van de engine). DX_fix.bat houdt rekening met de bitversie van de game (x86/x64) en plaatst alleen de ontbrekende bibliotheken (voorheen nam het altijd x64 en kopieerde het alle 101 bestanden, wat 32-bits games kapotmaakte)
- De map dx wordt ook naast Portabilizer.exe gezocht, niet alleen in de exe; build.bat waarschuwt als dx niet wordt gevonden
- Modus R en grootte van het resultaat: modus R werkt met mappen en meerdere schijven. Na geverifieerd succes worden de bronmappen en -bestanden (bij archieven alle volumes) en tijdelijke kopieën verwijderd. De hoofdmap van een schijf en gebruikersmappen (Downloads, Desktop, Documents) worden nooit verwijderd. In modus R wordt een Relic-schijf niet gekopieerd maar naar App verplaatst. De beschrijving op het tabblad "Versies" en de tip in het bevestigingsvenster zijn bijgewerkt
- Twee optionele selectievakjes op het hoofdtabblad (standaard uit, de keuze wordt onthouden). "Overbodige bestanden verwijderen": verwijdert VC++/DirectX/.NET-installatieprogramma's, verwijderprogramma's, msi-hulpbestanden en Readme-bestanden in andere talen (Engels blijft) uit App, gamegegevens blijven onaangeroerd. "Map comprimeren met NTFS": compact /c, transparant voor de game, geen beheerdersrechten nodig; wordt overgeslagen op niet-NTFS
- Overig: screenshots van de game: het selectievakje "Game-screenshots: TGA naar PNG na afsluiten" (standaard uit). De conversie draait pas nadat u de game hebt afgesloten, alleen voor screenshots van deze game, de originelen blijven bewaard, met een limiet van 60 seconden. U schakelt dit uit door `Screenshots_PNG.txt` naast Launch.bat te verwijderen
- build.bat: als Python niet wordt gevonden en de map python_installer (of tools, of naast build.bat) een installatieprogramma python-*.exe bevat, biedt de build aan het voor de huidige gebruiker te installeren zonder beheerdersrechten. De kant-en-klare Portabilizer.exe heeft Python niet nodig. Het installatieprogramma zelf maakt geen deel uit van de repository

## v10.2

- Schijfgames: de gepatchte game-build (TRAOD_P4.exe) wordt als hoofd-exe gekozen in plaats van `Launcher.exe`: zonder beheerdersrechten sluit de launcher stilletjes, en Launch.bat "deed niets"
- De schijfimage `Discs\<label>.iso` wordt nu ook aangemaakt als de game in een archief zat (voorheen werd dit overgeslagen omdat de map van het installatieprogramma binnen de uitvoermap stond)

## v10.1

- Installatieprogramma's met meerdere schijven: ontbrekende `.cab`-bestanden (volgens de tabel Media, bijvoorbeeld `Release.cab` en `Common.cab` van schijf 2) worden ernaast, in naburige mappen en in het archief gezocht en automatisch aan het installatieprogramma gekoppeld; als een bestand ontbreekt, zegt het logboek duidelijk welk bestand nodig is en op welke schijf het staat
- Een ZIP/archief met meerdere schijfmappen (`диск 1`, `диск 2`) wordt als één taak verwerkt: het installatieprogramma uit een archief met een schijfgame wordt niet meer vervangen door `Launcher.exe` van de schijf

## v10.0

- Conversie van schijfgames. Als u het `.msi`-installatieprogramma van een oude game op schijf kiest, doet Portabilizer nu zelf het volgende:
- leest de tabellen ervan (de schijflabels `TRAOD1`/`TRAOD2`, registervermeldingen, mappen "vanaf schijf");
- verplaatst de bestanden "vanaf schijf" (bijvoorbeeld `Data\Audio`) naar de gamemap zonder ze te kopiëren (er gaat geen ruimte verloren);
- maakt `Registry\<game>.reg` met de instellingen die het installatieprogramma schreef (in het gebruikersregister, zonder beheerdersrechten) en `keys.txt`, zodat game-instellingen bewaard blijven;
- bouwt een image van de eerste schijf `Discs\<label>.iso` uit de map met het installatieprogramma (als die `Data` bevat); Launch.bat koppelt de image vóór het starten en ontkoppelt hem daarna;
- past geverifieerde compatibiliteitspatches toe op de exe (momenteel: standaard VMR9-video voor één oude engine, zonder welke de game bij de intro crasht op Windows 10/11); het origineel wordt opgeslagen als `.bak`
- Als er geen installatieprogramma is (een kant-en-klare gamemap), toont het logboek aanwijzingen over de exe: welke registersleutels die leest en of er op een schijf wordt gecontroleerd
- Opgelost: `{ROOT}` in `.reg` werd vervangen met enkele backslashes (`.reg` heeft dubbele nodig); opgeslagen instellingen worden nu vóór de hoofdbestanden `.reg` geladen, zodat paden na het verplaatsen van de map correct blijven
- Notities over schijfconversie: `docs/AoD_notes.md`

## v9.4

- Oude schijfgames: werkmap bij het starten. Als de exe in `bin` staat en er naast `bin` een `data` is, start Launch.bat de game vanuit de hoofdmap van de installatie (anders vindt de game zijn gegevens niet en crasht tijdens het laden)
- Een map `Discs` naast Launch.bat: `*.iso`-images daaruit worden vóór het starten gekoppeld en na het afsluiten van het programma ontkoppeld (zoals "Koppelen" in Verkenner, zonder beheerdersrechten)
- Een map `Registry` naast Launch.bat: `*.reg`-bestanden worden vóór het starten in het gebruikersregister geladen (`{ROOT}` daarin wordt vervangen door het pad naar de portable map); sleutels uit `Registry\keys.txt` worden na afsluiten in `Registry\saved` opgeslagen en de volgende keer geladen
- Hiervoor wordt `Portable.ps1` aangemaakt; zonder de mappen `Discs` en `Registry` werkt Launch.bat zoals voorheen

## v9.3.5

- Hoofd-exe: hulpprogramma's van InstallShield (_ISDel.exe en dergelijke) worden niet meer als programma gekozen

## v9.3.4

- MSI: vóór het uitpakken wordt gecontroleerd welke niet-gecomprimeerde bestanden naast de msi ontbreken (bijvoorbeeld niet alle bestanden van de tweede schijf). Zulke bestanden worden overgeslagen, al het andere wordt uitgepakt; de lijst van overgeslagen bestanden wordt in het logboek geschreven

## v9.3.3

- MSI: bestanden van het onderdeel DirectX9 (de map DirectX9 op de schijf) worden bij het uitpakken overgeslagen, zonder die bestanden mislukte msiexec met fout 1309

## v9.3.2

- MSI-pakketten die de InstallScript-engine nodig hebben (isscript.msi, beheerdersrechten vereist): uitpakken zonder installatie wordt nu opnieuw geprobeerd op een tijdelijke kopie van het pakket zonder de InstallScript-acties. msiexec.log blijft in de resultaatmap staan

## v9.3.1

- Uitpakken van MSI zonder installatie opgelost: msiexec kreeg een verkeerd opgemaakte parameter TARGETDIR (met spaties in het pad) en toonde de help in plaats van te werken

## v9.3

- Nieuw tabblad "ISO-image": bouwt uit een map met schijfbestanden een ISO-image met het vereiste volumelabel (bijvoorbeeld TRAOD1). Voor oude games die vragen de schijf te plaatsen: de image wordt via rechtsklikken "Koppelen" aangekoppeld (Windows 10 en 11), verschijnt als dvd-station met dat label, en de game ziet de "schijf"
- De image wordt gemaakt zonder programma's van derden (ISO 9660 en Joliet: lange namen en Unicode, bestanden tot 4 GB)
- Vertaald in alle 34 talen

## v9.2

- Snelkoppeling op het bureaublad: na het bouwen vraagt Portabilizer of er een snelkoppeling moet worden gemaakt. Dubbelklikken erop start het programma vanuit de portable map
- Het pictogram van de snelkoppeling komt van het programma zelf; als de exe geen pictogram heeft, wordt een .ico in de buurt of het pictogram uit de autorun.inf van de schijf gebruikt
- De resultaatmap bevat Create_Shortcut.bat: als de map is verplaatst, voert u het uit en wordt de snelkoppeling opnieuw gemaakt. Het tabblad "Geschiedenis" heeft een knop "Snelkoppeling op bureaublad" voor al gebouwde mappen
- Opgelost: vensters "Openen"/"Opslaan" in portable programma's tonen niet meer "Location is not available". Launch.bat maakt nu de mappen Desktop, Downloads, Music, Pictures, Videos en Saved Games aan in Data (voorheen bestonden ze niet, en Windows opende het dialoogvenster juist daar). Voor al gebouwde mappen maakt u Launch.bat gewoon opnieuw met de modus "Alleen Launch.bat" of maakt u deze mappen handmatig in Data
- Vertaald in alle 34 talen

## v9.1

- Interfacetaal: een tabblad "Taal" (met een wereldbol), zoals in de instellingen van Windows: elke taal wordt getoond met zijn eigen naam en daaronder de naam in de taal van de interface. Het venster, de hints, het logboek, de dialoogvensters en de geschiedenis zijn vertaald. Bij het wisselen van taal start het venster opnieuw op; uw instellingen blijven behouden
- Talen: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Bij de eerste start wordt de taal van Windows gebruikt (als die tussen de vertaalde talen zit), anders Engels
- Het bestand portabilizer.log wordt nog steeds in het Russisch geschreven, wat het uitzoeken van fouten makkelijker maakt

## v9.0

- Bibliotheken hoeven niet meer geïnstalleerd te worden: het programma ziet welke een spel of app nodig heeft en stelt voor ze naast de exe te plaatsen (de bestanden zijn in Portabilizer ingebouwd)
- DirectX: juni 2010 en oudere releases 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) voor oude spellen
- Visual C++ 2010, 2012, 2013 en 2015-2022, OpenAL (samen met wrap_oal.dll)
- Cab-sets die het programma zelf niet kan lezen worden niet meer overgeslagen: het uitpakken wordt door expand.exe gedaan (Windows)
- De bibliotheekset wordt gebouwd met het script tools/collect_redist.bat

## v8.9

- Modus R: een gewone exe wordt niet meer gekopieerd maar verplaatst naar de map App. Op één schijf gaat dat direct en is er geen extra ruimte nodig (eerder was tijdens het werk twee keer zoveel ruimte nodig)
- Voor archieven en installatieprogramma's heeft modus R nog steeds ruimte nodig: ze worden eerst uitgepakt en pas daarna wordt de bron verwijderd. U kunt naar een andere schijf uitpakken via het veld "Naar"
- De hint en het bevestigingsvenster van modus R zijn bijgewerkt
- Pixelpotlood-pictogrammen (blauw voor de gewone versie, rood voor R) bij het thema "Klassiek (systeem)"; andere thema's houden gladde pictogrammen

## v8.8

- Updatecontrole: het programma controleert zelf GitHub Releases en meldt wanneer er een nieuwe versie is (uit te schakelen met het selectievakje op het tabblad "Versies")
- Werkt beter samen met Portabilizer Launcher: versies als lijst, beschrijving van wat er nieuw is, installatie met één klik

## v8.7

- Thema's: licht, donker, rode thema's voor modus R, kies uw eigen kleur
- Automatisch zoeken naar een geïnstalleerde 7-Zip
- DirectX-bibliotheken in het programma (er verschijnt een dialoogvenster als een spel ze mist)
- Starten zonder UAC-melding voor programma's die beheerdersrechten vragen
- Dubbele geheugenhint verwijderd
