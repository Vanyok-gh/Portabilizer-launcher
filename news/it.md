# Novità di Portabilizer

## v11.9

- I nuovi testi del programma sono tradotti in tutte le lingue dell'interfaccia
- Finestra Qt: etichette, pulsanti e finestre di dialogo rimasti in russo ora sono tradotti

## v11.8

- Finestra Qt: la modalità R (radicale) ora funziona direttamente nella nuova finestra, non serve aprire quella vecchia. La versione si cambia nella scheda "Versioni", la finestra diventa rossa e prima di eliminare l'origine viene chiesta conferma. Più cartelle o dischi si inseriscono nel campo "File o cartella" separati da " | " (in modalità R il pulsante "Cartella..." aggiunge una cartella all'elenco). Il collegamento "Portabilizer (R)" apre la finestra Qt direttamente in modalità R
- Finestra Qt: sfondo "Onde" (onde morbide come i salvaschermo delle console, senza inizio né fine; è quello predefinito, si può passare alle macchie di colore). Il pulsante "Modalità completa" è stato spostato dall'angolo della finestra alla scheda "Aspetto" e ora si chiama "Vecchia versione"
- Finestra Qt: sfondo animato. Un pulsante "Aggiungi immagine animata" (GIF, WebP, APNG); facoltativamente la fine del filmato sfuma dolcemente nell'inizio, così non si vede la giuntura. Il filmato viene caricato in memoria con un limite di circa 256 MB
- Collegamento: dopo la creazione le icone del desktop vengono aggiornate, e se non è stato possibile crearlo il motivo viene scritto nel log
- Giochi X-Ray da GOG: la lingua del gioco (doppiaggio e testi) viene trasferita da `languages` a `localization`, come fa l'installer. Senza questo il gioco andava in crash nell'introduzione con una schermata nera
- Al termine del lavoro il log mostra quanto è durata ogni fase
- Scansione antivirus più veloce: l'archivio in sé non viene controllato (viene controllato ciò che ne viene estratto, prima di eseguire qualsiasi cosa), e un `Extracted_archive` già controllato non viene ricontrollato alla fine
- Giochi X-Ray da un installer GOG: il gioco si chiudeva subito dopo l'avvio perché in `fsgame.ltx` mancano i percorsi di salvataggi e log (li aggiunge l'installer). Ora Portabilizer li aggiunge da sé, il file precedente viene conservato come `fsgame.ltx.orig`. Per una cartella già creata, eseguire la modalità "Solo Launch.bat"
- Collegamento di un antivirus esterno (MalwareTrace e altri) tramite il protocollo 1-10, descritto in `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer gli invia i file (`--check <path> --json`), prosegue se "pulito", si ferma in attesa se "sospetto" (aprire l'antivirus / continuare a proprio rischio / interrompere) e si interrompe in caso di minaccia. Se non c'è un antivirus o non risponde secondo il protocollo, la scansione di Microsoft Defender funziona come prima

## v11.7

- L'archivio di rilascio ora contiene una cartella `source` con il codice sorgente: se il computer blocca `Portabilizer.exe`, `Portabilizer.bat` avvia da sé il programma tramite Python (prima segnalava che mancava `portabilizer_v8.py`)
- Finestra Qt: dopo il cambio di lingua si riavvia in Qt (prima si apriva la vecchia finestra); l'elenco delle lingue è leggibile con qualsiasi tema
- Nuova casella "X-Ray: sostituisci fsgame.ltx con quello standard" (in entrambe le finestre, opzione `--force-fsgame`): soluzione di riserva se il gioco non si avvia a causa dei percorsi in fsgame.ltx, che differiscono tra le distribuzioni. Il file precedente viene salvato come fsgame.ltx.orig, la cartella dei dati viene creata in App\\_appdata_
- Finestra Qt: aggiunte le schede "Diagnostica", "Versioni" (controllo aggiornamenti), "Immagine ISO" e "Lingua". La lingua ora si applica anche nella nuova finestra. La modalità R e "Più dischi" si aprono con il pulsante "Modalità completa"
- Giochi X-Ray: se la cartella dei dati indicata in `fsgame.ltx` (`$app_data_root$`: salvataggi, log, impostazioni) non esiste, Portabilizer la crea. Senza di essa il gioco si chiudeva subito dopo l'avvio con l'errore `assertion failed: path_exist($app_data_root$)`. Per una cartella già creata, eseguire la modalità "Solo Launch.bat"
- Finestra Qt: le stesse impostazioni della finestra completa. "Aspetto": temi (compresi i propri e quelli rossi per R), "Colore personalizzato", dimensione dell'interfaccia, trasparenza della finestra, adattamento dei colori all'immagine. "Convertitore": modalità di avvio (UAC) e caselle (da TGA a PNG, disattivazione delle ottimizzazioni a schermo intero, rimozione del superfluo, compressione NTFS). Le nuove scritte per ora sono solo in russo
- Portabilizer.exe ora apre la nuova finestra Qt (PySide6 è integrato nell'exe). Il pulsante "Modalità completa" apre la vecchia finestra con tutte le schede, dove "Aspetto" -> "Nuova finestra (Qt)" riporta indietro. Per aprire direttamente la vecchia finestra: opzione `--classic`; la versione R si apre nella vecchia finestra. Se Qt non si avvia, si apre la vecchia finestra
- Nuova finestra Qt: scheda "Cronologia" (ripetere, avviare, collegamento, eliminazione della copia e dell'origine)
- L'immagine di sfondo nella vecchia finestra ora riempie l'intera finestra in larghezza e altezza (ritagliata ai bordi, adattata al ridimensionamento) invece di apparire piccola su bianco
- Nuova finestra Qt di prova (`Portabilizer-qt.bat`, richiede PySide6): schede "Convertitore" e "Aspetto", elementi traslucidi, immagine personale o sfondo in movimento. La vecchia finestra resta quella principale, la nuova non è ancora inclusa in `Portabilizer.exe`
- "Colore personalizzato": lo sfondo della finestra assume davvero il colore scelto, lo sfondo neutro non è più rossastro
- "Aspetto" nella vecchia finestra: dimensione dell'interfaccia, trasparenza della finestra, immagine di sfondo con adattamento dei colori
- Le nuove scritte per ora sono solo in russo
- Installer GOG in cui il gioco si trova in `-1.bin`, `-2.bin` (volumi RAR): nelle modalità "Automatica" e "Solo estrazione" Portabilizer li estrae da sé, senza eseguire l'installer e senza diritti di amministratore
- Scansione antivirus con Microsoft Defender: prima di iniziare il lavoro viene controllato il file di origine (con volumi e `.bin`) o la cartella, e dopo l'estrazione viene controllato il risultato. Un installer annidato viene controllato prima di essere eseguito
- In caso di minaccia si possono eliminare i file, metterli in quarantena (decide Defender) o continuare comunque con una seconda conferma. Se la scansione non riesce, non vale come "pulito": il programma chiede se continuare
- Da riga di comando: `--on-threat=stop|delete|quarantine|continue` (predefinito `stop`, `continue` richiede `--yes`) e `--unscanned-ok`
- Le nuove scritte per ora sono solo in russo

## v11.6

- Giochi X-Ray 1.5: i comandi predefiniti vengono scritti in `_appdata_\user.ltx` durante la creazione, così i tasti funzionano subito, senza entrare nelle impostazioni e premere "Predefiniti". I comandi già configurati non vengono modificati
- Correzioni e modifiche tecniche minori

## v11.5

- Repack Inno Setup / ISDone: se ISDone mostrava una finestra di errore (per esempio `Runtime error 202`) ma il codice di uscita restava zero, l'estrazione veniva considerata riuscita: il programma memorizzava la configurazione in `archives.cfg` ed eliminava la cartella di lavoro. Ora un'esecuzione del genere è considerata fallita e la cartella di lavoro `ISDone_work` viene conservata per l'analisi
- Se Windows non consente di eseguire l'estrattore generato (WinError 5, "Access is denied"), il log ora mostra una spiegazione chiara invece di un errore incomprensibile: sui computer con un criterio che vieta di eseguire programmi nuovi e modificati, estrarre un repack ISDone è impossibile. La cartella portatile va creata su un altro computer e poi trasferita

## v11.4

- I giochi Unreal Engine in build Development (exe in `Binaries\Win64` senza `-Shipping` nel nome) ora vengono riconosciuti come quelli Shipping: `Launch.bat` esegue direttamente l'exe del progetto, non il launcher nella radice che chiede di installare DirectX e Visual C++ nel sistema (un vicolo cieco su un computer senza diritti di amministratore)
- Se l'origine è una cartella di progetto Unreal e accanto c'è una cartella `Engine`, Portabilizer prende entrambe: la cartella del progetto (con il nome originale) ed `Engine` compaiono in `App`. Se accanto non c'è `Engine`, nel log e nel rapporto compare un avviso: senza di essa il gioco si chiude subito dopo l'avvio, quindi scegliere la radice della build (la cartella che contiene sia `Engine` sia la cartella del progetto) o un suo archivio

## v11.3

- La password degli archivi dei repack Inno Setup / ISDone viene trovata automaticamente: se accanto all'installer ci sono archivi esterni (`.bin`) e manca `archives.cfg`, Portabilizer estrae lo script di installazione dall'installer con `innounp`, vi trova la password e scrive `archives.cfg` accanto all'installer. Le varianti di password di riserva trovate vengono scritte nel log. L'estrazione poi prosegue da sola
- L'estrazione dei repack non fallisce più per la memoria: l'impostazione `Memory` di srep in `cls.ini` non viene ridotta (al 50% l'estrazione falliva con l'errore "broken compressed data")
- Come origine si può usare una cartella pronta con un programma o un gioco, senza installer: viene copiata in `App` con barra di avanzamento e annullamento, l'exe principale viene trovato come al solito (si può indicare il proprio, anche con un percorso completo all'interno della cartella). Una cartella con un installer viene trattata come prima
- Accanto a "Più dischi..." è stato aggiunto il pulsante "Scegli cartella...": la cartella viene scelta per il porting anziché aperta come archivio
- Giochi su motore X-Ray 1.6 (con `xrRender_R4.dll`): se non esiste ancora il file delle impostazioni di gioco `_appdata_\user.ltx`, ne viene creato uno con il renderer DirectX 11. Il vecchio renderer DirectX 9 non riesce a compilare gli shader su alcune schede grafiche (verificato su Intel UHD 630 integrata) e il gioco si chiude con un errore della scheda grafica. Un `user.ltx` esistente non viene modificato; per una scheda senza DirectX 10/11 basta impostarvi `renderer renderer_r1`
- Il testo delle finestre di errore dei motori di estrazione è di nuovo leggibile nel log: il cirillico non diventa più punti interrogativi

## v11.2

- La configurazione dell'archivio che ha funzionato (`arc.ini`) viene memorizzata in `archives.cfg`: la volta successiva è la prima a essere provata e non ci sono più tentativi falliti inutili con finestre di errore
- Le finestre di errore dei motori di estrazione vengono lette e chiuse automaticamente, il loro testo finisce nel log del programma; al messaggio di metodo di compressione non supportato il programma passa da sé alla configurazione successiva
- La build di rilascio ora integra nell'exe un altro strumento ausiliario di estrazione (`innounp.exe`), così come prima venivano integrati `innoextract.exe` e 7-Zip

## v11.1

- Se un gioco su un vecchio motore non ha il file `fsgame.ltx` (lo crea lo script dell'installer durante l'installazione, quindi nella forma estratta manca), Portabilizer ne crea uno standard nella radice del gioco. Senza di esso tali giochi andavano in crash all'avvio con `Cannot open file "fsgame.ltx"`. Salvataggi e log finiscono quindi in `App\_appdata_`, cioè dentro la cartella portatile. L'insieme è stato provato su un solo gioco; se si ha il file vero, metterlo al posto di quello creato
- Scelta più intelligente dell'exe principale in una cartella con una dozzina di file: ha la precedenza l'exe il cui nome corrisponde al nome del programma; se ci sono copie a 32 bit e a 64 bit, si prende quella a 64 bit; editor, configuratori e server vanno in fondo alla coda. La scelta viene chiesta solo quando i candidati sono davvero equivalenti
- Le cartelle `redist`, `prereq`, `directx` e simili sono trattate come cartelle di servizio: gli installer al loro interno (per esempio `D3D11Install.exe` nelle versioni Steam) non vengono presi per il gioco e sono elencati nel rapporto sui componenti di sistema
- Le utilità di test (`testapp`) e i file exe delle cartelle `dedicated`, `server`, `editor` vanno in fondo alla coda: per i giochi con più file exe in `bin` quello principale viene scelto senza domande in più
- Controllo delle parti dell'installer Inno (`name-1.bin`, `name-2.bin`…): le parti mancanti, vuote e scaricate parzialmente sono indicate nel log prima che inizi l'estrazione
- Se dentro `App` si trovano installer di componenti di sistema (Visual C++, PhysX, DirectX, OpenAL, .NET), accanto al risultato viene creato `Install_redist.bat`: li installa in modo silenzioso uno dopo l'altro (una volta, come amministratore, sul computer con il gioco)

## v11.0

- Il pannello dei consigli non resta più muto dopo un errore: ci sono suggerimenti per i casi "installer non trovato sui dischi" e "installazione fallita", e se non c'è un suggerimento pronto il pannello lo dice e rimanda al log
- Dopo il porting il programma segnala se dentro `App` ci sono installer di componenti di sistema (PhysX, Visual C++, DirectX, .NET): vanno installati una volta sul computer su cui si giocherà, e servono i diritti di amministratore
- Un archivio che non contiene né un programma né un installer, ma solo immagini di dischi (`.iso`), ora viene gestito come un insieme di dischi di gioco: le immagini vengono estratte in ordine di numero e vi si cerca un installer. Prima un archivio del genere terminava con l'errore "Exe principale non trovato"
- Casella "Disattiva le ottimizzazioni a schermo intero (vecchi giochi)" (`--nofso` da riga di comando): con essa i vecchi giochi su Windows 10/11 non diventano più neri e non sfarfallano. `Launch.bat` imposta il livello di compatibilità per il gioco solo per la durata dell'esecuzione, il registro non viene modificato e non servono diritti di amministratore. Se l'exe usa DirectDraw o Direct3D 8, nel log e nei consigli compare il suggerimento di attivarla
- InstallShield: la sottocartella per gruppi come `Common<Name>` ora viene ricavata dalla struttura del cabinet (una cartella vuota di primo livello con quel nome), non solo per due gruppi noti. Lo script `setup.inx` è cifrato, quindi si tratta di un'ipotesi: il programma lo annota nel log. I gruppi noti `CommonBundles` e `CommonSettings` funzionano come prima
- 110 nuove frasi sono state tradotte in tutte le lingue del programma (suggerimenti sugli errori, rapporto dopo il porting, casella di compatibilità, modalità "Più dischi", compressione NTFS e altro). Prima venivano mostrate in russo
- I file `.pyc` e le cartelle `__pycache__` sono stati rimossi dal repository ed è stato aggiunto `.gitignore`: la cache di Python non finisce più nei commit
- Le righe delle impostazioni nella scheda "Convertitore" (modalità, avvio, caselle) vanno a capo se la finestra è stretta: prima alcune caselle risultavano tagliate e non visibili

## v10.9

- Modifiche tecniche

## v10.8

- I file di riserva `Portabilizer.bat` e `Portabilizer (R).bat` sono diventati più intelligenti. Eseguono `Portabilizer.exe` e, se il computer lo blocca (`Access is denied` sui computer di scuola e di lavoro), lo segnalano e aprono da sé Portabilizer tramite Python. Servono Python installato con Tkinter e `portabilizer_v8.py` accanto a essi, nella sottocartella `source`, in `..\source` o un livello più su (il launcher mette da sé i sorgenti in `source`)
- `build.bat` e il processo di rilascio prendono questi file bat da `assets\bat`, quindi `dist` e l'archivio contengono file identici
- Corretta la versione nel programma: la versione 10.7 era stata compilata con il numero 10.6

## v10.7

- Modifiche tecniche

## v10.6

- Modifiche tecniche

## v10.5

- L'errore di 7-Zip "Cannot create symbolic link" (archivi da macOS/Linux) non interrompe più l'estrazione se è l'unica causa del problema: Windows senza diritti di amministratore non crea tali collegamenti, ma gli altri file vengono estratti e questo basta
- Avvio di riserva: `Portabilizer.bat` e `Portabilizer (R).bat` ora si trovano accanto a `Portabilizer.exe`. Su alcuni computer con restrizioni (per esempio quelli di lavoro) l'exe non si apre con il doppio clic ma si apre tramite il bat

## v10.4

- Nuovo tipo di installer: disco InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). I file vengono letti direttamente dai cabinet, senza eseguire l'installer e senza diritti di amministratore; l'MD5 viene controllato per ogni file. Dal disco si prende solo il gioco (senza DirectX, Adobe Reader, TeamSpeak e altre lingue), gli installer come PhysX vengono messi in `App\_redist` e installati una volta sul computer da gioco

## v10.3

- Giochi su disco e nuovi tipi di installer: un gioco su più dischi in un'unica operazione con il pulsante "Più dischi..." accanto al campo "File". Aggiungere uno alla volta cartelle, archivi (zip, 7z, rar) e immagini iso, l'ordine non conta. I dischi vengono disposti in una cartella di lavoro con nomi in caratteri latini (Disc1, Disc2...), il che elimina l'errore 1311 causato dal cirillico nei percorsi. Le cartelle di origine non vengono modificate (la copia di lavoro è fatta con collegamenti fisici). L'installer con la tabella dei dischi viene trovato automaticamente, i file .cab del secondo disco vengono collegati automaticamente; la copia di lavoro viene eliminata dopo una creazione riuscita
- Per ogni disco viene creata un'immagine `Discs\<label>.iso`, le etichette di volume (TRAOD1, TRAOD2) sono prese dall'installer, non dai nomi delle cartelle
- Un disco di gioco senza etichetta di volume nell'msi viene riconosciuto da Setup.exe/AutoRun.exe accanto all'msi; l'msi di un disco viene cercato prima di un installer ordinario. Una singola cartella (disco di gioco) nel campo "File" segue lo stesso percorso di un singolo disco
- I file di impostazioni che l'installer scrive con comandi INI (tabella IniFile) vengono creati durante la conversione del disco. Per un gioco si tratta di `Locale.ini`: senza di esso il gioco si chiudeva con l'errore `Failed to load 'Locale.ini'`. La chiave di registro per `Registry\keys.txt` è presa da `SOFTWARE\...`, non dalle associazioni dei file
- Nuovo tipo: installer Relic (gameInst.exe + Data\Install.lua). Il gioco viene disposto direttamente da Data seguendo l'elenco dell'installer (file e .zip), senza una copia da 8 GB del disco e senza eseguire gameInst.exe; l'MD5 viene controllato per ogni file. Il registro (HKCU) viene scritto e viene aggiunto il runtime VC++ 2005 SP1. Funziona anche per un disco dentro un archivio: i file vengono spostati (dopo il controllo MD5), lo spazio libero necessario è circa pari alla dimensione del gioco. La chiave del prodotto non è inclusa nell'immagine; se il gioco richiede l'attivazione online su server Relic che non esistono più, i contenuti possono restare bloccati
- DirectX e Visual C++: Visual C++ 2005 e 2008 (side-by-side): il programma legge il manifest dell'exe, scopre quale versione Microsoft.VC80/VC90 di CRT o OpenMP serve e, se non è nel sistema (WinSxS), mette accanto al gioco un insieme adatto dalla cartella dx. Non servono diritti di amministratore. Se la versione richiesta non è disponibile, il log e le note indicano qual è. Integrate: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) e OpenMP per esse
- Nuovi moduli pzp_lzx.py e pzp_cab.py: lettura di file cab con compressione LZX (vcredist, msi, pacchetti exe) in puro Python. tools/collect_sxs.py raccoglie nella cartella dx gli insiemi da vcredist_*.exe, msi, merge module e zip: per aggiungere un'altra versione, fornirgli il vcredist necessario
- Le librerie DirectX/VC++ mancanti vengono cercate non solo nell'exe ma anche nei file dll accanto (in un gioco `d3dx9_30.dll` serve alla dll del motore). DX_fix.bat tiene conto dell'architettura del gioco (x86/x64) e mette solo le librerie mancanti (prima prendeva sempre x64 e copiava tutti i 101 file, il che rompeva i giochi a 32 bit)
- La cartella dx viene cercata anche accanto a Portabilizer.exe, non solo dentro l'exe; build.bat avvisa se dx non viene trovata
- Modalità R e dimensione del risultato: la modalità R funziona con cartelle e più dischi. Dopo la verifica del successo vengono eliminati le cartelle e i file di origine (tutti i volumi nel caso degli archivi) e le copie temporanee. La radice di un disco e le cartelle utente (Downloads, Desktop, Documents) non vengono mai eliminate. In modalità R un disco Relic non viene copiato ma spostato in App. Sono stati aggiornati la descrizione nella scheda "Versioni" e il suggerimento nella finestra di conferma
- Due caselle facoltative nella scheda principale (disattivate per impostazione predefinita, la scelta viene ricordata). "Rimuovi il superfluo": rimuove da App gli installer VC++/DirectX/.NET, i programmi di disinstallazione, i file msi di servizio e i file Readme in altre lingue (l'inglese resta), i dati del gioco non vengono toccati. "Comprimi la cartella con NTFS": compact /c, trasparente per il gioco, non servono diritti di amministratore; saltata su file system non NTFS
- Altro: screenshot del gioco: la casella "Screenshot del gioco: da TGA a PNG dopo l'uscita" (disattivata per impostazione predefinita). La conversione parte solo dopo l'uscita dal gioco, solo per gli screenshot di quel gioco, gli originali vengono conservati, con un limite di 60 secondi. Si disattiva eliminando `Screenshots_PNG.txt` accanto a Launch.bat
- build.bat: se Python non viene trovato e la cartella python_installer (o tools, o accanto a build.bat) contiene un installer python-*.exe, la build propone di installarlo per l'utente corrente senza diritti di amministratore. Il Portabilizer.exe già pronto non richiede Python. L'installer stesso non fa parte del repository

## v10.2

- Giochi su disco: come exe principale viene scelta la build del gioco con patch (TRAOD_P4.exe) invece di `Launcher.exe`: senza diritti di amministratore il launcher si chiude in silenzio, e Launch.bat "non faceva nulla"
- L'immagine del disco `Discs\<label>.iso` ora viene creata anche quando il gioco era dentro un archivio (prima veniva saltata perché la cartella dell'installer era dentro la cartella di output)

## v10.1

- Installer su più dischi: i file `.cab` mancanti (secondo la tabella Media, per esempio `Release.cab` e `Common.cab` dal disco 2) vengono cercati accanto, nelle cartelle vicine e dentro l'archivio e collegati automaticamente all'installer; se un file è assente, il log dice chiaramente quale serve e su quale disco si trova
- Un archivio ZIP o di altro tipo con più cartelle di dischi (`диск 1`, `диск 2`) viene elaborato come un'unica operazione: l'installer di un archivio con un gioco su disco non viene più sostituito da `Launcher.exe` del disco

## v10.0

- Conversione di giochi su disco. Se si sceglie l'installer `.msi` di un vecchio gioco su disco, Portabilizer ora fa da sé quanto segue:
- legge le sue tabelle (le etichette dei dischi `TRAOD1`/`TRAOD2`, le voci di registro, le cartelle "da disco");
- sposta i file "da disco" (per esempio `Data\Audio`) nella cartella del gioco senza copiarli (non si spreca spazio);
- crea `Registry\<game>.reg` con le impostazioni che scriveva l'installer (nel registro utente, senza diritti di amministratore) e `keys.txt`, così che le impostazioni del gioco vengano conservate;
- crea un'immagine del primo disco `Discs\<label>.iso` dalla cartella che contiene l'installer (se ha `Data`); Launch.bat la monta prima dell'avvio e la smonta dopo;
- applica all'exe patch di compatibilità verificate (al momento: video VMR9 per impostazione predefinita per un vecchio motore, senza il quale il gioco va in crash nell'introduzione su Windows 10/11); l'originale viene salvato come `.bak`
- Se non c'è un installer (cartella di gioco pronta), il log mostra indizi sull'exe: quali chiavi di registro legge e se controlla la presenza di un disco
- Corretto: `{ROOT}` in `.reg` veniva sostituito con barre rovesciate singole (in `.reg` servono doppie); le impostazioni salvate ora vengono caricate prima dei file `.reg` principali, così i percorsi restano corretti dopo lo spostamento della cartella
- Note sulla conversione dei dischi: `docs/AoD_notes.md`

## v9.4

- Vecchi giochi su disco: cartella di lavoro all'avvio. Se l'exe è in `bin` e accanto a `bin` c'è `data`, Launch.bat esegue il gioco dalla radice dell'installazione (altrimenti non trova i propri dati e va in crash durante il caricamento)
- Una cartella `Discs` accanto a Launch.bat: le immagini `*.iso` al suo interno vengono montate prima dell'avvio e smontate dopo l'uscita del programma (come "Monta" in Esplora file, senza diritti di amministratore)
- Una cartella `Registry` accanto a Launch.bat: i file `*.reg` vengono caricati nel registro utente prima dell'avvio (`{ROOT}` al loro interno viene sostituito con il percorso della cartella portatile); le chiavi di `Registry\keys.txt` vengono salvate in `Registry\saved` dopo l'uscita e caricate la volta successiva
- A questo scopo viene creato `Portable.ps1`; senza le cartelle `Discs` e `Registry` Launch.bat funziona come prima

## v9.3.5

- Exe principale: gli helper di servizio di InstallShield (_ISDel.exe e simili) non vengono più scelti come programma

## v9.3.4

- MSI: prima dell'estrazione si controlla quali file non compressi mancano accanto all'msi (per esempio non tutti i file del secondo disco). Tali file vengono saltati, tutto il resto viene estratto; l'elenco dei file saltati viene scritto nel log

## v9.3.3

- MSI: i file del componente DirectX9 (la cartella DirectX9 sul disco) vengono saltati durante l'estrazione, senza di essi msiexec falliva con l'errore 1309

## v9.3.2

- Pacchetti MSI che richiedono il motore InstallScript (isscript.msi, servono diritti di amministratore): l'estrazione senza installazione ora viene ritentata su una copia temporanea del pacchetto senza le azioni InstallScript. msiexec.log resta nella cartella del risultato

## v9.3.1

- Corretta l'estrazione MSI senza installazione: msiexec riceveva un parametro TARGETDIR formattato in modo errato (con spazi nel percorso) e mostrava la guida invece di lavorare

## v9.3

- Nuova scheda "Immagine ISO": crea da una cartella con i file di un disco un'immagine ISO con l'etichetta di volume richiesta (per esempio TRAOD1). Per i vecchi giochi che chiedono di inserire il disco: l'immagine si monta con il clic destro "Monta" (Windows 10 e 11), compare come unità DVD con quell'etichetta e il gioco vede il "disco"
- L'immagine viene creata senza programmi di terze parti (ISO 9660 e Joliet: nomi lunghi e Unicode, file fino a 4 GB)
- Tradotto in tutte le 34 lingue

## v9.2

- Collegamento sul desktop: dopo la creazione Portabilizer chiede se creare un collegamento. Con un doppio clic avvia il programma dalla cartella portatile
- L'icona del collegamento è presa dal programma stesso; se l'exe non ha un'icona, si usa un .ico vicino o l'icona indicata nell'autorun.inf del disco
- La cartella del risultato contiene Create_Shortcut.bat: se la cartella è stata spostata, eseguirlo e il collegamento viene ricreato. La scheda "Cronologia" ha un pulsante "Collegamento sul desktop" per le cartelle già create
- Corretto: le finestre "Apri"/"Salva" nei programmi portatili non mostrano più "Location is not available". Launch.bat ora crea in Data le cartelle Desktop, Downloads, Music, Pictures, Videos e Saved Games (prima non esistevano, e Windows apriva la finestra di dialogo proprio lì). Per le cartelle già create basta ricreare Launch.bat con la modalità "Solo Launch.bat" o creare manualmente queste cartelle in Data
- Tradotto in tutte le 34 lingue

## v9.1

- Lingua dell'interfaccia: una scheda "Lingua" (con un globo), come nelle impostazioni di Windows: ogni lingua è mostrata con il proprio nome e, sotto, il nome nella lingua dell'interfaccia. Finestra, suggerimenti, registro, finestre di dialogo e cronologia sono tradotti. Cambiando lingua la finestra si riavvia; le impostazioni vengono mantenute
- Lingue: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Al primo avvio viene usata la lingua di Windows (se è tra quelle tradotte), altrimenti l'inglese
- Il file portabilizer.log viene ancora scritto in russo, il che facilita l'analisi degli errori

## v9.0

- Non serve installare librerie: il programma vede quali servono a un gioco o a un'app e propone di metterle accanto all'exe (i file sono integrati in Portabilizer)
- DirectX: giugno 2010 e versioni precedenti 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) per i vecchi giochi
- Visual C++ 2010, 2012, 2013 e 2015-2022, OpenAL (insieme a wrap_oal.dll)
- I set Cab che il programma non riesce a leggere da solo non vengono più saltati: l'estrazione è affidata a expand.exe (Windows)
- Il set di librerie viene creato con lo script tools/collect_redist.bat

## v8.9

- Modalità R: un exe normale non viene più copiato ma spostato nella cartella App. Su un solo disco è istantaneo e non richiede spazio extra (prima durante l'operazione serviva il doppio dello spazio)
- Per archivi e installer la modalità R richiede ancora spazio: vengono prima estratti e solo dopo l'origine viene eliminata. Puoi estrarre su un altro disco con il campo "Destinazione"
- Sono stati aggiornati il suggerimento e la finestra di conferma della modalità R
- Icone a matita in pixel (blu per la versione normale, rossa per R) con il tema "Classico (di sistema)"; gli altri temi mantengono icone morbide

## v8.8

- Controllo degli aggiornamenti: il programma controlla da solo GitHub Releases e avvisa quando esce una nuova versione (si può disattivare con la casella nella scheda "Versioni")
- Funziona meglio con Portabilizer Launcher: versioni in elenco, descrizione delle novità, installazione con un clic

## v8.7

- Temi: chiaro, scuro, temi rossi per la modalità R, scegli il tuo colore
- Ricerca automatica di un 7-Zip installato
- Librerie DirectX nel programma (compare una finestra se a un gioco mancano)
- Avvio senza richiesta UAC per i programmi che chiedono i diritti di amministratore
- Rimosso un suggerimento duplicato sulla memoria
