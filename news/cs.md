# Co je nového v Portabilizeru

## v11.9

- Nové texty programu jsou přeloženy do všech jazyků rozhraní
- Okno Qt: popisky, tlačítka a dialogy, které zůstávaly v ruštině, se nyní překládají

## v11.8

- Okno Qt: Režim R (radikální) nyní funguje přímo v novém okně, staré není třeba otevírat. Verze se přepíná na kartě "Verze", okno zčervená a před smazáním zdroje se vyžádá potvrzení. Více složek nebo disků se zadává do pole "Soubor nebo složka" oddělených znakem " | " (v Režimu R tlačítko "Složka..." přidá složku do seznamu). Zástupce "Portabilizer (R)" otevře okno Qt rovnou v Režimu R
- Okno Qt: pozadí "Vlny" (měkké vlny jako u spořičů obrazovky na konzolích, bez začátku a konce; výchozí, lze přepnout na barevné skvrny). Tlačítko "Plný režim" se přesunulo z rohu okna na kartu "Vzhled" a nyní se jmenuje "Stará verze"
- Okno Qt: animované pozadí. Tlačítko "Přidat animovaný obrázek" (GIF, WebP, APNG); volitelně konec klipu plynule přejde do začátku, takže není vidět šev. Klip se načítá do paměti s limitem přibližně 256 MB
- Zástupce: po jeho vytvoření se obnoví ikony na ploše, a pokud se ho vytvořit nepodařilo, důvod se zapíše do protokolu
- Hry X-Ray z GOG: jazyk hry (dabing a texty) se umístí ze složky `languages` do `localization`, stejně jako to dělá instalátor. Bez toho hra padala při úvodu s černou obrazovkou
- Na konci práce protokol ukazuje, jak dlouho trvala jednotlivá fáze
- Rychlejší antivirová kontrola: samotný archiv se nekontroluje (to, co se z něj rozbalí, se zkontroluje dřív, než se z toho cokoli spustí) a již zkontrolovaná složka `Extracted_archive` se na konci nekontroluje znovu
- Hry X-Ray z instalátoru GOG: hra se hned po spuštění zavřela, protože `fsgame.ltx` nemá cesty k uloženým pozicím a protokolům (přidává je instalátor). Portabilizer je nyní přidává sám, předchozí soubor se uchová jako `fsgame.ltx.orig`. U již sestavené složky spusťte režim "Pouze Launch.bat"
- Připojení externího antiviru (MalwareTrace a další) přes protokol 1-10 popsaný v `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer mu posílá soubory (`--check <path> --json`), při výsledku "čisté" pokračuje, při "podezřelé" se pozastaví (otevřít antivirus / pokračovat na vlastní riziko / zastavit) a při hrozbě se zastaví. Pokud žádný antivirus není nebo podle protokolu neodpovídá, kontrola Microsoft Defenderem funguje jako dřív

## v11.7

- Archiv vydání nyní obsahuje složku `source` se zdrojovým kódem: pokud počítač zablokuje `Portabilizer.exe`, `Portabilizer.bat` sám spustí program přes Python (dřív hlásil, že chybí `portabilizer_v8.py`)
- Okno Qt: po změně jazyka se restartuje v Qt (dřív se otevřelo staré okno); seznam jazyků je čitelný s každým motivem
- Nové zaškrtávací pole "X-Ray: nahradit fsgame.ltx standardním" (v obou oknech, přepínač `--force-fsgame`): záložní řešení, když se hra nespustí kvůli cestám ve fsgame.ltx, které se mezi distribucemi liší. Předchozí soubor se uloží jako fsgame.ltx.orig, datová složka se vytvoří v App\\_appdata_
- Okno Qt: přibyly karty "Diagnostika", "Verze" (kontrola aktualizací), "Obraz ISO" a "Jazyk". Jazyk se nyní uplatní i v novém okně. Režim R a "Více disků" se otevírají tlačítkem "Plný režim"
- Hry X-Ray: pokud datová složka z `fsgame.ltx` (`$app_data_root$`: uložené pozice, protokoly, nastavení) neexistuje, Portabilizer ji vytvoří. Bez ní se hra hned po startu zavřela s chybou `assertion failed: path_exist($app_data_root$)`. U již sestavené složky spusťte režim "Pouze Launch.bat"
- Okno Qt: stejná nastavení jako v plném okně. "Vzhled": motivy (včetně vlastních a červených pro R), "Vlastní barva", velikost rozhraní, průhlednost okna, sladění barev s obrázkem. "Převodník": režim spouštění (UAC) a zaškrtávací pole (TGA na PNG, vypnutí optimalizací na celou obrazovku, odstranění nadbytečného, komprese NTFS). Nové popisky jsou zatím jen v ruštině
- Portabilizer.exe nyní otevírá nové okno Qt (PySide6 je zabudovaný v exe). Tlačítko "Plný režim" otevře staré okno se všemi kartami, odkud se přes "Vzhled" -> "Nové okno (Qt)" vrátíte zpět. Staré okno otevřete přímo přepínačem `--classic`; verze R se otevírá ve starém okně. Pokud se Qt nepodaří spustit, otevře se staré okno
- Nové okno Qt: karta "Historie" (opakovat, spustit, zástupce, smazání kopie a zdroje)
- Obrázek na pozadí ve starém okně nyní vyplní celé okno na šířku i na výšku (na okrajích se ořízne, přizpůsobí se změně velikosti), místo aby byl malý na bílé ploše
- Zkušební nové okno Qt (`Portabilizer-qt.bat`, vyžaduje PySide6): karty "Převodník" a "Vzhled", průsvitné prvky, vlastní obrázek nebo pohyblivé pozadí. Hlavním zůstává staré okno, nové zatím není součástí `Portabilizer.exe`
- "Vlastní barva": pozadí okna opravdu převezme zvolenou barvu, neutrální pozadí už není načervenalé
- "Vzhled" ve starém okně: velikost rozhraní, průhlednost okna, obrázek na pozadí se sladěním barev
- Nové popisky jsou zatím jen v ruštině
- Instalátory GOG, kde je hra v `-1.bin`, `-2.bin` (svazky RAR): v režimech "Auto" a "Pouze rozbalit" je Portabilizer rozbalí sám, bez spuštění instalátoru a bez práv správce
- Antivirová kontrola pomocí Microsoft Defenderu: před začátkem práce se zkontroluje zdrojový soubor (se svazky a `.bin`) nebo složka a po rozbalení se zkontroluje výsledek. Vnořený instalátor se zkontroluje před spuštěním
- Při nalezení hrozby můžete soubory smazat, dát do karantény (rozhoduje Defender) nebo po druhém potvrzení přesto pokračovat. Pokud kontrola selže, nepovažuje se to za "čisté": program se zeptá, zda pokračovat
- Na příkazovém řádku: `--on-threat=stop|delete|quarantine|continue` (výchozí `stop`, `continue` vyžaduje `--yes`) a `--unscanned-ok`
- Nové popisky jsou zatím jen v ruštině

## v11.6

- Hry X-Ray 1.5: výchozí ovládání se při sestavení zapíše do `_appdata_\user.ltx`, takže klávesy fungují hned, bez otevírání nastavení a klikání na "Výchozí". Ovládání, které jste si už nastavili, se nemění
- Drobné technické opravy a změny

## v11.5

- Repacky Inno Setup / ISDone: pokud ISDone zobrazil okno s chybou (například `Runtime error 202`), ale návratový kód zůstal nula, rozbalení se dřív považovalo za úspěšné: program si zapamatoval konfiguraci v `archives.cfg` a smazal pracovní složku. Nyní se takový běh považuje za neúspěšný a pracovní složka `ISDone_work` se ponechá k analýze
- Pokud Windows nedovolí spustit sestavený rozbalovač (WinError 5, "Access is denied"), protokol nyní místo nesrozumitelné chyby ukáže jasné vysvětlení: na počítačích se zásadou, která zakazuje spouštět nové a upravené programy, není rozbalení repacku ISDone možné. Přenosnou složku je třeba vytvořit na jiném počítači a přenést

## v11.4

- Hry na Unreal Engine v sestavení Development (exe v `Binaries\Win64` bez `-Shipping` v názvu) se nyní rozpoznávají stejně jako Shipping: `Launch.bat` spouští přímo exe projektu, ne kořenový spouštěč, který žádá o instalaci DirectX a Visual C++ do systému (slepá ulička na počítači bez práv správce)
- Pokud je zdrojem složka projektu Unreal a vedle ní leží složka `Engine`, Portabilizer vezme obě: složka projektu (s původním názvem) i `Engine` se objeví v `App`. Pokud vedle žádná `Engine` není, v protokolu a hlášení se objeví varování: bez ní se hra hned po spuštění zavře, proto vyberte kořen sestavení (složku obsahující `Engine` i složku projektu) nebo jeho archiv

## v11.3

- Heslo k archivům repacků Inno Setup / ISDone se najde automaticky: pokud jsou vedle instalátoru externí archivy (`.bin`) a chybí `archives.cfg`, Portabilizer vytáhne z instalátoru instalační skript pomocí `innounp`, najde v něm heslo a zapíše `archives.cfg` vedle instalátoru. Nalezené záložní varianty hesla se zapíší do protokolu. Rozbalování pak pokračuje samo
- Rozbalování repacků už neselhává kvůli paměti: nastavení srep `Memory` v `cls.ini` se nesnižuje (při 50% rozbalování selhávalo s chybou "broken compressed data")
- Jako zdroj lze použít hotovou složku s programem nebo hrou bez instalátoru: zkopíruje se do `App` s ukazatelem průběhu a možností zrušení, hlavní exe se najde jako obvykle (můžete zadat vlastní, včetně úplné cesty uvnitř složky). Složka s instalátorem se zpracovává jako dřív
- Vedle tlačítka "Více disků..." přibylo tlačítko "Vybrat složku...": složka se vybere k přenesení, místo aby se otevírala jako archiv
- Hry na enginu X-Ray 1.6 (s `xrRender_R4.dll`): pokud ještě neexistuje soubor s nastavením hry `_appdata_\user.ltx`, vytvoří se s rendererem DirectX 11. Starý renderer DirectX 9 na některých grafických kartách nezkompiluje shadery (ověřeno na integrované Intel UHD 630) a hra se zavře s chybou grafické karty. Existující `user.ltx` se nemění; pro kartu bez DirectX 10/11 v něm stačí nastavit `renderer renderer_r1`
- Text chybových oken rozbalovacího enginu je v protokolu opět čitelný: cyrilice se už nemění na otazníky

## v11.2

- Konfigurace archivů, která fungovala (`arc.ini`), se pamatuje v `archives.cfg`: příště se vyzkouší jako první a už nedochází ke zbytečným neúspěšným pokusům s chybovými okny
- Chybová okna rozbalovacího enginu se automaticky přečtou a zavřou a jejich text se zapíše do protokolu programu; při hlášení o nepodporované metodě komprese program sám přejde na další konfiguraci
- Sestavení vydání nyní vkládá do exe ještě jeden pomocný rozbalovací nástroj (`innounp.exe`), stejně jako se dřív vkládaly `innoextract.exe` a 7-Zip

## v11.1

- Pokud hře na starém enginu chybí soubor `fsgame.ltx` (instalační skript ho vytváří při instalaci, takže v rozbalené podobě chybí), Portabilizer vytvoří standardní v kořeni hry. Bez něj takové hry při startu padaly s `Cannot open file "fsgame.ltx"`. Uložené pozice a protokoly pak jdou do `App\_appdata_`, tedy dovnitř přenosné složky. Sada byla vyzkoušena na jedné hře; pokud máte skutečný soubor, dejte ho na místo vytvořeného
- Chytřejší výběr hlavního exe ve složce s tuctem souborů: přednost má exe, jehož název odpovídá názvu programu; existují-li 32bitová i 64bitová kopie, vezme se 64bitová; editory, konfigurátory a servery jdou na konec fronty. O výběr budete požádáni, jen když jsou kandidáti opravdu rovnocenní
- Složky `redist`, `prereq`, `directx` a podobné se považují za servisní: instalátory v nich (například `D3D11Install.exe` ve verzích ze Steamu) se nepovažují za hru a uvedou se v hlášení o systémových součástech
- Testovací utility (`testapp`) a soubory exe ze složek `dedicated`, `server`, `editor` jdou na konec fronty: u her s několika soubory exe v `bin` se hlavní vybere bez dalších otázek
- Kontrola částí instalátoru Inno (`name-1.bin`, `name-2.bin`…): chybějící, prázdné a neúplně stažené části se před začátkem rozbalování vyjmenují v protokolu
- Pokud se v `App` najdou instalátory systémových součástí (Visual C++, PhysX, DirectX, OpenAL, .NET), vedle výsledku se vytvoří `Install_redist.bat`: nainstaluje je tiše jeden po druhém (jednou, jako správce, na počítači se hrou)

## v11.0

- Panel doporučení už po selhání nemlčí: má rady pro případy "instalátor nebyl na discích nalezen" a "instalace selhala", a pokud hotová rada neexistuje, panel to řekne a odkáže na protokol
- Po přenesení program sdělí, zda jsou v `App` instalátory systémových součástí (PhysX, Visual C++, DirectX, .NET): je třeba je jednou nainstalovat na počítači, na kterém budete hrát, a to vyžaduje práva správce
- Archiv, který neobsahuje program ani instalátor, jen obrazy disků (`.iso`), se nyní zpracuje jako sada herních disků: obrazy se rozbalí v pořadí čísel a prohledají se kvůli instalátoru. Dřív takový archiv skončil chybou "Hlavní exe nenalezeno"
- Zaškrtávací pole "Vypnout optimalizace na celou obrazovku (staré hry)" (`--nofso` na příkazovém řádku): staré hry ve Windows 10/11 s ním už nečernají ani neblikají. `Launch.bat` nastaví hře vrstvu kompatibility jen po dobu běhu, registr se nemění a práva správce nejsou potřeba. Pokud exe používá DirectDraw nebo Direct3D 8, v protokolu a doporučeních se objeví rada pole zapnout
- InstallShield: podsložka pro skupiny typu `Common<Name>` se nyní odvozuje ze struktury kabinetů (prázdná složka nejvyšší úrovně s tímto názvem), nejen pro dvě známé skupiny. Skript `setup.inx` je šifrovaný, jde tedy o odhad: program to poznamená do protokolu. Známé `CommonBundles` a `CommonSettings` fungují jako dřív
- Do všech jazyků programu bylo přeloženo 110 nových frází (rady při selhání, hlášení po přenesení, pole kompatibility, režim "Více disků", komprese NTFS a další). Dřív se zobrazovaly rusky
- Z repozitáře byly odstraněny soubory `.pyc` a složky `__pycache__` a přidán `.gitignore`: mezipaměť Pythonu se už nedostane do commitů
- Řádky nastavení na kartě "Převodník" (režim, spouštění, zaškrtávací pole) se v úzkém okně zalomí na nový řádek: dřív byla některá pole oříznutá a nebyla vidět

## v10.9

- Technické změny

## v10.8

- Záložní soubory `Portabilizer.bat` a `Portabilizer (R).bat` jsou chytřejší. Spouštějí `Portabilizer.exe`, a pokud ho počítač zablokuje (`Access is denied` na školních a pracovních počítačích), oznámí to a sami otevřou Portabilizer přes Python. K tomu je potřeba nainstalovaný Python s Tkinter a `portabilizer_v8.py` vedle nich, v podsložce `source`, v `..\source` nebo o úroveň výš (spouštěč si zdroje sám umístí do `source`)
- `build.bat` a proces vydání berou tyto soubory bat z `assets\bat`, takže `dist` i archiv obsahují stejné soubory
- Opravena verze v programu: vydání 10.7 bylo sestaveno s číslem 10.6

## v10.7

- Technické změny

## v10.6

- Technické změny

## v10.5

- Chyba 7-Zip "Cannot create symbolic link" (archivy z macOS/Linux) už nezastaví rozbalování, pokud je jedinou příčinou selhání: Windows bez práv správce takové odkazy nevytváří, ale ostatní soubory se rozbalí a to stačí
- Záložní spuštění: `Portabilizer.bat` a `Portabilizer (R).bat` nyní leží vedle `Portabilizer.exe`. Na některých omezených počítačích (například pracovních) se exe po poklepání neotevře, ale přes bat ano

## v10.4

- Nový typ instalátoru: disk InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Soubory se čtou přímo z kabinetů, bez spuštění instalátoru a bez práv správce; u každého souboru se kontroluje MD5. Z disku se bere jen hra (bez DirectX, Adobe Reader, TeamSpeak a jiných jazyků), instalátory jako PhysX se uloží do `App\_redist` a nainstalují se jednou na herním počítači

## v10.3

- Hry na discích a nové typy instalátorů: hra na několika discích v jedné úloze tlačítkem "Více disků..." vedle pole "Soubor". Přidávejte složky, archivy (zip, 7z, rar) a obrazy iso po jednom, na pořadí nezáleží. Disky se rozloží do pracovní složky pod latinskými názvy (Disc1, Disc2...), což odstraňuje chybu 1311 způsobenou cyrilicí v cestách. Zdrojové složky se nemění (pracovní kopie se vytváří pevnými odkazy). Instalátor s tabulkou disků se najde automaticky, soubory .cab druhého disku se připojí automaticky; po úspěšném sestavení se pracovní kopie smaže
- Pro každý disk se sestaví obraz `Discs\<label>.iso`, jmenovky svazků (TRAOD1, TRAOD2) se berou z instalátoru, ne z názvů složek
- Herní disk bez jmenovky svazku v msi se pozná podle Setup.exe/AutoRun.exe vedle msi; diskové msi se hledá dřív než běžný instalátor. Jediná složka (herní disk) v poli "Soubor" se zpracuje stejně jako jeden disk
- Soubory nastavení, které instalátor zapisuje příkazy INI (tabulka IniFile), se vytvářejí při převodu disku. U jedné hry je to `Locale.ini`: bez něj se hra zavřela s chybou `Failed to load 'Locale.ini'`. Klíč registru pro `Registry\keys.txt` se bere z `SOFTWARE\...`, ne z přidružení souborů
- Nový typ: instalátor Relic (gameInst.exe + Data\Install.lua). Hra se rozloží přímo z Data podle seznamu instalátoru (soubory a .zip), bez 8 GB kopie disku a bez spuštění gameInst.exe; u každého souboru se kontroluje MD5. Zapíše se registr (HKCU) a přidá se běhové prostředí VC++ 2005 SP1. Funguje to i pro disk uvnitř archivu: soubory se přesunou (po kontrole MD5), potřebné volné místo odpovídá přibližně velikosti hry. Produktový klíč není součástí obrazu; pokud hra vyžaduje online aktivaci na serverech Relic, které už neexistují, obsah může zůstat zamčený
- DirectX a Visual C++: Visual C++ 2005 a 2008 (side-by-side): program přečte manifest exe, zjistí, která verze Microsoft.VC80/VC90 CRT nebo OpenMP je potřeba, a pokud v systému (WinSxS) není, umístí vhodnou sadu ze složky dx vedle hry. Práva správce nejsou potřeba. Pokud požadovaná verze není k dispozici, protokol a poznámky uvedou, která to je. Zabudováno: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) a k nim OpenMP
- Nové moduly pzp_lzx.py a pzp_cab.py: čtení souborů cab s kompresí LZX (balíčky vcredist, msi, exe) v čistém Pythonu. tools/collect_sxs.py shromažďuje sady z vcredist_*.exe, msi, modulů sloučení a zip do složky dx: chcete-li přidat další verzi, předejte mu požadovaný vcredist
- Chybějící knihovny DirectX/VC++ se hledají nejen v exe, ale i v souborech dll vedle něj (v jedné hře potřebuje `d3dx9_30.dll` dll enginu). DX_fix.bat zohledňuje bitovou verzi hry (x86/x64) a vkládá jen chybějící knihovny (dřív vždy bral x64 a kopíroval všech 101 souborů, což rozbíjelo 32bitové hry)
- Složka dx se hledá i vedle Portabilizer.exe, nejen uvnitř exe; build.bat upozorní, pokud dx nenajde
- Režim R a velikost výsledku: Režim R funguje se složkami a několika disky. Po ověřeném úspěchu se smažou zdrojové složky a soubory (u archivů všechny svazky) a dočasné kopie. Kořen disku a uživatelské složky (Downloads, Desktop, Documents) se nikdy nemažou. V Režimu R se disk Relic nekopíruje, ale přesune do App. Popis na kartě "Verze" a nápověda v potvrzovacím okně byly aktualizovány
- Dvě volitelná zaškrtávací pole na hlavní kartě (ve výchozím stavu vypnutá, volba se pamatuje). "Odstranit nadbytečné": odstraní z App instalátory VC++/DirectX/.NET, odinstalátory, servisní soubory msi a soubory Readme v jiných jazycích (angličtina zůstává), herní data se nemění. "Komprimovat složku pomocí NTFS": compact /c, pro hru průhledné, práva správce nejsou potřeba; mimo NTFS se přeskočí
- Ostatní: snímky obrazovky ze hry: zaškrtávací pole "Snímky ze hry: TGA na PNG po ukončení" (ve výchozím stavu vypnuté). Převod proběhne až po ukončení hry, jen pro snímky této hry, originály se zachovají, s limitem 60 sekund. Vypne se smazáním `Screenshots_PNG.txt` vedle Launch.bat
- build.bat: pokud se Python nenajde a složka python_installer (nebo tools, nebo vedle build.bat) obsahuje instalátor python-*.exe, sestavení nabídne jeho instalaci pro aktuálního uživatele bez práv správce. Hotový Portabilizer.exe Python nepotřebuje. Samotný instalátor není součástí repozitáře

## v10.2

- Hry na discích: jako hlavní exe se místo `Launcher.exe` vybere opravené sestavení hry (TRAOD_P4.exe): bez práv správce se spouštěč potichu zavře a Launch.bat "nic neudělal"
- Obraz disku `Discs\<label>.iso` se nyní vytvoří i tehdy, když byla hra uvnitř archivu (dřív se přeskakoval, protože složka instalátoru byla uvnitř výstupní složky)

## v10.1

- Vícediskové instalátory: chybějící soubory `.cab` (podle tabulky Media, například `Release.cab` a `Common.cab` z disku 2) se hledají vedle, v sousedních složkách a uvnitř archivu a automaticky se připojí k instalátoru; pokud soubor chybí, protokol jasně řekne, který je potřeba a na kterém disku je
- ZIP/archiv s několika složkami disků (`диск 1`, `диск 2`) se zpracuje jako jedna úloha: instalátor z archivu s diskovou hrou už nenahradí `Launcher.exe` z disku

## v10.0

- Převod her na discích. Pokud jste vybrali instalátor `.msi` staré hry z disku, Portabilizer nyní sám udělá toto:
- přečte jeho tabulky (jmenovky disků `TRAOD1`/`TRAOD2`, záznamy registru, složky "z disku");
- přesune soubory "z disku" (například `Data\Audio`) do složky hry bez kopírování (neplýtvá se místem);
- vytvoří `Registry\<game>.reg` s nastavením, které dřív zapisoval instalátor (do uživatelského registru, práva správce nejsou potřeba), a `keys.txt`, aby se nastavení hry zachovalo;
- sestaví obraz prvního disku `Discs\<label>.iso` ze složky s instalátorem (pokud obsahuje `Data`); Launch.bat ho před spuštěním připojí a potom odpojí;
- použije na exe ověřené opravy kompatibility (nyní: video VMR9 jako výchozí pro jeden starý engine, bez čehož hra ve Windows 10/11 padá při úvodu); originál se uloží jako `.bak`
- Pokud instalátor není (hotová složka hry), protokol ukáže informace o exe: které klíče registru čte a zda kontroluje přítomnost disku
- Opraveno: `{ROOT}` v `.reg` se nahrazoval jednoduchými zpětnými lomítky (`.reg` potřebuje dvojitá); uložená nastavení se nyní načítají před hlavními soubory `.reg`, takže cesty zůstávají po přesunutí složky správné
- Poznámky k převodu disků: `docs/AoD_notes.md`

## v9.4

- Staré diskové hry: pracovní složka při spuštění. Pokud je exe v `bin` a vedle `bin` je `data`, Launch.bat spustí hru z kořene instalace (jinak nenajde svá data a při načítání spadne)
- Složka `Discs` vedle Launch.bat: obrazy `*.iso` z ní se před spuštěním připojí a po ukončení programu odpojí (jako "Připojit" v Průzkumníkovi, práva správce nejsou potřeba)
- Složka `Registry` vedle Launch.bat: soubory `*.reg` se před spuštěním načtou do uživatelského registru (`{ROOT}` v nich se nahradí cestou k přenosné složce); klíče z `Registry\keys.txt` se po ukončení uloží do `Registry\saved` a příště se načtou
- K tomu se vytváří `Portable.ps1`; bez složek `Discs` a `Registry` funguje Launch.bat jako dřív

## v9.3.5

- Hlavní exe: servisní pomocníci InstallShield (_ISDel.exe a podobné) se už nevybírají jako program

## v9.3.4

- MSI: před rozbalením se zkontroluje, které nekomprimované soubory vedle msi chybí (například ne všechny soubory druhého disku). Takové soubory se přeskočí, vše ostatní se rozbalí; seznam přeskočených souborů se zapíše do protokolu

## v9.3.3

- MSI: soubory součásti DirectX9 (složka DirectX9 na disku) se při rozbalování přeskakují, s nimi msiexec selhával s chybou 1309

## v9.3.2

- Balíčky MSI, které potřebují engine InstallScript (isscript.msi, vyžadují se práva správce): extrakce bez instalace se nyní zopakuje na dočasné kopii balíčku bez akcí InstallScript. msiexec.log zůstává ve složce s výsledkem

## v9.3.1

- Opravena extrakce MSI bez instalace: msiexec dostával nesprávně naformátovaný parametr TARGETDIR (s mezerami v cestě) a místo práce zobrazil nápovědu

## v9.3

- Nová karta "Obraz ISO": sestaví ze složky se soubory disku obraz ISO s požadovanou jmenovkou svazku (například TRAOD1). Pro staré hry, které chtějí vložit disk: obraz se připojí pravým tlačítkem přes "Připojit" (Windows 10 a 11), objeví se jako jednotka DVD s touto jmenovkou a hra "disk" vidí
- Obraz se vytváří bez programů třetích stran (ISO 9660 a Joliet: dlouhé názvy a Unicode, soubory do 4 GB)
- Přeloženo do všech 34 jazyků

## v9.2

- Zástupce na ploše: po sestavení se Portabilizer zeptá, zda vytvořit zástupce. Poklepáním na něj se program spustí z přenosné složky
- Ikona zástupce se bere ze samotného programu; pokud exe ikonu nemá, použije se blízký .ico nebo ikona z autorun.inf disku
- Ve složce s výsledkem je Create_Shortcut.bat: pokud jste složku přesunuli, spusťte ho a zástupce se vytvoří znovu. Karta "Historie" má tlačítko "Zástupce na ploše" pro již sestavené složky
- Opraveno: okna "Otevřít"/"Uložit" v přenosných programech už nezobrazují "Umístění není k dispozici". Launch.bat nyní vytváří v Data složky Desktop, Downloads, Music, Pictures, Videos a Saved Games (dřív neexistovaly a Windows otevíral dialog právě tam). U již sestavených složek stačí znovu vytvořit Launch.bat režimem "Pouze Launch.bat" nebo tyto složky v Data vytvořit ručně
- Přeloženo do všech 34 jazyků

## v9.1

- Jazyk rozhraní: karta „Jazyk“ (se zeměkoulí), stejně jako v nastavení Windows: každý jazyk je zobrazen svým vlastním názvem a pod ním jeho název v jazyce rozhraní. Okno, nápovědy, log, dialogy i historie jsou přeloženy. Po změně jazyka se okno restartuje, vaše nastavení zůstanou zachována
- Jazyků: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Při prvním spuštění se použije jazyk Windows (pokud je mezi přeloženými), jinak angličtina
- Soubor portabilizer.log se stále zapisuje rusky, což usnadňuje hledání chyb

## v9.0

- Není třeba instalovat knihovny: program sám pozná, které hra nebo aplikace potřebuje, a nabídne je umístit vedle exe (soubory jsou součástí Portabilizeru)
- DirectX: vydání June 2010 a starší vydání 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) pro staré hry
- Visual C++ 2010, 2012, 2013 a 2015-2022, OpenAL (spolu s wrap_oal.dll)
- Sady Cab, které program neumí přečíst sám, se už nepřeskakují: rozbalení zajistí expand.exe (Windows)
- Sada knihoven se sestavuje skriptem tools/collect_redist.bat

## v8.9

- Režim R: běžný exe se už nekopíruje, ale přesouvá do složky App. Na jednom disku je to okamžité a nepotřebuje místo navíc (dříve bylo během práce potřeba dvojnásobné místo)
- U archivů a instalátorů Režim R stále potřebuje místo: nejprve se rozbalí a teprve poté se zdroj smaže. Rozbalit lze na jiný disk pomocí pole „Kam“
- Nápověda a potvrzovací okno Režimu R byly aktualizovány
- Pixelové ikony pera (modré pro běžnou verzi, červené pro R) s motivem „Klasické (systémové)“; ostatní motivy mají hladké ikony

## v8.8

- Kontrola aktualizací: program sám kontroluje GitHub Releases a oznámí, že vyšla nová verze (lze vypnout zaškrtávátkem na kartě „Verze“)
- Lepší spolupráce s Portabilizer Launcher: verze v seznamu, popis „co je nového“, instalace jedním kliknutím

## v8.7

- Motivy: světlý, tmavý, červené motivy pro Režim R, volba vlastní barvy
- Automatické vyhledání nainstalovaného 7-Zip
- Knihovny DirectX uvnitř programu (pokud je hře chybí, zobrazí se dialog)
- Spuštění bez výzvy UAC pro programy, které žádají práva správce
- Odstraněna duplicitní nápověda o paměti
