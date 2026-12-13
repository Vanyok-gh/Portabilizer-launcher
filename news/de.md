# Neues in Portabilizer

## v11.9

- Neue Programmtexte sind in alle Oberflächensprachen übersetzt
- Qt-Fenster: Beschriftungen, Schaltflächen und Dialoge, die russisch blieben, werden jetzt übersetzt

## v11.8

- Qt-Fenster: Modus R (radikal) funktioniert jetzt direkt im neuen Fenster, das alte muss nicht mehr geöffnet werden. Die Version wird auf der Registerkarte "Versionen" umgeschaltet, das Fenster färbt sich rot, und vor dem Löschen der Quelle wird eine Bestätigung verlangt. Mehrere Ordner oder Discs werden im Feld "Datei oder Ordner" durch " | " getrennt eingegeben (im Modus R hängt die Schaltfläche "Ordner..." einen Ordner an die Liste an). Die Verknüpfung "Portabilizer (R)" öffnet das Qt-Fenster direkt im Modus R
- Qt-Fenster: Hintergrund "Wellen" (sanfte Wellen wie bei Konsolen-Bildschirmschonern, ohne Anfang und Ende; Standard, umschaltbar auf Farbflecken). Die Schaltfläche "Vollmodus" wurde von der Fensterecke auf die Registerkarte "Darstellung" verschoben und heißt jetzt "Alte Version"
- Qt-Fenster: animierter Hintergrund. Eine Schaltfläche "Animiertes Bild hinzufügen" (GIF, WebP, APNG); optional geht das Ende des Clips weich in den Anfang über, sodass keine Naht sichtbar ist. Der Clip wird mit einem Limit von etwa 256 MB in den Speicher geladen
- Verknüpfung: Nach dem Erstellen werden die Desktopsymbole aktualisiert, und wenn sie nicht erstellt werden konnte, wird der Grund ins Protokoll geschrieben
- X-Ray-Spiele von GOG: Die Spielsprache (Sprachausgabe und Texte) wird aus `languages` in `localization` abgelegt, wie es das Installationsprogramm tut. Ohne dies stürzte das Spiel beim Intro mit schwarzem Bildschirm ab
- Am Ende der Arbeit zeigt das Protokoll, wie lange jede Phase gedauert hat
- Schnellere Virenprüfung: Das Archiv selbst wird nicht geprüft (was daraus entpackt wird, wird geprüft, bevor etwas davon ausgeführt wird), und ein bereits geprüftes `Extracted_archive` wird am Ende nicht erneut geprüft
- X-Ray-Spiele aus einem GOG-Installationsprogramm: Das Spiel schloss sich direkt nach dem Start, weil `fsgame.ltx` keine Pfade für Spielstände und Protokolle enthält (das Installationsprogramm fügt sie hinzu). Portabilizer fügt sie jetzt selbst hinzu, die vorherige Datei bleibt als `fsgame.ltx.orig` erhalten. Für einen bereits erstellten Ordner den Modus "Nur Launch.bat" ausführen
- Anbindung eines externen Antivirenprogramms (MalwareTrace und andere) über das Protokoll 1-10, beschrieben in `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer sendet ihm Dateien (`--check <path> --json`), fährt bei "sauber" fort, pausiert bei "verdächtig" (Antivirus öffnen / auf eigenes Risiko fortfahren / abbrechen) und bricht bei einer Bedrohung ab. Gibt es kein Antivirenprogramm oder antwortet es nicht gemäß dem Protokoll, arbeitet die Prüfung mit Microsoft Defender wie bisher

## v11.7

- Das Release-Archiv enthält jetzt einen Ordner `source` mit dem Quellcode: Wenn der Computer `Portabilizer.exe` blockiert, startet `Portabilizer.bat` das Programm selbst über Python (vorher meldete es, dass `portabilizer_v8.py` fehlt)
- Qt-Fenster: Nach dem Sprachwechsel startet es in Qt neu (vorher öffnete sich das alte Fenster); die Sprachliste ist mit jedem Design lesbar
- Neues Kontrollkästchen "X-Ray: fsgame.ltx durch die Standarddatei ersetzen" (in beiden Fenstern, Schalter `--force-fsgame`): eine Notlösung, falls das Spiel wegen der Pfade in fsgame.ltx nicht startet, die sich zwischen Distributionen unterscheiden. Die vorherige Datei wird als fsgame.ltx.orig gespeichert, der Datenordner wird in App\\_appdata_ angelegt
- Qt-Fenster: Die Registerkarten "Diagnose", "Versionen" (Updateprüfung), "ISO-Abbild" und "Sprache" wurden hinzugefügt. Die Sprache gilt jetzt auch im neuen Fenster. Modus R und "Mehrere Discs" werden mit der Schaltfläche "Vollmodus" geöffnet
- X-Ray-Spiele: Wenn der Datenordner aus `fsgame.ltx` (`$app_data_root$`: Spielstände, Protokolle, Einstellungen) nicht existiert, legt Portabilizer ihn an. Ohne ihn schloss sich das Spiel direkt nach dem Start mit dem Fehler `assertion failed: path_exist($app_data_root$)`. Für einen bereits erstellten Ordner den Modus "Nur Launch.bat" ausführen
- Qt-Fenster: dieselben Einstellungen wie im Vollfenster. "Darstellung": Designs (einschließlich eigener und roter für R), "Eigene Farbe", Oberflächengröße, Fenstertransparenz, Farbanpassung an das Bild. "Konverter": Startmodus (UAC) und Kontrollkästchen (TGA zu PNG, Deaktivieren der Vollbildoptimierungen, Entfernen von Überflüssigem, NTFS-Komprimierung). Die neuen Beschriftungen gibt es vorerst nur auf Russisch
- Portabilizer.exe öffnet jetzt das neue Qt-Fenster (PySide6 ist in die exe eingebaut). Die Schaltfläche "Vollmodus" öffnet das alte Fenster mit allen Registerkarten, wo "Darstellung" -> "Neues Fenster (Qt)" wieder zurückführt. Um das alte Fenster direkt zu öffnen: Schalter `--classic`; die R-Version öffnet sich im alten Fenster. Wenn Qt nicht startet, öffnet sich das alte Fenster
- Neues Qt-Fenster: Registerkarte "Verlauf" (wiederholen, ausführen, Verknüpfung, Löschen der Kopie und der Quelle)
- Das Hintergrundbild im alten Fenster füllt jetzt das gesamte Fenster in Breite und Höhe (an den Rändern beschnitten, bei Größenänderung angepasst), statt klein auf Weiß zu liegen
- Neues Qt-Fenster zum Ausprobieren (`Portabilizer-qt.bat`, erfordert PySide6): Registerkarten "Konverter" und "Darstellung", durchscheinende Elemente, eigenes Bild oder bewegter Hintergrund. Das alte Fenster bleibt das Hauptfenster, das neue ist noch nicht in `Portabilizer.exe` enthalten
- "Eigene Farbe": Der Fensterhintergrund nimmt wirklich die gewählte Farbe an, der neutrale Hintergrund ist nicht mehr rötlich
- "Darstellung" im alten Fenster: Oberflächengröße, Fenstertransparenz, Hintergrundbild mit Farbanpassung
- Die neuen Beschriftungen gibt es vorerst nur auf Russisch
- GOG-Installationsprogramme, bei denen das Spiel in `-1.bin`, `-2.bin` liegt (RAR-Volumes): In den Modi "Auto" und "Nur entpacken" entpackt Portabilizer sie selbst, ohne das Installationsprogramm auszuführen und ohne Administratorrechte
- Virenprüfung mit Microsoft Defender: Vor Beginn der Arbeit wird die Quelldatei (mit Volumes und `.bin`) oder der Ordner geprüft, und nach dem Entpacken wird das Ergebnis geprüft. Ein verschachteltes Installationsprogramm wird geprüft, bevor es ausgeführt wird
- Bei einer Bedrohung kann man die Dateien löschen, in Quarantäne verschieben (Defender entscheidet) oder nach einer zweiten Bestätigung trotzdem fortfahren. Schlägt die Prüfung fehl, gilt das nicht als "sauber": Das Programm fragt, ob fortgefahren werden soll
- Auf der Befehlszeile: `--on-threat=stop|delete|quarantine|continue` (Standard `stop`, `continue` erfordert `--yes`) und `--unscanned-ok`
- Die neuen Beschriftungen gibt es vorerst nur auf Russisch

## v11.6

- X-Ray-1.5-Spiele: Die Standardsteuerung wird beim Erstellen in `_appdata_\user.ltx` geschrieben, sodass die Tasten sofort funktionieren, ohne in die Einstellungen zu gehen und auf "Standard" zu klicken. Bereits von Ihnen konfigurierte Steuerungen werden nicht geändert
- Kleinere technische Korrekturen und Änderungen

## v11.5

- Inno-Setup-/ISDone-Repacks: Wenn ISDone ein Fehlerfenster zeigte (zum Beispiel `Runtime error 202`), der Exit-Code aber null blieb, galt das Entpacken früher als erfolgreich: Das Programm merkte sich die Konfiguration in `archives.cfg` und löschte den Arbeitsordner. Jetzt gilt ein solcher Lauf als fehlgeschlagen, und der Arbeitsordner `ISDone_work` bleibt zur Analyse erhalten
- Wenn Windows die Ausführung des erstellten Entpackers nicht zulässt (WinError 5, "Access is denied"), zeigt das Protokoll jetzt statt eines kryptischen Fehlers eine klare Erklärung: Auf Computern mit einer Richtlinie, die das Ausführen neuer und geänderter Programme verbietet, ist das Entpacken eines ISDone-Repacks unmöglich. Der portable Ordner muss auf einem anderen Computer erstellt und hinüberkopiert werden

## v11.4

- Unreal-Engine-Spiele in einem Development-Build (exe in `Binaries\Win64` ohne `-Shipping` im Namen) werden jetzt genauso erkannt wie Shipping: `Launch.bat` startet direkt die Projekt-exe, nicht den Launcher im Stammordner, der verlangt, DirectX und Visual C++ im System zu installieren (eine Sackgasse auf einem Computer ohne Administratorrechte)
- Ist die Quelle ein Unreal-Projektordner und liegt ein Ordner `Engine` daneben, übernimmt Portabilizer beide: Der Projektordner (mit seinem ursprünglichen Namen) und `Engine` erscheinen in `App`. Liegt kein `Engine` daneben, erscheint eine Warnung im Protokoll und im Bericht: Ohne ihn schließt sich das Spiel direkt nach dem Start, wählen Sie daher den Stammordner des Builds (den Ordner, der sowohl `Engine` als auch den Projektordner enthält) oder ein Archiv davon

## v11.3

- Das Passwort für Archive von Inno-Setup-/ISDone-Repacks wird automatisch gefunden: Liegen neben dem Installationsprogramm externe Archive (`.bin`) und keine `archives.cfg`, extrahiert Portabilizer das Setup-Skript mit `innounp` aus dem Installationsprogramm, findet darin das Passwort und schreibt `archives.cfg` neben das Installationsprogramm. Gefundene Ersatzvarianten des Passworts werden ins Protokoll geschrieben. Danach läuft das Entpacken von selbst weiter
- Das Entpacken von Repacks scheitert nicht mehr am Speicher: Die srep-Einstellung `Memory` in `cls.ini` wird nicht verringert (bei 50% schlug das Entpacken mit dem Fehler "broken compressed data" fehl)
- Ein fertiger Ordner mit einem Programm oder Spiel, ohne Installationsprogramm, kann als Quelle verwendet werden: Er wird mit Fortschrittsbalken und Abbruchmöglichkeit nach `App` kopiert, die Haupt-exe wird wie gewohnt gefunden (Sie können eine eigene angeben, auch mit vollständigem Pfad innerhalb des Ordners). Ein Ordner mit Installationsprogramm wird weiterhin wie bisher verarbeitet
- Neben "Mehrere Discs..." wurde die Schaltfläche "Ordner wählen..." hinzugefügt: Der Ordner wird zum Portieren ausgewählt statt als Archiv geöffnet
- Spiele mit X-Ray-1.6-Engine (mit `xrRender_R4.dll`): Gibt es noch keine Spieleinstellungsdatei `_appdata_\user.ltx`, wird eine mit dem DirectX-11-Renderer erstellt. Der alte DirectX-9-Renderer kann auf manchen Grafikkarten keine Shader kompilieren (auf der integrierten Intel UHD 630 überprüft), und das Spiel schließt sich mit einem Grafikkartenfehler. Eine vorhandene `user.ltx` wird nicht geändert; für eine Karte ohne DirectX 10/11 einfach darin `renderer renderer_r1` setzen
- Der Text der Fehlerfenster der Entpack-Engine ist im Protokoll wieder lesbar: Kyrillische Zeichen werden nicht mehr zu Fragezeichen

## v11.2

- Die Archivkonfiguration, die funktioniert hat (`arc.ini`), wird in `archives.cfg` gemerkt: Beim nächsten Mal wird sie zuerst probiert, und es gibt keine unnötigen Fehlversuche mit Fehlerfenstern mehr
- Fehlerfenster der Entpack-Engine werden automatisch gelesen und geschlossen, ihr Text landet im Programmprotokoll; bei der Meldung über eine nicht unterstützte Komprimierungsmethode geht das Programm selbst zur nächsten Konfiguration über
- Der Release-Build bettet jetzt ein weiteres Hilfsprogramm zum Entpacken (`innounp.exe`) in die exe ein, so wie zuvor `innoextract.exe` und 7-Zip eingebettet wurden

## v11.1

- Hat ein Spiel auf einer alten Engine keine Datei `fsgame.ltx` (das Skript des Installationsprogramms erzeugt sie während der Installation, daher fehlt sie in entpackter Form), erstellt Portabilizer eine Standarddatei im Stammordner des Spiels. Ohne sie stürzten solche Spiele beim Start mit `Cannot open file "fsgame.ltx"` ab. Spielstände und Protokolle landen dann in `App\_appdata_`, also innerhalb des portablen Ordners. Der Satz wurde an einem Spiel getestet; wenn Sie die echte Datei haben, ersetzen Sie die erstellte damit
- Klügere Wahl der Haupt-exe in einem Ordner mit einem Dutzend Dateien: Eine exe, deren Name zum Programmnamen passt, hat Vorrang; gibt es sowohl 32-Bit- als auch 64-Bit-Kopien, wird die 64-Bit-Version genommen; Editoren, Konfiguratoren und Server kommen ans Ende der Warteschlange. Zur Auswahl werden Sie nur aufgefordert, wenn die Kandidaten wirklich gleichwertig sind
- Die Ordner `redist`, `prereq`, `directx` und ähnliche werden als Serviceordner behandelt: Installationsprogramme darin (zum Beispiel `D3D11Install.exe` in Steam-Versionen) werden nicht für das Spiel gehalten und im Bericht über Systemkomponenten aufgeführt
- Testwerkzeuge (`testapp`) und exe-Dateien aus den Ordnern `dedicated`, `server`, `editor` kommen ans Ende der Warteschlange: Bei Spielen mit mehreren exe-Dateien in `bin` wird die Hauptdatei ohne zusätzliche Fragen gewählt
- Prüfung der Teile von Inno-Installationsprogrammen (`name-1.bin`, `name-2.bin`…): Fehlende, leere und unvollständig heruntergeladene Teile werden vor Beginn des Entpackens im Protokoll genannt
- Werden in `App` Installationsprogramme von Systemkomponenten gefunden (Visual C++, PhysX, DirectX, OpenAL, .NET), wird neben dem Ergebnis `Install_redist.bat` erstellt: Es installiert sie nacheinander im Hintergrund (einmal, als Administrator, auf dem Computer mit dem Spiel)

## v11.0

- Das Empfehlungsfeld schweigt nach einem Fehlschlag nicht mehr: Für die Fälle "Installationsprogramm auf den Discs nicht gefunden" und "Installation fehlgeschlagen" gibt es Hinweise, und wenn kein fertiger Hinweis vorliegt, sagt das Feld dies und verweist auf das Protokoll
- Nach dem Portieren teilt das Programm mit, ob sich in `App` Installationsprogramme von Systemkomponenten befinden (PhysX, Visual C++, DirectX, .NET): Sie müssen einmal auf dem Computer installiert werden, auf dem Sie spielen werden, und dafür sind Administratorrechte erforderlich
- Ein Archiv, das weder ein Programm noch ein Installationsprogramm enthält, sondern nur Disc-Abbilder (`.iso`), wird jetzt als Satz von Spiel-Discs behandelt: Die Abbilder werden in Nummernreihenfolge entpackt und nach einem Installationsprogramm durchsucht. Früher endete ein solches Archiv mit dem Fehler "Haupt-exe nicht gefunden"
- Kontrollkästchen "Vollbildoptimierungen deaktivieren (alte Spiele)" (`--nofso` auf der Befehlszeile): Alte Spiele unter Windows 10/11 werden damit nicht mehr schwarz und flimmern nicht. `Launch.bat` setzt die Kompatibilitätsschicht für das Spiel nur für die Dauer der Ausführung, die Registrierung wird nicht geändert, und Administratorrechte sind nicht nötig. Verwendet die exe DirectDraw oder Direct3D 8, erscheint im Protokoll und in den Empfehlungen ein Hinweis, es zu aktivieren
- InstallShield: Der Unterordner für Gruppen wie `Common<Name>` wird jetzt aus der Struktur des Cabinets abgeleitet (ein leerer Ordner der obersten Ebene mit diesem Namen), nicht nur für zwei bekannte Gruppen. Das Skript `setup.inx` ist verschlüsselt, es handelt sich also um eine Vermutung: Das Programm vermerkt dies im Protokoll. Die bekannten `CommonBundles` und `CommonSettings` funktionieren wie bisher
- 110 neue Sätze wurden in alle Programmsprachen übersetzt (Hinweise bei Fehlern, Bericht nach dem Portieren, Kompatibilitäts-Kontrollkästchen, Modus "Mehrere Discs", NTFS-Komprimierung und mehr). Früher wurden sie auf Russisch angezeigt
- `.pyc`-Dateien und `__pycache__`-Ordner wurden aus dem Repository entfernt und `.gitignore` hinzugefügt: Der Python-Cache gelangt nicht mehr in Commits
- Die Einstellungszeilen auf der Registerkarte "Konverter" (Modus, Start, Kontrollkästchen) brechen in eine neue Zeile um, wenn das Fenster schmal ist: Früher waren einige Kontrollkästchen abgeschnitten und nicht sichtbar

## v10.9

- Technische Änderungen

## v10.8

- Die Ersatzdateien `Portabilizer.bat` und `Portabilizer (R).bat` sind klüger geworden. Sie starten `Portabilizer.exe`, und wenn der Computer sie blockiert (`Access is denied` auf Schul- und Arbeitscomputern), melden sie dies und öffnen Portabilizer selbst über Python. Dafür muss Python mit Tkinter installiert sein, und `portabilizer_v8.py` muss daneben, im Unterordner `source`, in `..\source` oder eine Ebene höher liegen (der Launcher legt die Quellen selbst in `source` ab)
- `build.bat` und der Release-Prozess nehmen diese bat-Dateien aus `assets\bat`, sodass `dist` und das Archiv identische Dateien enthalten
- Die Version im Programm wurde korrigiert: Release 10.7 war mit der Nummer 10.6 gebaut worden

## v10.7

- Technische Änderungen

## v10.6

- Technische Änderungen

## v10.5

- Der 7-Zip-Fehler "Cannot create symbolic link" (Archive aus macOS/Linux) bricht das Entpacken nicht mehr ab, wenn er die einzige Fehlerursache ist: Windows erstellt ohne Administratorrechte keine solchen Verknüpfungen, aber die übrigen Dateien werden entpackt, und das genügt
- Ersatzstart: `Portabilizer.bat` und `Portabilizer (R).bat` liegen jetzt neben `Portabilizer.exe`. Auf manchen eingeschränkten Computern (zum Beispiel Arbeitsrechnern) öffnet sich die exe nicht per Doppelklick, wohl aber über die bat-Datei

## v10.4

- Neuer Installationstyp: InstallShield-Disc (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Die Dateien werden direkt aus den Cabinets gelesen, ohne das Installationsprogramm auszuführen und ohne Administratorrechte; für jede Datei wird MD5 geprüft. Von der Disc wird nur das Spiel übernommen (ohne DirectX, Adobe Reader, TeamSpeak und andere Sprachen), Installationsprogramme wie PhysX werden in `App\_redist` abgelegt und einmal auf dem Spielecomputer installiert

## v10.3

- Disc-Spiele und neue Installationstypen: ein Spiel auf mehreren Discs in einer Aufgabe über die Schaltfläche "Mehrere Discs..." neben dem Feld "Datei". Fügen Sie Ordner, Archive (zip, 7z, rar) und iso-Abbilder einzeln hinzu, die Reihenfolge spielt keine Rolle. Die Discs werden in einem Arbeitsordner unter lateinischen Namen (Disc1, Disc2...) angeordnet, was den durch Kyrillisch in Pfaden verursachten Fehler 1311 beseitigt. Die Quellordner werden nicht verändert (die Arbeitskopie wird mit Hardlinks erstellt). Das Installationsprogramm mit der Disc-Tabelle wird automatisch gefunden, die .cab-Dateien der zweiten Disc werden automatisch eingebunden; die Arbeitskopie wird nach erfolgreichem Erstellen gelöscht
- Für jede Disc wird ein Abbild `Discs\<label>.iso` erstellt, die Datenträgerbezeichnungen (TRAOD1, TRAOD2) werden aus dem Installationsprogramm übernommen, nicht aus Ordnernamen
- Eine Spiel-Disc ohne Datenträgerbezeichnung in der msi wird an Setup.exe/AutoRun.exe neben der msi erkannt; eine Disc-msi wird vor einem gewöhnlichen Installationsprogramm gesucht. Ein einzelner Ordner (Spiel-Disc) im Feld "Datei" geht denselben Weg wie eine einzelne Disc
- Einstellungsdateien, die das Installationsprogramm mit INI-Befehlen schreibt (Tabelle IniFile), werden bei der Disc-Konvertierung erstellt. Bei einem Spiel ist dies `Locale.ini`: Ohne sie schloss sich das Spiel mit dem Fehler `Failed to load 'Locale.ini'`. Der Registrierungsschlüssel für `Registry\keys.txt` wird aus `SOFTWARE\...` übernommen, nicht aus Dateizuordnungen
- Neuer Typ: Relic-Installationsprogramm (gameInst.exe + Data\Install.lua). Das Spiel wird direkt aus Data nach der Liste des Installationsprogramms angeordnet (Dateien und .zip), ohne eine 8 GB große Kopie der Disc und ohne gameInst.exe auszuführen; für jede Datei wird MD5 geprüft. Die Registrierung (HKCU) wird geschrieben und die VC++-2005-SP1-Laufzeit hinzugefügt. Es funktioniert auch bei einer Disc in einem Archiv: Die Dateien werden verschoben (nach der MD5-Prüfung), der benötigte freie Speicherplatz entspricht etwa der Größe des Spiels. Der Produktschlüssel ist nicht im Abbild enthalten; wenn das Spiel eine Online-Aktivierung auf nicht mehr existierenden Relic-Servern benötigt, bleiben die Inhalte möglicherweise gesperrt
- DirectX und Visual C++: Visual C++ 2005 und 2008 (side-by-side): Das Programm liest das Manifest der exe, ermittelt, welche Version von Microsoft.VC80/VC90 CRT oder OpenMP benötigt wird, und legt, falls sie nicht im System (WinSxS) vorhanden ist, einen passenden Satz aus dem dx-Ordner neben das Spiel. Administratorrechte sind nicht nötig. Ist die benötigte Version nicht verfügbar, nennen Protokoll und Hinweise, um welche es sich handelt. Eingebaut: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) und OpenMP dazu
- Neue Module pzp_lzx.py und pzp_cab.py: Lesen von cab-Dateien mit LZX-Komprimierung (vcredist, msi, exe-Pakete) in reinem Python. tools/collect_sxs.py sammelt Sätze aus vcredist_*.exe, msi, Merge-Modulen und zip in den dx-Ordner: Um eine weitere Version hinzuzufügen, geben Sie ihm das benötigte vcredist
- Fehlende DirectX-/VC++-Bibliotheken werden nicht nur in der exe, sondern auch in den dll-Dateien daneben gesucht (in einem Spiel wird `d3dx9_30.dll` von der Engine-dll benötigt). DX_fix.bat berücksichtigt die Bitbreite des Spiels (x86/x64) und legt nur die fehlenden Bibliotheken ab (früher nahm es immer x64 und kopierte alle 101 Dateien, was 32-Bit-Spiele beschädigte)
- Der dx-Ordner wird auch neben Portabilizer.exe gesucht, nicht nur innerhalb der exe; build.bat warnt, wenn dx nicht gefunden wird
- Modus R und Ergebnisgröße: Modus R funktioniert mit Ordnern und mehreren Discs. Nach verifiziertem Erfolg werden die Quellordner und -dateien (bei Archiven alle Volumes) sowie temporäre Kopien gelöscht. Ein Laufwerksstamm und Benutzerordner (Downloads, Desktop, Documents) werden nie gelöscht. Im Modus R wird eine Relic-Disc nicht kopiert, sondern nach App verschoben. Die Beschreibung auf der Registerkarte "Versionen" und der Hinweis im Bestätigungsfenster wurden aktualisiert
- Zwei optionale Kontrollkästchen auf der Hauptregisterkarte (standardmäßig aus, die Wahl wird gemerkt). "Überflüssiges entfernen": entfernt VC++-/DirectX-/.NET-Installationsprogramme, Deinstallationsprogramme, Service-msi-Dateien und Readme-Dateien in anderen Sprachen (Englisch bleibt) aus App, Spieldaten werden nicht angerührt. "Ordner mit NTFS komprimieren": compact /c, für das Spiel transparent, keine Administratorrechte nötig; wird auf Nicht-NTFS übersprungen
- Sonstiges: Spiel-Screenshots: das Kontrollkästchen "Spiel-Screenshots: TGA zu PNG nach dem Beenden" (standardmäßig aus). Die Konvertierung läuft erst nach dem Beenden des Spiels, nur für die Screenshots dieses Spiels, die Originale bleiben erhalten, mit einem Limit von 60 Sekunden. Abgeschaltet wird sie durch Löschen von `Screenshots_PNG.txt` neben Launch.bat
- build.bat: Wird Python nicht gefunden und enthält der Ordner python_installer (oder tools, oder neben build.bat) ein Installationsprogramm python-*.exe, bietet der Build an, es ohne Administratorrechte für den aktuellen Benutzer zu installieren. Die fertige Portabilizer.exe benötigt kein Python. Das Installationsprogramm selbst gehört nicht zum Repository

## v10.2

- Disc-Spiele: Als Haupt-exe wird statt `Launcher.exe` der gepatchte Spiel-Build (TRAOD_P4.exe) gewählt: Ohne Administratorrechte schließt sich der Launcher stillschweigend, und Launch.bat "tat nichts"
- Das Disc-Abbild `Discs\<label>.iso` wird jetzt auch erstellt, wenn das Spiel in einem Archiv lag (früher wurde es übersprungen, weil der Ordner des Installationsprogramms im Ausgabeordner lag)

## v10.1

- Installationsprogramme über mehrere Discs: Fehlende `.cab`-Dateien (laut Media-Tabelle, zum Beispiel `Release.cab` und `Common.cab` von Disc 2) werden daneben, in benachbarten Ordnern und im Archiv gesucht und automatisch in das Installationsprogramm eingebunden; fehlt eine Datei, sagt das Protokoll klar, welche benötigt wird und auf welcher Disc sie liegt
- Ein ZIP/Archiv mit mehreren Disc-Ordnern (`диск 1`, `диск 2`) wird als eine Aufgabe verarbeitet: Das Installationsprogramm aus einem Archiv mit einem Disc-Spiel wird nicht mehr durch `Launcher.exe` von der Disc ersetzt

## v10.0

- Konvertierung von Disc-Spielen. Wenn Sie das `.msi`-Installationsprogramm eines alten Spiels von einer Disc gewählt haben, erledigt Portabilizer jetzt Folgendes selbst:
- liest seine Tabellen (die Disc-Bezeichnungen `TRAOD1`/`TRAOD2`, Registrierungseinträge, "von Disc"-Ordner);
- verschiebt die "von Disc"-Dateien (zum Beispiel `Data\Audio`) in den Spielordner, ohne sie zu kopieren (kein Platz wird verschwendet);
- erstellt `Registry\<game>.reg` mit den Einstellungen, die das Installationsprogramm früher schrieb (in die Benutzerregistrierung, keine Administratorrechte nötig), und `keys.txt`, damit die Spieleinstellungen erhalten bleiben;
- erstellt aus dem Ordner mit dem Installationsprogramm (falls er `Data` enthält) ein Abbild der ersten Disc `Discs\<label>.iso`; Launch.bat bindet es vor dem Start ein und hängt es danach wieder aus;
- wendet geprüfte Kompatibilitätspatches auf die exe an (derzeit: standardmäßig VMR9-Video für eine alte Engine, ohne das das Spiel unter Windows 10/11 beim Intro abstürzt); das Original wird als `.bak` gespeichert
- Gibt es kein Installationsprogramm (fertiger Spielordner), zeigt das Protokoll Hinweise zur exe: welche Registrierungsschlüssel sie liest und ob sie nach einer Disc sucht
- Behoben: `{ROOT}` wurde in `.reg` durch einfache Backslashes ersetzt (`.reg` braucht doppelte); gespeicherte Einstellungen werden jetzt vor den Haupt-`.reg`-Dateien geladen, sodass die Pfade nach dem Verschieben des Ordners korrekt bleiben
- Notizen zur Disc-Konvertierung: `docs/AoD_notes.md`

## v9.4

- Alte Disc-Spiele: Arbeitsordner beim Start. Liegt die exe in `bin` und neben `bin` gibt es `data`, startet Launch.bat das Spiel aus dem Installationsstamm (sonst findet es seine Daten nicht und stürzt beim Laden ab)
- Ein Ordner `Discs` neben Launch.bat: `*.iso`-Abbilder daraus werden vor dem Start eingebunden und nach dem Beenden des Programms ausgehängt (wie "Bereitstellen" im Explorer, keine Administratorrechte nötig)
- Ein Ordner `Registry` neben Launch.bat: `*.reg`-Dateien werden vor dem Start in die Benutzerregistrierung geladen (`{ROOT}` darin wird durch den Pfad zum portablen Ordner ersetzt); Schlüssel aus `Registry\keys.txt` werden nach dem Beenden in `Registry\saved` gespeichert und beim nächsten Mal geladen
- Dafür wird `Portable.ps1` erstellt; ohne die Ordner `Discs` und `Registry` funktioniert Launch.bat wie bisher

## v9.3.5

- Haupt-exe: Service-Hilfsprogramme von InstallShield (_ISDel.exe und ähnliche) werden nicht mehr als das Programm gewählt

## v9.3.4

- MSI: Vor dem Entpacken wird geprüft, welche unkomprimierten Dateien neben der msi fehlen (zum Beispiel nicht alle Dateien der zweiten Disc). Solche Dateien werden übersprungen, alles andere wird entpackt; die Liste der übersprungenen Dateien wird ins Protokoll geschrieben

## v9.3.3

- MSI: Dateien der Komponente DirectX9 (der Ordner DirectX9 auf der Disc) werden beim Entpacken übersprungen, ohne sie schlug msiexec mit dem Fehler 1309 fehl

## v9.3.2

- MSI-Pakete, die die InstallScript-Engine benötigen (isscript.msi, Administratorrechte erforderlich): Das Extrahieren ohne Installation wird jetzt an einer temporären Kopie des Pakets ohne die InstallScript-Aktionen wiederholt. msiexec.log bleibt im Ergebnisordner

## v9.3.1

- Das Extrahieren von MSI ohne Installation wurde korrigiert: msiexec erhielt einen falsch formatierten TARGETDIR-Parameter (mit Leerzeichen im Pfad) und zeigte die Hilfe an, statt zu arbeiten

## v9.3

- Neue Registerkarte "ISO-Abbild": erstellt aus einem Ordner mit Disc-Dateien ein ISO-Abbild mit der benötigten Datenträgerbezeichnung (zum Beispiel TRAOD1). Für alte Spiele, die zum Einlegen der Disc auffordern: Das Abbild wird per Rechtsklick "Bereitstellen" eingebunden (Windows 10 und 11), erscheint als DVD-Laufwerk mit dieser Bezeichnung, und das Spiel sieht die "Disc"
- Das Abbild wird ohne Drittprogramme erstellt (ISO 9660 und Joliet: lange Namen und Unicode, Dateien bis 4 GB)
- In alle 34 Sprachen übersetzt

## v9.2

- Desktopverknüpfung: Nach dem Erstellen fragt Portabilizer, ob eine Verknüpfung angelegt werden soll. Ein Doppelklick darauf startet das Programm aus dem portablen Ordner
- Das Symbol der Verknüpfung wird vom Programm selbst übernommen; hat die exe kein Symbol, wird eine nahegelegene .ico oder das Symbol aus der autorun.inf der Disc verwendet
- Der Ergebnisordner enthält Create_Shortcut.bat: Wurde der Ordner verschoben, führen Sie es aus, und die Verknüpfung wird neu erstellt. Die Registerkarte "Verlauf" hat für bereits erstellte Ordner eine Schaltfläche "Desktopverknüpfung"
- Behoben: Die Fenster "Öffnen"/"Speichern" in portablen Programmen zeigen nicht mehr "Location is not available". Launch.bat erstellt jetzt in Data die Ordner Desktop, Downloads, Music, Pictures, Videos und Saved Games (früher existierten sie nicht, und Windows öffnete den Dialog genau dort). Für bereits erstellte Ordner einfach Launch.bat mit dem Modus "Nur Launch.bat" neu erzeugen oder diese Ordner in Data manuell anlegen
- In alle 34 Sprachen übersetzt

## v9.1

- Oberflächensprache: ein Tab "Sprache" (mit Globus), wie in den Windows-Einstellungen: Jede Sprache wird mit ihrem eigenen Namen angezeigt, darunter der Name in der Sprache der Oberfläche. Fenster, Hinweise, Protokoll, Dialoge und Verlauf sind übersetzt. Beim Wechsel der Sprache startet das Fenster neu; Ihre Einstellungen bleiben erhalten
- Sprachen: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Beim ersten Start wird die Windows-Sprache verwendet (sofern sie übersetzt ist), sonst Englisch
- Die Datei portabilizer.log wird weiterhin auf Russisch geschrieben, was die Fehlersuche erleichtert

## v9.0

- Bibliotheken müssen nicht mehr installiert werden: Das Programm erkennt, welche ein Spiel oder eine Anwendung braucht, und bietet an, sie neben die exe zu legen (die Dateien sind in Portabilizer eingebaut)
- DirectX: Juni 2010 und ältere Versionen 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) für alte Spiele
- Visual C++ 2010, 2012, 2013 und 2015-2022, OpenAL (zusammen mit wrap_oal.dll)
- Cab-Sätze, die das Programm nicht selbst lesen kann, werden nicht mehr übersprungen: Das Entpacken übernimmt expand.exe (Windows)
- Der Bibliothekssatz wird mit dem Skript tools/collect_redist.bat erstellt

## v8.9

- Modus R: Eine normale exe wird nicht mehr kopiert, sondern in den Ordner App verschoben. Auf einem Laufwerk geht das sofort und braucht keinen zusätzlichen Platz (früher wurde währenddessen der doppelte Platz benötigt)
- Bei Archiven und Installern braucht Modus R weiterhin Platz: Sie werden zuerst entpackt, erst danach wird die Quelle gelöscht. Über das Feld "Ziel" können Sie auf ein anderes Laufwerk entpacken
- Hinweis und Bestätigungsfenster für Modus R wurden aktualisiert
- Pixel-Stiftsymbole (blau für die normale Version, rot für R) beim Design "Klassisch (System)"; andere Designs behalten glatte Symbole

## v8.8

- Update-Prüfung: Das Programm prüft GitHub Releases selbst und meldet, wenn eine neue Version erscheint (lässt sich mit dem Kontrollkästchen im Tab "Versionen" ausschalten)
- Bessere Zusammenarbeit mit Portabilizer Launcher: Versionen als Liste, Beschreibung der Neuerungen, Installation mit einem Klick

## v8.7

- Designs: hell, dunkel, rote Designs für Modus R, eigene Farbe wählbar
- Automatische Suche nach einem installierten 7-Zip
- DirectX-Bibliotheken im Programm (ein Dialog erscheint, wenn sie einem Spiel fehlen)
- Start ohne UAC-Abfrage für Programme, die Administratorrechte verlangen
- Doppelten Speicherhinweis entfernt
