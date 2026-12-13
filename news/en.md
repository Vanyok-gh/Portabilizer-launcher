# What's new in Portabilizer

## v11.9

- New program strings are translated into all interface languages
- Qt window: captions, buttons and dialogs that stayed in Russian are now translated

## v11.8

- Qt window: Mode R (radical) now works right in the new window, no need to open the old one. The version is switched on the "Versions" tab, the window turns red, and confirmation is asked before the source is deleted. Several folders or discs are entered in the "File or folder" field separated by " | " (in Mode R the "Folder..." button appends a folder to the list). The "Portabilizer (R)" shortcut opens the Qt window directly in Mode R
- Qt window: "Waves" background (soft waves like console screensavers, with no beginning or end; the default, can be switched to color blobs). The "Full mode" button moved from the window corner to the "Appearance" tab and is now called "Old version"
- Qt window: animated background. An "Add animated image" button (GIF, WebP, APNG); optionally the end of the clip fades smoothly into the beginning so that no seam is visible. The clip is loaded into memory with a limit of about 256 MB
- Shortcut: desktop icons are refreshed after it is created, and if it could not be created, the reason is written to the log
- X-Ray games from GOG: the game language (voice-over and texts) is placed from `languages` into `localization`, as the installer does. Without this the game crashed at the intro with a black screen
- At the end of the work the log shows how long each stage took
- Faster virus scanning: the archive itself is not scanned (what is unpacked from it is scanned, before anything from it is run), and an already scanned `Extracted_archive` is not scanned again at the end
- X-Ray games from a GOG installer: the game closed right after launch because `fsgame.ltx` has no save and log paths (the installer adds them). Portabilizer now adds them itself, the previous file is kept as `fsgame.ltx.orig`. For an already built folder, run the "Launch.bat only" mode
- Connecting an external antivirus (MalwareTrace and others) via protocol 1-10, described in `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer sends it files (`--check <path> --json`), continues on "clean", pauses on "suspicious" (open the antivirus / continue at your own risk / stop), and stops on a threat. If there is no antivirus or it does not respond using the protocol, the Microsoft Defender scan works as before

## v11.7

- The release archive now contains a `source` folder with the source code: if the computer blocks `Portabilizer.exe`, `Portabilizer.bat` runs the program through Python itself (before, it said that `portabilizer_v8.py` was missing)
- Qt window: after changing the language it restarts in Qt (before, the old window opened); the language list is readable with any theme
- New "X-Ray: replace fsgame.ltx with the standard one" checkbox (in both windows, `--force-fsgame` switch): a fallback if the game fails to start because of paths in fsgame.ltx, which differ between distributions. The previous file is saved as fsgame.ltx.orig, the data folder is created in App\\_appdata_
- Qt window: added the "Diagnostics", "Versions" (update check), "ISO image" and "Language" tabs. The language now applies in the new window too. Mode R and "Several discs" are opened with the "Full mode" button
- X-Ray games: if the data folder from `fsgame.ltx` (`$app_data_root$`: saves, logs, settings) does not exist, Portabilizer creates it. Without it the game closed right after start with the error `assertion failed: path_exist($app_data_root$)`. For an already built folder, run the "Launch.bat only" mode
- Qt window: the same settings as in the full window. "Appearance": themes (including your own and red ones for R), "Custom color", interface size, window transparency, color matching to the image. "Converter": launch mode (UAC) and checkboxes (TGA to PNG, disabling fullscreen optimizations, removing extras, NTFS compression). The new captions are in Russian only for now
- Portabilizer.exe now opens the new Qt window (PySide6 is built into the exe). The "Full mode" button opens the old window with all tabs, where "Appearance" -> "New window (Qt)" takes you back. To open the old window directly: `--classic` switch; the R version opens in the old window. If Qt fails to start, the old window opens
- New Qt window: "History" tab (retry, run, shortcut, deleting the copy and the source)
- The background image in the old window now fills the whole window in width and height (cropped at the edges, adjusted on resize) instead of sitting small on white
- Trial new Qt window (`Portabilizer-qt.bat`, requires PySide6): "Converter" and "Appearance" tabs, translucent elements, your own image or a moving background. The old window remains the main one, the new one is not yet included in `Portabilizer.exe`
- "Custom color": the window background really takes the chosen color, the neutral background is no longer reddish
- Old window "Appearance": interface size, window transparency, background image with color matching
- The new captions are in Russian only for now
- GOG installers where the game is in `-1.bin`, `-2.bin` (RAR volumes): in the "Auto" and "Extract only" modes Portabilizer unpacks them itself, without running the installer and without administrator rights
- Virus scan with Microsoft Defender: before the work starts, the source file (with volumes and `.bin`) or folder is scanned, and after unpacking the result is scanned. A nested installer is scanned before it is run
- On a threat you can delete the files, quarantine them (Defender decides) or continue anyway with a second confirmation. If the scan fails, this does not count as "clean": the program asks whether to continue
- On the command line: `--on-threat=stop|delete|quarantine|continue` (default `stop`, `continue` requires `--yes`) and `--unscanned-ok`
- The new captions are in Russian only for now

## v11.6

- X-Ray 1.5 games: default controls are written to `_appdata_\user.ltx` during the build, so the keys work right away, without going into the settings and clicking "Default". Controls you have already configured are not changed
- Minor technical fixes and changes

## v11.5

- Inno Setup / ISDone repacks: if ISDone showed an error window (for example, `Runtime error 202`) but the exit code stayed zero, unpacking used to count as successful: the program remembered the configuration in `archives.cfg` and deleted the working folder. Now such a run counts as failed, and the `ISDone_work` working folder is kept for analysis
- If Windows does not allow the built unpacker to run (WinError 5, "Access is denied"), the log now shows a clear explanation instead of a cryptic error: on computers with a policy that forbids running new and modified programs, unpacking an ISDone repack is impossible. The portable folder has to be made on another computer and moved over

## v11.4

- Unreal Engine games in a Development build (exe in `Binaries\Win64` without `-Shipping` in the name) are now recognized the same way as Shipping: `Launch.bat` runs the project exe directly, not the root launcher that asks to install DirectX and Visual C++ into the system (a dead end on a computer without administrator rights)
- If the source is an Unreal project folder and an `Engine` folder lies next to it, Portabilizer takes both: the project folder (with its original name) and `Engine` appear in `App`. If there is no `Engine` next to it, a warning appears in the log and the report: without it the game closes right after launch, so choose the build root (the folder containing both `Engine` and the project folder) or an archive of it

## v11.3

- The password for Inno Setup / ISDone repack archives is found automatically: if there are external archives (`.bin`) next to the installer and no `archives.cfg`, Portabilizer extracts the setup script from the installer with `innounp`, finds the password in it and writes `archives.cfg` next to the installer. Fallback password variants found are written to the log. Unpacking then continues by itself
- Unpacking repacks no longer fails because of memory: the srep `Memory` setting in `cls.ini` is not lowered (at 50% unpacking failed with the "broken compressed data" error)
- A ready folder with a program or game, without an installer, can be used as the source: it is copied into `App` with a progress bar and cancel, the main exe is found as usual (you can specify your own, including a full path inside the folder). A folder with an installer is still processed as before
- A "Choose folder..." button was added next to "Several discs...": the folder is chosen for porting rather than opened as an archive
- X-Ray 1.6 engine games (with `xrRender_R4.dll`): if there is no `_appdata_\user.ltx` game settings file yet, one is created with the DirectX 11 renderer. The old DirectX 9 renderer fails to compile shaders on some graphics cards (verified on integrated Intel UHD 630), and the game closes with a graphics card error. An existing `user.ltx` is not changed; for a card without DirectX 10/11 just set `renderer renderer_r1` in it
- The text of unpacking engine error windows is readable in the log again: Cyrillic no longer turns into question marks

## v11.2

- The archive configuration that worked (`arc.ini`) is remembered in `archives.cfg`: next time it is tried first, and there are no more unnecessary failed attempts with error windows
- Unpacking engine error windows are read and closed automatically, their text goes into the program log; on an unsupported compression method message the program moves on to the next configuration by itself
- The release build now embeds one more helper unpacking tool (`innounp.exe`) into the exe, just as `innoextract.exe` and 7-Zip were embedded before

## v11.1

- If a game on an old engine has no `fsgame.ltx` file (the installer script creates it during installation, so it is absent in unpacked form), Portabilizer creates a standard one in the game root. Without it such games crashed on start with `Cannot open file "fsgame.ltx"`. Saves and logs then go to `App\_appdata_`, that is, inside the portable folder. The set was tested on one game; if you have the real file, put it in place of the created one
- Smarter choice of the main exe in a folder with a dozen files: an exe whose name matches the program name has priority; with both 32-bit and 64-bit copies, the 64-bit one is taken; editors, configurators and servers go to the end of the queue. You are asked to choose only when the candidates are truly equal
- The `redist`, `prereq`, `directx` and similar folders are treated as service folders: installers in them (for example, `D3D11Install.exe` in Steam versions) are not taken for the game and are listed in the system components report
- Test utilities (`testapp`) and exe files from the `dedicated`, `server`, `editor` folders go to the end of the queue: for games with several exe files in `bin` the main one is chosen without extra questions
- Inno installer parts check (`name-1.bin`, `name-2.bin`…): missing, empty and partially downloaded parts are named in the log before unpacking starts
- If system component installers (Visual C++, PhysX, DirectX, OpenAL, .NET) are found inside `App`, `Install_redist.bat` is created next to the result: it installs them silently one by one (once, as administrator, on the computer with the game)

## v11.0

- The recommendations panel no longer stays silent after a failure: there are hints for the "installer not found on the discs" and "installation failed" cases, and if there is no ready-made hint, the panel says so and points to the log
- After porting, the program tells you if there are system component installers (PhysX, Visual C++, DirectX, .NET) inside `App`: they need to be installed once on the computer you will play on, and this requires administrator rights
- An archive that contains neither a program nor an installer, only disc images (`.iso`), is now handled as a set of game discs: the images are unpacked in number order and searched for an installer. Before, such an archive ended with the "Main exe not found" error
- "Disable fullscreen optimizations (old games)" checkbox (`--nofso` on the command line): old games on Windows 10/11 no longer go black or flicker with it. `Launch.bat` sets the compatibility layer for the game only for the duration of the run, the registry is not changed and no administrator rights are needed. If the exe uses DirectDraw or Direct3D 8, a hint to enable it appears in the log and recommendations
- InstallShield: the subfolder for groups like `Common<Name>` is now derived from the cabinet structure (an empty top-level folder with that name), not only for two known groups. The `setup.inx` script is encrypted, so this is a guess: the program notes it in the log. The known `CommonBundles` and `CommonSettings` work as before
- 110 new phrases were translated into all the program languages (failure hints, post-porting report, compatibility checkbox, "Several discs" mode, NTFS compression and more). Before, they were shown in Russian
- `.pyc` files and `__pycache__` folders were removed from the repository and `.gitignore` was added: the Python cache no longer gets into commits
- Setting rows on the "Converter" tab (mode, launch, checkboxes) wrap to a new line if the window is narrow: before, some checkboxes were cut off and not visible

## v10.9

- Technical changes

## v10.8

- The fallback `Portabilizer.bat` and `Portabilizer (R).bat` got smarter. They run `Portabilizer.exe`, and if the computer blocks it (`Access is denied` on school and work computers), they say so and open Portabilizer through Python themselves. This requires Python with Tkinter installed and `portabilizer_v8.py` next to them, in the `source` subfolder, in `..\source` or one level up (the launcher puts the sources into `source` itself)
- `build.bat` and the release process take these bat files from `assets\bat`, so `dist` and the archive contain identical files
- The version in the program was fixed: release 10.7 was built with the number 10.6

## v10.7

- Technical changes

## v10.6

- Technical changes

## v10.5

- The 7-Zip "Cannot create symbolic link" error (archives from macOS/Linux) no longer stops unpacking if it is the only cause of failure: Windows without administrator rights does not create such links, but the other files are unpacked and that is enough
- Fallback launch: `Portabilizer.bat` and `Portabilizer (R).bat` now lie next to `Portabilizer.exe`. On some restricted computers (for example, work ones) the exe does not open on double-click but does open through the bat

## v10.4

- New installer type: InstallShield disc (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Files are read from the cabinets directly, without running the installer and without administrator rights; MD5 is checked for every file. Only the game is taken from the disc (without DirectX, Adobe Reader, TeamSpeak and other languages), installers such as PhysX are put into `App\_redist` and installed once on the gaming computer

## v10.3

- Disc games and new installer types: a game on several discs in one task with the "Several discs..." button next to the "File" field. Add folders, archives (zip, 7z, rar) and iso images one by one, the order does not matter. The discs are laid out in a working folder under Latin names (Disc1, Disc2...), which removes error 1311 caused by Cyrillic in paths. Source folders are not changed (the working copy is made with hard links). The installer with the disc table is found automatically, the .cab files of the second disc are attached automatically; the working copy is deleted after a successful build
- A `Discs\<label>.iso` image is built for each disc, the volume labels (TRAOD1, TRAOD2) are taken from the installer, not from folder names
- A game disc without a volume label in the msi is recognized by Setup.exe/AutoRun.exe next to the msi; a disc msi is searched for before an ordinary installer. A single folder (game disc) in the "File" field goes the same way as a single disc
- Settings files that the installer writes with INI commands (the IniFile table) are created during disc conversion. For one game this is `Locale.ini`: without it the game closed with the `Failed to load 'Locale.ini'` error. The registry key for `Registry\keys.txt` is taken from `SOFTWARE\...`, not from file associations
- New type: Relic installer (gameInst.exe + Data\Install.lua). The game is laid out straight from Data following the installer list (files and .zip), without an 8 GB copy of the disc and without running gameInst.exe; MD5 is checked for every file. The registry (HKCU) is written and the VC++ 2005 SP1 runtime is added. It also works for a disc inside an archive: files are moved (after the MD5 check), the free space needed is about the size of the game. The product key is not included in the image; if the game needs online activation on Relic servers that no longer exist, the content may stay locked
- DirectX and Visual C++: Visual C++ 2005 and 2008 (side-by-side): the program reads the exe manifest, finds out which Microsoft.VC80/VC90 CRT or OpenMP version is needed and, if it is not in the system (WinSxS), puts a suitable set from the dx folder next to the game. No administrator rights are needed. If the required version is not available, the log and notes say which one it is. Built in: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) and OpenMP for them
- New modules pzp_lzx.py and pzp_cab.py: reading cab files with LZX compression (vcredist, msi, exe packages) in pure Python. tools/collect_sxs.py collects sets from vcredist_*.exe, msi, merge modules and zip into the dx folder: to add another version, give it the required vcredist
- Missing DirectX/VC++ libraries are searched for not only in the exe but also in the dll files next to it (in one game `d3dx9_30.dll` is needed by the engine dll). DX_fix.bat takes the game bitness (x86/x64) into account and puts only the missing libraries (before, it always took x64 and copied all 101 files, which broke 32-bit games)
- The dx folder is also searched for next to Portabilizer.exe, not only inside the exe; build.bat warns if dx is not found
- Mode R and result size: Mode R works with folders and several discs. After verified success the source folders and files (all volumes for archives) and temporary copies are deleted. A disk root and user folders (Downloads, Desktop, Documents) are never deleted. In Mode R a Relic disc is not copied but moved into App. The description on the "Versions" tab and the hint in the confirmation window were updated
- Two optional checkboxes on the main tab (off by default, the choice is remembered). "Remove extras": removes VC++/DirectX/.NET installers, uninstallers, service msi files and Readme files in other languages (English stays) from App, game data is not touched. "Compress folder with NTFS": compact /c, transparent to the game, no administrator rights needed; skipped on non-NTFS
- Other: game screenshots: the "Game screenshots: TGA to PNG after exit" checkbox (off by default). Conversion runs only after you exit the game, only for this game's screenshots, the originals are kept, with a 60-second limit. It is turned off by deleting `Screenshots_PNG.txt` next to Launch.bat
- build.bat: if Python is not found and the python_installer folder (or tools, or next to build.bat) contains a python-*.exe installer, the build offers to install it for the current user without administrator rights. The ready Portabilizer.exe does not need Python. The installer itself is not part of the repository

## v10.2

- Disc games: the patched game build (TRAOD_P4.exe) is chosen as the main exe instead of `Launcher.exe`: without administrator rights the launcher closes silently, and Launch.bat "did nothing"
- The `Discs\<label>.iso` disc image is now also created when the game was inside an archive (before, it was skipped because the installer folder was inside the output folder)

## v10.1

- Multi-disc installers: missing `.cab` files (per the Media table, for example `Release.cab` and `Common.cab` from disc 2) are searched for alongside, in neighboring folders and inside the archive and attached to the installer automatically; if a file is absent, the log says plainly which one is needed and on which disc it is
- A ZIP/archive with several disc folders (`диск 1`, `диск 2`) is processed as one task: the installer from an archive with a disc game is no longer replaced by `Launcher.exe` from the disc

## v10.0

- Disc game conversion. If you chose the `.msi` installer of an old game from a disc, Portabilizer now does the following itself:
- reads its tables (the `TRAOD1`/`TRAOD2` disc labels, registry entries, "from disc" folders);
- moves the "from disc" files (for example, `Data\Audio`) into the game folder without copying them (no space is wasted);
- creates `Registry\<game>.reg` with the settings the installer used to write (into the user registry, no administrator rights needed) and `keys.txt`, so that game settings are kept;
- builds an image of the first disc `Discs\<label>.iso` from the folder containing the installer (if it has `Data`); Launch.bat mounts it before launch and unmounts it afterwards;
- applies verified compatibility patches to the exe (currently: VMR9 video by default for one old engine, without which the game crashes at the intro on Windows 10/11); the original is saved as `.bak`
- If there is no installer (a ready game folder), the log shows hints about the exe: which registry keys it reads and whether it checks for a disc
- Fixed: `{ROOT}` in `.reg` was substituted with single backslashes (`.reg` needs double ones); saved settings are now loaded before the main `.reg` files, so paths stay correct after moving the folder
- Disc conversion notes: `docs/AoD_notes.md`

## v9.4

- Old disc games: launch working folder. If the exe is in `bin` and there is `data` next to `bin`, Launch.bat runs the game from the installation root (otherwise it does not find its data and crashes while loading)
- A `Discs` folder next to Launch.bat: `*.iso` images from it are mounted before launch and unmounted after the program exits (like "Mount" in Explorer, no administrator rights needed)
- A `Registry` folder next to Launch.bat: `*.reg` files are loaded into the user registry before launch (`{ROOT}` in them is replaced with the path to the portable folder); keys from `Registry\keys.txt` are saved to `Registry\saved` after exit and loaded next time
- `Portable.ps1` is created for this; without the `Discs` and `Registry` folders Launch.bat works as before

## v9.3.5

- Main exe: InstallShield service helpers (_ISDel.exe and the like) are no longer chosen as the program

## v9.3.4

- MSI: before unpacking, it is checked which uncompressed files are missing next to the msi (for example, not all files of the second disc). Such files are skipped, everything else is unpacked; the list of skipped files is written to the log

## v9.3.3

- MSI: files of the DirectX9 component (the DirectX9 folder on the disc) are skipped during unpacking, without them msiexec failed with error 1309

## v9.3.2

- MSI packages that need the InstallScript engine (isscript.msi, administrator rights required): extraction without installation is now retried on a temporary copy of the package without the InstallScript actions. msiexec.log remains in the result folder

## v9.3.1

- Fixed MSI extraction without installation: msiexec received an incorrectly formatted TARGETDIR parameter (with spaces in the path) and showed help instead of working

## v9.3

- New "ISO image" tab: builds an ISO image with the required volume label (for example, TRAOD1) from a folder with disc files. For old games that ask to insert the disc: the image is mounted with right-click "Mount" (Windows 10 and 11), appears as a DVD drive with that label, and the game sees the "disc"
- The image is made without third-party programs (ISO 9660 and Joliet: long names and Unicode, files up to 4 GB)
- Translated into all 34 languages

## v9.2

- Desktop shortcut: after the build Portabilizer asks whether to create a shortcut. Double-clicking it runs the program from the portable folder
- The shortcut icon is taken from the program itself; if the exe has no icon, a nearby .ico or the icon from the disc's autorun.inf is used
- The result folder contains Create_Shortcut.bat: if the folder was moved, run it and the shortcut is created again. The "History" tab has a "Desktop shortcut" button for already built folders
- Fixed: "Open"/"Save" windows in portable programs no longer show "Location is not available". Launch.bat now creates the Desktop, Downloads, Music, Pictures, Videos and Saved Games folders in Data (before, they did not exist, and Windows opened the dialog exactly there). For already built folders, just recreate Launch.bat with the "Launch.bat only" mode or create these folders in Data manually
- Translated into all 34 languages

## v9.1

- Interface language: a "Language" tab (with a globe), like in Windows settings: each language is shown in its own name with the name in the interface language below it. The window, hints, log, dialogs and history are translated. Changing the language restarts the window; your settings are kept
- Languages: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- On first launch the Windows language is used (if it is among the translated ones), otherwise English
- The portabilizer.log file is still written in Russian, which makes errors easier to sort out

## v9.0

- No need to install libraries: the program sees which ones a game or app needs and offers to put them next to the exe (the files are built into Portabilizer)
- DirectX: June 2010 and older 2005-2009 releases (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) for old games
- Visual C++ 2010, 2012, 2013 and 2015-2022, OpenAL (together with wrap_oal.dll)
- Cab sets that the program cannot read itself are no longer skipped: extraction is handled by expand.exe (Windows)
- The library set is built by the tools/collect_redist.bat script

## v8.9

- Mode R: a regular exe is no longer copied but moved into the App folder. On one drive this is instant and needs no extra space (before, twice the space was needed while it ran)
- For archives and installers, Mode R still needs space: they are extracted first, and only then is the source deleted. You can extract to another drive using the "Where to" field
- The Mode R hint and confirmation window were updated
- Pixel pen icons (blue for the regular version, red for R) with the "Classic (system)" theme; other themes keep smooth icons

## v8.8

- Update check: the program checks GitHub Releases itself and tells you when a new version is out (can be turned off with the checkbox on the "Versions" tab)
- Works better with Portabilizer Launcher: versions as a list, a "what's new" description, one-click install

## v8.7

- Themes: light, dark, red themes for Mode R, choose your own colour
- Automatic search for an installed 7-Zip
- DirectX libraries inside the program (a dialog appears if a game is missing them)
- Launch without a UAC prompt for programs that ask for administrator rights
- Removed a duplicate memory hint
