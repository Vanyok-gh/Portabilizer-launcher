# Co nowego w Portabilizer

## v11.9

- Nowe teksty programu przetłumaczono na wszystkie języki interfejsu
- Okno Qt: etykiety, przyciski i okna dialogowe, które pozostawały po rosyjsku, są teraz tłumaczone

## v11.8

- Okno Qt: tryb R (radykalny) działa teraz bezpośrednio w nowym oknie, nie trzeba otwierać starego. Wersję przełącza się na karcie "Wersje", okno robi się czerwone, a przed usunięciem źródła wymagane jest potwierdzenie. Kilka folderów lub płyt wpisuje się w polu "Plik lub folder", rozdzielając je znakiem " | " (w trybie R przycisk "Folder..." dodaje folder do listy). Skrót "Portabilizer (R)" otwiera okno Qt od razu w trybie R
- Okno Qt: tło "Fale" (łagodne fale jak w wygaszaczach ekranu konsol, bez początku i końca; domyślne, można przełączyć na plamy koloru). Przycisk "Tryb pełny" przeniesiono z rogu okna na kartę "Wygląd" i nazywa się teraz "Stara wersja"
- Okno Qt: animowane tło. Przycisk "Dodaj animowany obraz" (GIF, WebP, APNG); opcjonalnie koniec klipu płynnie przechodzi w początek, tak że nie widać łączenia. Klip jest wczytywany do pamięci z limitem około 256 MB
- Skrót: ikony pulpitu są odświeżane po jego utworzeniu, a jeśli nie udało się go utworzyć, powód jest zapisywany w logu
- Gry X-Ray z GOG: język gry (dubbing i teksty) jest przenoszony z `languages` do `localization`, tak jak robi to instalator. Bez tego gra zawieszała się na intrze z czarnym ekranem
- Po zakończeniu pracy log pokazuje, ile trwał każdy etap
- Szybsze skanowanie antywirusowe: samo archiwum nie jest skanowane (skanowane jest to, co zostanie z niego rozpakowane, zanim cokolwiek zostanie uruchomione), a już przeskanowany `Extracted_archive` nie jest skanowany ponownie na końcu
- Gry X-Ray z instalatora GOG: gra zamykała się tuż po uruchomieniu, ponieważ w `fsgame.ltx` brakuje ścieżek zapisów i logów (dodaje je instalator). Portabilizer dodaje je teraz sam, poprzedni plik zostaje zachowany jako `fsgame.ltx.orig`. Dla już zbudowanego folderu uruchom tryb "Tylko Launch.bat"
- Podłączanie zewnętrznego antywirusa (MalwareTrace i innych) przez protokół 1-10, opisany w `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer wysyła mu pliki (`--check <path> --json`), kontynuuje przy "czysto", wstrzymuje się przy "podejrzane" (otwórz antywirusa / kontynuuj na własne ryzyko / zatrzymaj) i zatrzymuje się przy zagrożeniu. Jeśli nie ma antywirusa lub nie odpowiada on zgodnie z protokołem, skanowanie Microsoft Defender działa jak dotąd

## v11.7

- Archiwum wydania zawiera teraz folder `source` z kodem źródłowym: jeśli komputer blokuje `Portabilizer.exe`, `Portabilizer.bat` sam uruchamia program przez Python (wcześniej informował, że brakuje `portabilizer_v8.py`)
- Okno Qt: po zmianie języka uruchamia się ponownie w Qt (wcześniej otwierało się stare okno); lista języków jest czytelna w każdym motywie
- Nowe pole wyboru "X-Ray: zastąp fsgame.ltx standardowym" (w obu oknach, przełącznik `--force-fsgame`): wyjście awaryjne, gdy gra nie uruchamia się z powodu ścieżek w fsgame.ltx, które różnią się między dystrybucjami. Poprzedni plik jest zapisywany jako fsgame.ltx.orig, folder danych jest tworzony w App\\_appdata_
- Okno Qt: dodano karty "Diagnostyka", "Wersje" (sprawdzanie aktualizacji), "Obraz ISO" i "Język". Język działa teraz także w nowym oknie. Tryb R i "Kilka płyt" otwiera się przyciskiem "Tryb pełny"
- Gry X-Ray: jeśli folder danych z `fsgame.ltx` (`$app_data_root$`: zapisy, logi, ustawienia) nie istnieje, Portabilizer go tworzy. Bez niego gra zamykała się tuż po starcie z błędem `assertion failed: path_exist($app_data_root$)`. Dla już zbudowanego folderu uruchom tryb "Tylko Launch.bat"
- Okno Qt: te same ustawienia co w pełnym oknie. "Wygląd": motywy (w tym własne i czerwone dla R), "Własny kolor", rozmiar interfejsu, przezroczystość okna, dopasowanie kolorów do obrazu. "Konwerter": tryb uruchamiania (UAC) i pola wyboru (TGA na PNG, wyłączenie optymalizacji pełnoekranowych, usuwanie zbędnych rzeczy, kompresja NTFS). Nowe napisy są na razie tylko po rosyjsku
- Portabilizer.exe otwiera teraz nowe okno Qt (PySide6 jest wbudowany w exe). Przycisk "Tryb pełny" otwiera stare okno ze wszystkimi kartami, skąd "Wygląd" -> "Nowe okno (Qt)" przenosi z powrotem. Aby od razu otworzyć stare okno: przełącznik `--classic`; wersja R otwiera się w starym oknie. Jeśli Qt się nie uruchomi, otwiera się stare okno
- Nowe okno Qt: karta "Historia" (powtórzenie, uruchomienie, skrót, usuwanie kopii i źródła)
- Obraz tła w starym oknie wypełnia teraz całe okno na szerokość i wysokość (przycinany na krawędziach, dostosowywany przy zmianie rozmiaru), zamiast wyświetlać się jako mały na białym
- Próbne nowe okno Qt (`Portabilizer-qt.bat`, wymaga PySide6): karty "Konwerter" i "Wygląd", półprzezroczyste elementy, własny obraz lub ruchome tło. Stare okno pozostaje głównym, nowe nie jest jeszcze dołączone do `Portabilizer.exe`
- "Własny kolor": tło okna naprawdę przyjmuje wybrany kolor, neutralne tło nie jest już czerwonawe
- "Wygląd" w starym oknie: rozmiar interfejsu, przezroczystość okna, obraz tła z dopasowaniem kolorów
- Nowe napisy są na razie tylko po rosyjsku
- Instalatory GOG, w których gra znajduje się w `-1.bin`, `-2.bin` (wolumeny RAR): w trybach "Auto" i "Tylko rozpakowanie" Portabilizer rozpakowuje je sam, bez uruchamiania instalatora i bez praw administratora
- Skanowanie antywirusowe przez Microsoft Defender: przed rozpoczęciem pracy skanowany jest plik źródłowy (z wolumenami i `.bin`) lub folder, a po rozpakowaniu skanowany jest wynik. Zagnieżdżony instalator jest skanowany przed uruchomieniem
- Przy zagrożeniu można usunąć pliki, przenieść je do kwarantanny (decyduje Defender) lub mimo to kontynuować po drugim potwierdzeniu. Jeśli skanowanie się nie powiedzie, nie liczy się to jako "czysto": program pyta, czy kontynuować
- W wierszu poleceń: `--on-threat=stop|delete|quarantine|continue` (domyślnie `stop`, `continue` wymaga `--yes`) oraz `--unscanned-ok`
- Nowe napisy są na razie tylko po rosyjsku

## v11.6

- Gry X-Ray 1.5: domyślne sterowanie jest zapisywane w `_appdata_\user.ltx` podczas budowania, więc klawisze działają od razu, bez wchodzenia w ustawienia i klikania "Domyślne". Już skonfigurowane sterowanie nie jest zmieniane
- Drobne poprawki i zmiany techniczne

## v11.5

- Repacki Inno Setup / ISDone: jeśli ISDone pokazywał okno błędu (na przykład `Runtime error 202`), ale kod wyjścia pozostawał zerem, rozpakowanie uznawano za udane: program zapamiętywał konfigurację w `archives.cfg` i usuwał folder roboczy. Teraz takie uruchomienie liczy się jako nieudane, a folder roboczy `ISDone_work` zostaje zachowany do analizy
- Jeśli Windows nie pozwala uruchomić zbudowanego rozpakowywacza (WinError 5, "Access is denied"), log pokazuje teraz jasne wyjaśnienie zamiast niezrozumiałego błędu: na komputerach z zasadą zabraniającą uruchamiania nowych i zmodyfikowanych programów rozpakowanie repacka ISDone jest niemożliwe. Folder przenośny trzeba utworzyć na innym komputerze i przenieść

## v11.4

- Gry Unreal Engine w kompilacji Development (exe w `Binaries\Win64` bez `-Shipping` w nazwie) są teraz rozpoznawane tak samo jak Shipping: `Launch.bat` uruchamia bezpośrednio exe projektu, a nie launcher z katalogu głównego, który prosi o zainstalowanie DirectX i Visual C++ w systemie (ślepy zaułek na komputerze bez praw administratora)
- Jeśli źródłem jest folder projektu Unreal, a obok leży folder `Engine`, Portabilizer bierze oba: folder projektu (z oryginalną nazwą) i `Engine` pojawiają się w `App`. Jeśli obok nie ma `Engine`, w logu i raporcie pojawia się ostrzeżenie: bez niego gra zamyka się tuż po uruchomieniu, więc wybierz katalog główny kompilacji (folder zawierający zarówno `Engine`, jak i folder projektu) lub jego archiwum

## v11.3

- Hasło do archiwów repacków Inno Setup / ISDone jest znajdowane automatycznie: jeśli obok instalatora są zewnętrzne archiwa (`.bin`) i nie ma `archives.cfg`, Portabilizer wyodrębnia z instalatora skrypt instalacji za pomocą `innounp`, znajduje w nim hasło i zapisuje `archives.cfg` obok instalatora. Znalezione zapasowe warianty hasła są zapisywane w logu. Rozpakowywanie przebiega dalej samo
- Rozpakowywanie repacków nie kończy się już błędem z powodu pamięci: ustawienie `Memory` programu srep w `cls.ini` nie jest obniżane (przy 50% rozpakowywanie kończyło się błędem "broken compressed data")
- Jako źródła można użyć gotowego folderu z programem lub grą, bez instalatora: jest on kopiowany do `App` z paskiem postępu i możliwością anulowania, główny exe jest znajdowany jak zwykle (można wskazać własny, także pełną ścieżką wewnątrz folderu). Folder z instalatorem jest przetwarzany jak dotąd
- Obok "Kilka płyt..." dodano przycisk "Wybierz folder...": folder jest wybierany do przeniesienia, a nie otwierany jako archiwum
- Gry na silniku X-Ray 1.6 (z `xrRender_R4.dll`): jeśli nie ma jeszcze pliku ustawień gry `_appdata_\user.ltx`, tworzony jest taki z rendererem DirectX 11. Stary renderer DirectX 9 nie potrafi skompilować shaderów na niektórych kartach graficznych (sprawdzone na zintegrowanej Intel UHD 630) i gra zamyka się z błędem karty graficznej. Istniejący `user.ltx` nie jest zmieniany; dla karty bez DirectX 10/11 wystarczy ustawić w nim `renderer renderer_r1`
- Tekst okien błędów silników rozpakowujących jest znów czytelny w logu: cyrylica nie zamienia się już w znaki zapytania

## v11.2

- Konfiguracja archiwum, która zadziałała (`arc.ini`), jest zapamiętywana w `archives.cfg`: następnym razem jest próbowana jako pierwsza i nie ma już zbędnych nieudanych prób z oknami błędów
- Okna błędów silników rozpakowujących są automatycznie odczytywane i zamykane, ich tekst trafia do logu programu; przy komunikacie o nieobsługiwanej metodzie kompresji program sam przechodzi do następnej konfiguracji
- Kompilacja wydania wbudowuje teraz w exe jeszcze jedno pomocnicze narzędzie rozpakowujące (`innounp.exe`), tak jak wcześniej wbudowywane były `innoextract.exe` i 7-Zip

## v11.1

- Jeśli gra na starym silniku nie ma pliku `fsgame.ltx` (tworzy go skrypt instalatora podczas instalacji, więc w postaci rozpakowanej go brakuje), Portabilizer tworzy standardowy w katalogu głównym gry. Bez niego takie gry zawieszały się przy starcie z komunikatem `Cannot open file "fsgame.ltx"`. Zapisy i logi trafiają wtedy do `App\_appdata_`, czyli do wnętrza folderu przenośnego. Zestaw przetestowano na jednej grze; jeśli masz prawdziwy plik, wstaw go w miejsce utworzonego
- Mądrzejszy wybór głównego exe w folderze z kilkunastoma plikami: pierwszeństwo ma exe, którego nazwa zgadza się z nazwą programu; gdy są kopie 32-bitowe i 64-bitowe, brana jest 64-bitowa; edytory, konfiguratory i serwery trafiają na koniec kolejki. Pytanie o wybór pojawia się tylko wtedy, gdy kandydaci są naprawdę równorzędni
- Foldery `redist`, `prereq`, `directx` i podobne są traktowane jako foldery pomocnicze: instalatory w nich (na przykład `D3D11Install.exe` w wersjach Steam) nie są brane za grę i są wymienione w raporcie o składnikach systemowych
- Narzędzia testowe (`testapp`) oraz pliki exe z folderów `dedicated`, `server`, `editor` trafiają na koniec kolejki: w grach z kilkoma plikami exe w `bin` główny jest wybierany bez dodatkowych pytań
- Sprawdzanie części instalatora Inno (`name-1.bin`, `name-2.bin`…): brakujące, puste i częściowo pobrane części są wymieniane w logu przed rozpoczęciem rozpakowywania
- Jeśli w `App` znajdą się instalatory składników systemowych (Visual C++, PhysX, DirectX, OpenAL, .NET), obok wyniku tworzony jest `Install_redist.bat`: instaluje je po cichu jeden po drugim (raz, jako administrator, na komputerze z grą)

## v11.0

- Panel zaleceń nie milczy już po niepowodzeniu: są wskazówki dla przypadków "nie znaleziono instalatora na płytach" i "instalacja nie powiodła się", a jeśli nie ma gotowej wskazówki, panel o tym informuje i odsyła do logu
- Po przeniesieniu program informuje, czy w `App` są instalatory składników systemowych (PhysX, Visual C++, DirectX, .NET): trzeba je raz zainstalować na komputerze, na którym będziesz grać, a to wymaga praw administratora
- Archiwum, które nie zawiera ani programu, ani instalatora, tylko obrazy płyt (`.iso`), jest teraz traktowane jako zestaw płyt z grą: obrazy są rozpakowywane w kolejności numerów i przeszukiwane pod kątem instalatora. Wcześniej takie archiwum kończyło się błędem "Nie znaleziono głównego exe"
- Pole wyboru "Wyłącz optymalizacje pełnoekranowe (stare gry)" (`--nofso` w wierszu poleceń): dzięki niemu stare gry w Windows 10/11 nie robią się już czarne i nie migoczą. `Launch.bat` ustawia warstwę zgodności dla gry tylko na czas jej działania, rejestr nie jest zmieniany i nie są potrzebne prawa administratora. Jeśli exe używa DirectDraw lub Direct3D 8, w logu i zaleceniach pojawia się wskazówka, by to włączyć
- InstallShield: podfolder dla grup takich jak `Common<Name>` jest teraz wyprowadzany ze struktury cabinetu (pusty folder najwyższego poziomu o tej nazwie), a nie tylko dla dwóch znanych grup. Skrypt `setup.inx` jest zaszyfrowany, więc to domysł: program odnotowuje to w logu. Znane `CommonBundles` i `CommonSettings` działają jak dotąd
- 110 nowych fraz przetłumaczono na wszystkie języki programu (wskazówki przy błędach, raport po przeniesieniu, pole zgodności, tryb "Kilka płyt", kompresja NTFS i inne). Wcześniej były wyświetlane po rosyjsku
- Pliki `.pyc` i foldery `__pycache__` usunięto z repozytorium i dodano `.gitignore`: pamięć podręczna Python nie trafia już do commitów
- Wiersze ustawień na karcie "Konwerter" (tryb, uruchamianie, pola wyboru) zawijają się do nowej linii, gdy okno jest wąskie: wcześniej niektóre pola były ucięte i niewidoczne

## v10.9

- Zmiany techniczne

## v10.8

- Zapasowe pliki `Portabilizer.bat` i `Portabilizer (R).bat` stały się mądrzejsze. Uruchamiają `Portabilizer.exe`, a jeśli komputer go blokuje (`Access is denied` na komputerach szkolnych i służbowych), informują o tym i same otwierają Portabilizer przez Python. Wymaga to zainstalowanego Python z Tkinter oraz `portabilizer_v8.py` obok nich, w podfolderze `source`, w `..\source` lub poziom wyżej (launcher sam umieszcza źródła w `source`)
- `build.bat` i proces wydawania biorą te pliki bat z `assets\bat`, więc `dist` i archiwum zawierają identyczne pliki
- Poprawiono wersję w programie: wydanie 10.7 zbudowano z numerem 10.6

## v10.7

- Zmiany techniczne

## v10.6

- Zmiany techniczne

## v10.5

- Błąd 7-Zip "Cannot create symbolic link" (archiwa z macOS/Linux) nie przerywa już rozpakowywania, jeśli jest jedyną przyczyną niepowodzenia: Windows bez praw administratora nie tworzy takich dowiązań, ale pozostałe pliki są rozpakowywane i to wystarczy
- Zapasowe uruchamianie: `Portabilizer.bat` i `Portabilizer (R).bat` leżą teraz obok `Portabilizer.exe`. Na niektórych komputerach z ograniczeniami (na przykład służbowych) exe nie otwiera się dwuklikiem, ale otwiera się przez bat

## v10.4

- Nowy typ instalatora: płyta InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Pliki są odczytywane bezpośrednio z cabinetów, bez uruchamiania instalatora i bez praw administratora; dla każdego pliku sprawdzana jest suma MD5. Z płyty brana jest tylko gra (bez DirectX, Adobe Reader, TeamSpeak i innych języków), instalatory takie jak PhysX trafiają do `App\_redist` i są instalowane raz na komputerze do grania

## v10.3

- Gry na płytach i nowe typy instalatorów: gra na kilku płytach w jednym zadaniu za pomocą przycisku "Kilka płyt..." obok pola "Plik". Dodawaj po kolei foldery, archiwa (zip, 7z, rar) i obrazy iso, kolejność nie ma znaczenia. Płyty są układane w folderze roboczym pod nazwami łacińskimi (Disc1, Disc2...), co usuwa błąd 1311 spowodowany cyrylicą w ścieżkach. Foldery źródłowe nie są zmieniane (kopia robocza powstaje z twardych dowiązań). Instalator z tabelą płyt jest znajdowany automatycznie, pliki .cab z drugiej płyty są dołączane automatycznie; kopia robocza jest usuwana po udanym budowaniu
- Dla każdej płyty budowany jest obraz `Discs\<label>.iso`, etykiety woluminów (TRAOD1, TRAOD2) są brane z instalatora, a nie z nazw folderów
- Płyta z grą bez etykiety woluminu w msi jest rozpoznawana po Setup.exe/AutoRun.exe obok msi; msi z płyty jest szukany przed zwykłym instalatorem. Pojedynczy folder (płyta z grą) w polu "Plik" przechodzi tę samą drogę co pojedyncza płyta
- Pliki ustawień, które instalator zapisuje poleceniami INI (tabela IniFile), są tworzone podczas konwersji płyty. W przypadku jednej gry jest to `Locale.ini`: bez niego gra zamykała się z błędem `Failed to load 'Locale.ini'`. Klucz rejestru dla `Registry\keys.txt` jest brany z `SOFTWARE\...`, a nie ze skojarzeń plików
- Nowy typ: instalator Relic (gameInst.exe + Data\Install.lua). Gra jest układana bezpośrednio z Data według listy instalatora (pliki i .zip), bez kopii płyty o rozmiarze 8 GB i bez uruchamiania gameInst.exe; dla każdego pliku sprawdzana jest suma MD5. Zapisywany jest rejestr (HKCU) i dodawane jest środowisko VC++ 2005 SP1. Działa też dla płyty wewnątrz archiwum: pliki są przenoszone (po sprawdzeniu MD5), potrzebne wolne miejsce to mniej więcej rozmiar gry. Klucz produktu nie jest dołączany do obrazu; jeśli gra wymaga aktywacji online na serwerach Relic, które już nie istnieją, zawartość może pozostać zablokowana
- DirectX i Visual C++: Visual C++ 2005 i 2008 (side-by-side): program odczytuje manifest exe, ustala, która wersja Microsoft.VC80/VC90 CRT lub OpenMP jest potrzebna, i jeśli nie ma jej w systemie (WinSxS), umieszcza obok gry odpowiedni zestaw z folderu dx. Prawa administratora nie są potrzebne. Jeśli wymagana wersja jest niedostępna, log i notatki podają, która to. Wbudowane: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) oraz OpenMP dla nich
- Nowe moduły pzp_lzx.py i pzp_cab.py: odczyt plików cab z kompresją LZX (vcredist, msi, pakiety exe) w czystym Python. tools/collect_sxs.py zbiera do folderu dx zestawy z vcredist_*.exe, msi, merge modules i zip: aby dodać kolejną wersję, podaj mu potrzebny vcredist
- Brakujące biblioteki DirectX/VC++ są szukane nie tylko w exe, ale też w plikach dll obok niego (w jednej grze `d3dx9_30.dll` jest potrzebna bibliotece dll silnika). DX_fix.bat uwzględnia architekturę gry (x86/x64) i umieszcza tylko brakujące biblioteki (wcześniej zawsze brał x64 i kopiował wszystkie 101 plików, co psuło gry 32-bitowe)
- Folder dx jest szukany także obok Portabilizer.exe, a nie tylko wewnątrz exe; build.bat ostrzega, jeśli dx nie zostanie znaleziony
- Tryb R i rozmiar wyniku: tryb R działa z folderami i kilkoma płytami. Po zweryfikowanym powodzeniu usuwane są foldery i pliki źródłowe (w przypadku archiwów wszystkie wolumeny) oraz kopie tymczasowe. Katalog główny dysku i foldery użytkownika (Downloads, Desktop, Documents) nigdy nie są usuwane. W trybie R płyta Relic nie jest kopiowana, lecz przenoszona do App. Zaktualizowano opis na karcie "Wersje" i wskazówkę w oknie potwierdzenia
- Dwa opcjonalne pola wyboru na głównej karcie (domyślnie wyłączone, wybór jest zapamiętywany). "Usuń zbędne": usuwa z App instalatory VC++/DirectX/.NET, deinstalatory, pomocnicze pliki msi i pliki Readme w innych językach (angielski zostaje), dane gry nie są ruszane. "Skompresuj folder przez NTFS": compact /c, przezroczyste dla gry, nie wymaga praw administratora; pomijane na systemach innych niż NTFS
- Inne: zrzuty ekranu z gry: pole wyboru "Zrzuty z gry: TGA na PNG po wyjściu" (domyślnie wyłączone). Konwersja działa dopiero po wyjściu z gry, tylko dla zrzutów z tej gry, oryginały są zachowywane, z limitem 60 sekund. Wyłącza się ją, usuwając `Screenshots_PNG.txt` obok Launch.bat
- build.bat: jeśli Python nie zostanie znaleziony, a folder python_installer (lub tools, lub obok build.bat) zawiera instalator python-*.exe, kompilacja proponuje zainstalowanie go dla bieżącego użytkownika bez praw administratora. Gotowy Portabilizer.exe nie wymaga Python. Sam instalator nie jest częścią repozytorium

## v10.2

- Gry na płytach: jako główny exe wybierana jest załatana kompilacja gry (TRAOD_P4.exe) zamiast `Launcher.exe`: bez praw administratora launcher zamyka się po cichu, a Launch.bat "nic nie robił"
- Obraz płyty `Discs\<label>.iso` jest teraz tworzony także wtedy, gdy gra była w archiwum (wcześniej był pomijany, ponieważ folder instalatora znajdował się wewnątrz folderu wyjściowego)

## v10.1

- Instalatory wielopłytowe: brakujące pliki `.cab` (według tabeli Media, na przykład `Release.cab` i `Common.cab` z płyty 2) są szukane obok, w sąsiednich folderach i wewnątrz archiwum oraz automatycznie dołączane do instalatora; jeśli pliku brakuje, log mówi wprost, który jest potrzebny i na której płycie się znajduje
- Archiwum ZIP lub inne z kilkoma folderami płyt (`диск 1`, `диск 2`) jest przetwarzane jako jedno zadanie: instalator z archiwum z grą na płytach nie jest już zastępowany przez `Launcher.exe` z płyty

## v10.0

- Konwersja gier na płytach. Jeśli wybrano instalator `.msi` starej gry z płyty, Portabilizer robi teraz sam następujące rzeczy:
- odczytuje jego tabele (etykiety płyt `TRAOD1`/`TRAOD2`, wpisy rejestru, foldery "z płyty");
- przenosi pliki "z płyty" (na przykład `Data\Audio`) do folderu gry bez ich kopiowania (miejsce się nie marnuje);
- tworzy `Registry\<game>.reg` z ustawieniami, które zapisywał instalator (w rejestrze użytkownika, bez praw administratora) oraz `keys.txt`, aby ustawienia gry były zachowywane;
- buduje obraz pierwszej płyty `Discs\<label>.iso` z folderu zawierającego instalator (jeśli ma `Data`); Launch.bat montuje go przed uruchomieniem i odmontowuje po zakończeniu;
- nakłada na exe sprawdzone łatki zgodności (obecnie: domyślne wideo VMR9 dla jednego starego silnika, bez którego gra zawiesza się na intrze w Windows 10/11); oryginał jest zapisywany jako `.bak`
- Jeśli nie ma instalatora (gotowy folder gry), log pokazuje wskazówki o exe: jakie klucze rejestru odczytuje i czy sprawdza obecność płyty
- Naprawiono: `{ROOT}` w `.reg` był zastępowany pojedynczymi ukośnikami wstecznymi (`.reg` wymaga podwójnych); zapisane ustawienia są teraz wczytywane przed głównymi plikami `.reg`, dzięki czemu ścieżki pozostają poprawne po przeniesieniu folderu
- Notatki o konwersji płyt: `docs/AoD_notes.md`

## v9.4

- Stare gry na płytach: folder roboczy przy uruchamianiu. Jeśli exe jest w `bin`, a obok `bin` znajduje się `data`, Launch.bat uruchamia grę z katalogu głównego instalacji (w przeciwnym razie gra nie znajduje swoich danych i zawiesza się podczas wczytywania)
- Folder `Discs` obok Launch.bat: obrazy `*.iso` z niego są montowane przed uruchomieniem i odmontowywane po zamknięciu programu (jak "Zainstaluj" w Eksploratorze, bez praw administratora)
- Folder `Registry` obok Launch.bat: pliki `*.reg` są wczytywane do rejestru użytkownika przed uruchomieniem (`{ROOT}` w nich jest zastępowany ścieżką do folderu przenośnego); klucze z `Registry\keys.txt` są po wyjściu zapisywane w `Registry\saved` i wczytywane następnym razem
- W tym celu tworzony jest `Portable.ps1`; bez folderów `Discs` i `Registry` Launch.bat działa jak dotąd

## v9.3.5

- Główny exe: pomocnicze programy InstallShield (_ISDel.exe i podobne) nie są już wybierane jako program

## v9.3.4

- MSI: przed rozpakowaniem sprawdzane jest, których nieskompresowanych plików brakuje obok msi (na przykład nie wszystkie pliki z drugiej płyty). Takie pliki są pomijane, wszystko inne jest rozpakowywane; lista pominiętych plików jest zapisywana w logu

## v9.3.3

- MSI: pliki składnika DirectX9 (folder DirectX9 na płycie) są pomijane przy rozpakowywaniu, bez nich msiexec kończył się błędem 1309

## v9.3.2

- Pakiety MSI wymagające silnika InstallScript (isscript.msi, potrzebne prawa administratora): wyodrębnianie bez instalacji jest teraz ponawiane na tymczasowej kopii pakietu bez akcji InstallScript. msiexec.log pozostaje w folderze wynikowym

## v9.3.1

- Naprawiono wyodrębnianie MSI bez instalacji: msiexec otrzymywał źle sformatowany parametr TARGETDIR (ze spacjami w ścieżce) i wyświetlał pomoc zamiast działać

## v9.3

- Nowa karta "Obraz ISO": buduje z folderu z plikami płyty obraz ISO z wymaganą etykietą woluminu (na przykład TRAOD1). Dla starych gier, które proszą o włożenie płyty: obraz montuje się prawym przyciskiem "Zainstaluj" (Windows 10 i 11), pojawia się jako napęd DVD z tą etykietą i gra widzi "płytę"
- Obraz powstaje bez programów firm trzecich (ISO 9660 i Joliet: długie nazwy i Unicode, pliki do 4 GB)
- Przetłumaczono na wszystkie 34 języki

## v9.2

- Skrót na pulpicie: po zbudowaniu Portabilizer pyta, czy utworzyć skrót. Dwukrotne kliknięcie uruchamia program z folderu przenośnego
- Ikona skrótu jest brana z samego programu; jeśli exe nie ma ikony, używany jest pobliski plik .ico lub ikona z autorun.inf płyty
- Folder wynikowy zawiera Create_Shortcut.bat: jeśli folder został przeniesiony, uruchom go, a skrót zostanie utworzony ponownie. Karta "Historia" ma przycisk "Skrót na pulpicie" dla już zbudowanych folderów
- Naprawiono: okna "Otwórz"/"Zapisz" w programach przenośnych nie pokazują już "Location is not available". Launch.bat tworzy teraz w Data foldery Desktop, Downloads, Music, Pictures, Videos i Saved Games (wcześniej nie istniały, a Windows otwierał okno dialogowe właśnie tam). Dla już zbudowanych folderów wystarczy ponownie utworzyć Launch.bat trybem "Tylko Launch.bat" lub ręcznie utworzyć te foldery w Data
- Przetłumaczono na wszystkie 34 języki

## v9.1

- Język interfejsu: zakładka "Język" (z globusem), jak w ustawieniach Windows: każdy język jest pokazany pod własną nazwą, a pod nią nazwa w języku interfejsu. Okno, podpowiedzi, dziennik, okna dialogowe i historia są przetłumaczone. Zmiana języka restartuje okno; ustawienia zostają zachowane
- Języki: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Przy pierwszym uruchomieniu używany jest język Windows (jeśli jest wśród przetłumaczonych), w przeciwnym razie angielski
- Plik portabilizer.log nadal jest zapisywany po rosyjsku, co ułatwia analizę błędów

## v9.0

- Nie trzeba instalować bibliotek: program widzi, których potrzebuje gra lub aplikacja, i proponuje umieścić je obok exe (pliki są wbudowane w Portabilizer)
- DirectX: czerwiec 2010 i starsze wydania 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) dla starych gier
- Visual C++ 2010, 2012, 2013 i 2015-2022, OpenAL (razem z wrap_oal.dll)
- Zestawy Cab, których program nie potrafi odczytać sam, nie są już pomijane: rozpakowaniem zajmuje się expand.exe (Windows)
- Zestaw bibliotek jest budowany skryptem tools/collect_redist.bat

## v8.9

- Tryb R: zwykły exe nie jest już kopiowany, lecz przenoszony do folderu App. Na jednym dysku jest to natychmiastowe i nie wymaga dodatkowego miejsca (wcześniej podczas pracy potrzeba było dwa razy więcej miejsca)
- W przypadku archiwów i instalatorów tryb R nadal wymaga miejsca: najpierw są rozpakowywane, a dopiero potem źródło jest usuwane. Możesz rozpakować na inny dysk, używając pola "Dokąd"
- Zaktualizowano podpowiedź i okno potwierdzenia trybu R
- Pikselowe ikony ołówka (niebieska dla zwykłej wersji, czerwona dla R) w motywie "Klasyczny (systemowy)"; inne motywy zachowują gładkie ikony

## v8.8

- Sprawdzanie aktualizacji: program sam sprawdza GitHub Releases i informuje o nowej wersji (można wyłączyć polem wyboru na zakładce "Wersje")
- Lepiej współpracuje z Portabilizer Launcher: wersje w postaci listy, opis nowości, instalacja jednym kliknięciem

## v8.7

- Motywy: jasny, ciemny, czerwone motywy dla trybu R, własny kolor do wyboru
- Automatyczne wyszukiwanie zainstalowanego 7-Zip
- Biblioteki DirectX wbudowane w program (pojawia się okno, jeśli grze ich brakuje)
- Uruchamianie bez monitu UAC dla programów wymagających uprawnień administratora
- Usunięto zduplikowaną podpowiedź o pamięci
