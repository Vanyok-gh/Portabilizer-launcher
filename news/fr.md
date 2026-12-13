# Nouveautés de Portabilizer

## v11.9

- Les nouveaux textes du programme sont traduits dans toutes les langues de l'interface
- Fenêtre Qt : les libellés, boutons et boîtes de dialogue restés en russe sont désormais traduits

## v11.8

- Fenêtre Qt : le mode R (radical) fonctionne désormais directement dans la nouvelle fenêtre, inutile d'ouvrir l'ancienne. La version se change dans l'onglet "Versions", la fenêtre devient rouge et une confirmation est demandée avant la suppression de la source. Plusieurs dossiers ou disques se saisissent dans le champ "Fichier ou dossier", séparés par " | " (en mode R, le bouton "Dossier..." ajoute un dossier à la liste). Le raccourci "Portabilizer (R)" ouvre la fenêtre Qt directement en mode R
- Fenêtre Qt : fond "Vagues" (vagues douces comme les économiseurs d'écran des consoles, sans début ni fin ; par défaut, remplaçable par des taches de couleur). Le bouton "Mode complet" est passé du coin de la fenêtre à l'onglet "Apparence" et s'appelle désormais "Ancienne version"
- Fenêtre Qt : fond animé. Un bouton "Ajouter une image animée" (GIF, WebP, APNG) ; en option, la fin du clip se fond en douceur dans le début pour qu'aucune coupure ne soit visible. Le clip est chargé en mémoire avec une limite d'environ 256 MB
- Raccourci : les icônes du bureau sont actualisées après sa création et, s'il n'a pas pu être créé, la raison est inscrite dans le journal
- Jeux X-Ray de GOG : la langue du jeu (doublage et textes) est placée de `languages` vers `localization`, comme le fait l'installateur. Sans cela, le jeu plantait à l'introduction avec un écran noir
- À la fin du travail, le journal indique la durée de chaque étape
- Analyse antivirus plus rapide : l'archive elle-même n'est pas analysée (ce qui en est extrait l'est, avant toute exécution), et un `Extracted_archive` déjà analysé n'est pas réanalysé à la fin
- Jeux X-Ray issus d'un installateur GOG : le jeu se fermait juste après le lancement car `fsgame.ltx` ne contient pas les chemins des sauvegardes et des journaux (l'installateur les ajoute). Portabilizer les ajoute désormais lui-même, le fichier précédent est conservé sous le nom `fsgame.ltx.orig`. Pour un dossier déjà construit, lancez le mode "Launch.bat seulement"
- Connexion d'un antivirus externe (MalwareTrace et autres) via le protocole 1-10, décrit dans `docs/ANTIVIRUS_PROTOCOL.md` : Portabilizer lui envoie des fichiers (`--check <path> --json`), continue sur "sain", marque une pause sur "suspect" (ouvrir l'antivirus / continuer à vos risques / arrêter) et s'arrête sur une menace. S'il n'y a pas d'antivirus ou s'il ne répond pas selon le protocole, l'analyse Microsoft Defender fonctionne comme avant

## v11.7

- L'archive de publication contient désormais un dossier `source` avec le code source : si l'ordinateur bloque `Portabilizer.exe`, `Portabilizer.bat` lance lui-même le programme via Python (auparavant, il indiquait que `portabilizer_v8.py` était manquant)
- Fenêtre Qt : après un changement de langue, elle redémarre en Qt (auparavant, l'ancienne fenêtre s'ouvrait) ; la liste des langues est lisible avec tous les thèmes
- Nouvelle case "X-Ray : remplacer fsgame.ltx par le standard" (dans les deux fenêtres, option `--force-fsgame`) : une solution de secours si le jeu ne démarre pas à cause des chemins de fsgame.ltx, qui diffèrent d'une distribution à l'autre. Le fichier précédent est enregistré sous fsgame.ltx.orig, le dossier de données est créé dans App\\_appdata_
- Fenêtre Qt : ajout des onglets "Diagnostic", "Versions" (recherche de mises à jour), "Image ISO" et "Langue". La langue s'applique désormais aussi dans la nouvelle fenêtre. Le mode R et "Plusieurs disques" s'ouvrent avec le bouton "Mode complet"
- Jeux X-Ray : si le dossier de données de `fsgame.ltx` (`$app_data_root$` : sauvegardes, journaux, paramètres) n'existe pas, Portabilizer le crée. Sans lui, le jeu se fermait juste après le démarrage avec l'erreur `assertion failed: path_exist($app_data_root$)`. Pour un dossier déjà construit, lancez le mode "Launch.bat seulement"
- Fenêtre Qt : les mêmes réglages que dans la fenêtre complète. "Apparence" : thèmes (dont les vôtres et des rouges pour R), "Couleur personnalisée", taille de l'interface, transparence de la fenêtre, adaptation des couleurs à l'image. "Convertisseur" : mode de lancement (UAC) et cases à cocher (TGA vers PNG, désactivation des optimisations du plein écran, suppression du superflu, compression NTFS). Les nouveaux libellés ne sont pour l'instant qu'en russe
- Portabilizer.exe ouvre désormais la nouvelle fenêtre Qt (PySide6 est intégré à l'exe). Le bouton "Mode complet" ouvre l'ancienne fenêtre avec tous les onglets, où "Apparence" -> "Nouvelle fenêtre (Qt)" permet de revenir. Pour ouvrir directement l'ancienne fenêtre : option `--classic` ; la version R s'ouvre dans l'ancienne fenêtre. Si Qt ne démarre pas, l'ancienne fenêtre s'ouvre
- Nouvelle fenêtre Qt : onglet "Historique" (réessayer, exécuter, raccourci, suppression de la copie et de la source)
- L'image de fond de l'ancienne fenêtre remplit désormais toute la fenêtre en largeur et en hauteur (rognée sur les bords, ajustée au redimensionnement) au lieu d'apparaître petite sur du blanc
- Nouvelle fenêtre Qt à l'essai (`Portabilizer-qt.bat`, nécessite PySide6) : onglets "Convertisseur" et "Apparence", éléments translucides, votre propre image ou un fond animé. L'ancienne fenêtre reste la principale, la nouvelle n'est pas encore incluse dans `Portabilizer.exe`
- "Couleur personnalisée" : le fond de la fenêtre prend réellement la couleur choisie, le fond neutre n'est plus rougeâtre
- "Apparence" de l'ancienne fenêtre : taille de l'interface, transparence de la fenêtre, image de fond avec adaptation des couleurs
- Les nouveaux libellés ne sont pour l'instant qu'en russe
- Installateurs GOG où le jeu se trouve dans `-1.bin`, `-2.bin` (volumes RAR) : dans les modes "Auto" et "Extraction seule", Portabilizer les décompresse lui-même, sans exécuter l'installateur et sans droits d'administrateur
- Analyse antivirus avec Microsoft Defender : avant le début du travail, le fichier source (avec ses volumes et `.bin`) ou le dossier est analysé, et après la décompression le résultat est analysé. Un installateur imbriqué est analysé avant d'être exécuté
- En cas de menace, vous pouvez supprimer les fichiers, les mettre en quarantaine (Defender décide) ou continuer malgré tout avec une seconde confirmation. Si l'analyse échoue, cela ne compte pas comme "sain" : le programme demande s'il faut continuer
- En ligne de commande : `--on-threat=stop|delete|quarantine|continue` (par défaut `stop`, `continue` exige `--yes`) et `--unscanned-ok`
- Les nouveaux libellés ne sont pour l'instant qu'en russe

## v11.6

- Jeux X-Ray 1.5 : les commandes par défaut sont écrites dans `_appdata_\user.ltx` pendant la construction, les touches fonctionnent donc immédiatement, sans aller dans les paramètres ni cliquer sur "Par défaut". Les commandes que vous avez déjà configurées ne sont pas modifiées
- Corrections et changements techniques mineurs

## v11.5

- Repacks Inno Setup / ISDone : si ISDone affichait une fenêtre d'erreur (par exemple `Runtime error 202`) mais que le code de sortie restait nul, la décompression était auparavant considérée comme réussie : le programme mémorisait la configuration dans `archives.cfg` et supprimait le dossier de travail. Désormais, une telle exécution est considérée comme échouée et le dossier de travail `ISDone_work` est conservé pour analyse
- Si Windows n'autorise pas l'exécution du décompresseur construit (WinError 5, "Access is denied"), le journal affiche désormais une explication claire au lieu d'une erreur obscure : sur les ordinateurs dont la stratégie interdit d'exécuter des programmes nouveaux ou modifiés, il est impossible de décompresser un repack ISDone. Le dossier portable doit être créé sur un autre ordinateur puis transféré

## v11.4

- Les jeux Unreal Engine en version Development (exe dans `Binaries\Win64` sans `-Shipping` dans le nom) sont désormais reconnus comme les versions Shipping : `Launch.bat` exécute directement l'exe du projet, et non le lanceur racine qui demande d'installer DirectX et Visual C++ dans le système (une impasse sur un ordinateur sans droits d'administrateur)
- Si la source est un dossier de projet Unreal et qu'un dossier `Engine` se trouve à côté, Portabilizer prend les deux : le dossier du projet (avec son nom d'origine) et `Engine` apparaissent dans `App`. S'il n'y a pas de `Engine` à côté, un avertissement apparaît dans le journal et le rapport : sans lui, le jeu se ferme juste après le lancement, choisissez donc la racine de la version (le dossier contenant à la fois `Engine` et le dossier du projet) ou une archive de celle-ci

## v11.3

- Le mot de passe des archives de repacks Inno Setup / ISDone est trouvé automatiquement : s'il y a des archives externes (`.bin`) à côté de l'installateur et pas de `archives.cfg`, Portabilizer extrait le script d'installation de l'installateur avec `innounp`, y trouve le mot de passe et écrit `archives.cfg` à côté de l'installateur. Les variantes de secours du mot de passe trouvées sont inscrites dans le journal. La décompression continue ensuite d'elle-même
- La décompression des repacks n'échoue plus à cause de la mémoire : le réglage `Memory` de srep dans `cls.ini` n'est pas abaissé (à 50%, la décompression échouait avec l'erreur "broken compressed data")
- Un dossier prêt contenant un programme ou un jeu, sans installateur, peut servir de source : il est copié dans `App` avec une barre de progression et la possibilité d'annuler, l'exe principal est trouvé comme d'habitude (vous pouvez indiquer le vôtre, y compris avec un chemin complet à l'intérieur du dossier). Un dossier avec installateur est toujours traité comme avant
- Un bouton "Choisir un dossier..." a été ajouté à côté de "Plusieurs disques..." : le dossier est choisi pour le portage au lieu d'être ouvert comme une archive
- Jeux sur le moteur X-Ray 1.6 (avec `xrRender_R4.dll`) : s'il n'existe pas encore de fichier de paramètres `_appdata_\user.ltx`, il est créé avec le moteur de rendu DirectX 11. L'ancien moteur de rendu DirectX 9 ne parvient pas à compiler les shaders sur certaines cartes graphiques (vérifié sur une Intel UHD 630 intégrée), et le jeu se ferme avec une erreur de carte graphique. Un `user.ltx` existant n'est pas modifié ; pour une carte sans DirectX 10/11, il suffit d'y définir `renderer renderer_r1`
- Le texte des fenêtres d'erreur du moteur de décompression est de nouveau lisible dans le journal : le cyrillique ne se transforme plus en points d'interrogation

## v11.2

- La configuration d'archive qui a fonctionné (`arc.ini`) est mémorisée dans `archives.cfg` : la fois suivante, elle est essayée en premier, et il n'y a plus de tentatives ratées inutiles avec des fenêtres d'erreur
- Les fenêtres d'erreur du moteur de décompression sont lues et fermées automatiquement, leur texte va dans le journal du programme ; sur un message de méthode de compression non prise en charge, le programme passe de lui-même à la configuration suivante
- La version publiée intègre désormais dans l'exe un outil de décompression auxiliaire supplémentaire (`innounp.exe`), tout comme `innoextract.exe` et 7-Zip étaient intégrés auparavant

## v11.1

- Si un jeu sur un ancien moteur n'a pas de fichier `fsgame.ltx` (le script de l'installateur le crée pendant l'installation, il est donc absent sous forme décompressée), Portabilizer en crée un standard à la racine du jeu. Sans lui, ces jeux plantaient au démarrage avec `Cannot open file "fsgame.ltx"`. Les sauvegardes et journaux vont alors dans `App\_appdata_`, c'est-à-dire à l'intérieur du dossier portable. L'ensemble a été testé sur un seul jeu ; si vous avez le vrai fichier, mettez-le à la place de celui qui a été créé
- Choix plus intelligent de l'exe principal dans un dossier contenant une douzaine de fichiers : un exe dont le nom correspond au nom du programme est prioritaire ; s'il existe des copies 32-bit et 64-bit, la 64-bit est retenue ; les éditeurs, configurateurs et serveurs passent en fin de file. On ne vous demande de choisir que lorsque les candidats sont réellement équivalents
- Les dossiers `redist`, `prereq`, `directx` et similaires sont traités comme des dossiers de service : les installateurs qu'ils contiennent (par exemple `D3D11Install.exe` dans les versions Steam) ne sont pas pris pour le jeu et sont listés dans le rapport des composants système
- Les utilitaires de test (`testapp`) et les fichiers exe des dossiers `dedicated`, `server`, `editor` passent en fin de file : pour les jeux avec plusieurs fichiers exe dans `bin`, le principal est choisi sans questions supplémentaires
- Vérification des parties d'installateurs Inno (`name-1.bin`, `name-2.bin`…) : les parties manquantes, vides ou partiellement téléchargées sont nommées dans le journal avant le début de la décompression
- Si des installateurs de composants système (Visual C++, PhysX, DirectX, OpenAL, .NET) sont trouvés dans `App`, `Install_redist.bat` est créé à côté du résultat : il les installe silencieusement un par un (une seule fois, en tant qu'administrateur, sur l'ordinateur qui contient le jeu)

## v11.0

- Le panneau de recommandations ne reste plus muet après un échec : il y a des conseils pour les cas "installateur introuvable sur les disques" et "échec de l'installation", et s'il n'existe pas de conseil tout prêt, le panneau le dit et renvoie au journal
- Après le portage, le programme indique s'il y a des installateurs de composants système (PhysX, Visual C++, DirectX, .NET) dans `App` : il faut les installer une fois sur l'ordinateur sur lequel vous jouerez, et cela nécessite des droits d'administrateur
- Une archive qui ne contient ni programme ni installateur, seulement des images disque (`.iso`), est désormais traitée comme un ensemble de disques de jeu : les images sont décompressées dans l'ordre des numéros et on y cherche un installateur. Auparavant, une telle archive se terminait par l'erreur "Exe principal introuvable"
- Case "Désactiver les optimisations du plein écran (anciens jeux)" (`--nofso` en ligne de commande) : avec elle, les anciens jeux sous Windows 10/11 ne deviennent plus noirs et ne scintillent plus. `Launch.bat` applique la couche de compatibilité au jeu uniquement pendant son exécution, le registre n'est pas modifié et aucun droit d'administrateur n'est nécessaire. Si l'exe utilise DirectDraw ou Direct3D 8, un conseil pour l'activer apparaît dans le journal et les recommandations
- InstallShield : le sous-dossier des groupes tels que `Common<Name>` est désormais déduit de la structure du cabinet (un dossier vide de premier niveau portant ce nom), et pas seulement pour deux groupes connus. Le script `setup.inx` est chiffré, il s'agit donc d'une supposition : le programme le note dans le journal. Les `CommonBundles` et `CommonSettings` connus fonctionnent comme avant
- 110 nouvelles phrases ont été traduites dans toutes les langues du programme (conseils en cas d'échec, rapport après portage, case de compatibilité, mode "Plusieurs disques", compression NTFS et plus). Auparavant, elles s'affichaient en russe
- Les fichiers `.pyc` et les dossiers `__pycache__` ont été retirés du dépôt et `.gitignore` a été ajouté : le cache Python n'entre plus dans les commits
- Les lignes de réglages de l'onglet "Convertisseur" (mode, lancement, cases à cocher) passent à la ligne si la fenêtre est étroite : auparavant, certaines cases étaient coupées et invisibles

## v10.9

- Changements techniques

## v10.8

- Les fichiers de secours `Portabilizer.bat` et `Portabilizer (R).bat` sont devenus plus intelligents. Ils exécutent `Portabilizer.exe` et, si l'ordinateur le bloque (`Access is denied` sur les ordinateurs d'école et de travail), ils le signalent et ouvrent eux-mêmes Portabilizer via Python. Cela nécessite que Python avec Tkinter soit installé et que `portabilizer_v8.py` se trouve à côté d'eux, dans le sous-dossier `source`, dans `..\source` ou un niveau plus haut (le lanceur place lui-même les sources dans `source`)
- `build.bat` et le processus de publication prennent ces fichiers bat dans `assets\bat`, de sorte que `dist` et l'archive contiennent des fichiers identiques
- La version affichée dans le programme a été corrigée : la version 10.7 avait été construite avec le numéro 10.6

## v10.7

- Changements techniques

## v10.6

- Changements techniques

## v10.5

- L'erreur 7-Zip "Cannot create symbolic link" (archives de macOS/Linux) n'arrête plus la décompression si elle est la seule cause d'échec : Windows sans droits d'administrateur ne crée pas de tels liens, mais les autres fichiers sont décompressés et cela suffit
- Lancement de secours : `Portabilizer.bat` et `Portabilizer (R).bat` se trouvent désormais à côté de `Portabilizer.exe`. Sur certains ordinateurs restreints (par exemple professionnels), l'exe ne s'ouvre pas par double-clic mais s'ouvre via le bat

## v10.4

- Nouveau type d'installateur : disque InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Les fichiers sont lus directement dans les cabinets, sans exécuter l'installateur et sans droits d'administrateur ; le MD5 de chaque fichier est vérifié. Seul le jeu est pris sur le disque (sans DirectX, Adobe Reader, TeamSpeak ni les autres langues), les installateurs tels que PhysX sont placés dans `App\_redist` et installés une seule fois sur l'ordinateur de jeu

## v10.3

- Jeux sur disque et nouveaux types d'installateurs : un jeu sur plusieurs disques en une seule tâche avec le bouton "Plusieurs disques..." à côté du champ "Fichier". Ajoutez un par un des dossiers, des archives (zip, 7z, rar) et des images iso, l'ordre n'a pas d'importance. Les disques sont disposés dans un dossier de travail sous des noms latins (Disc1, Disc2...), ce qui supprime l'erreur 1311 causée par le cyrillique dans les chemins. Les dossiers sources ne sont pas modifiés (la copie de travail est faite avec des liens physiques). L'installateur contenant la table des disques est trouvé automatiquement, les fichiers .cab du second disque sont rattachés automatiquement ; la copie de travail est supprimée après une construction réussie
- Une image `Discs\<label>.iso` est construite pour chaque disque, les noms de volume (TRAOD1, TRAOD2) sont tirés de l'installateur et non des noms de dossiers
- Un disque de jeu sans nom de volume dans le msi est reconnu grâce à Setup.exe/AutoRun.exe à côté du msi ; un msi de disque est recherché avant un installateur ordinaire. Un dossier unique (disque de jeu) dans le champ "Fichier" suit le même chemin qu'un disque unique
- Les fichiers de paramètres que l'installateur écrit avec des commandes INI (table IniFile) sont créés pendant la conversion du disque. Pour un jeu, il s'agit de `Locale.ini` : sans lui, le jeu se fermait avec l'erreur `Failed to load 'Locale.ini'`. La clé de registre pour `Registry\keys.txt` est prise dans `SOFTWARE\...`, et non dans les associations de fichiers
- Nouveau type : installateur Relic (gameInst.exe + Data\Install.lua). Le jeu est disposé directement depuis Data en suivant la liste de l'installateur (fichiers et .zip), sans copie du disque de 8 GB et sans exécuter gameInst.exe ; le MD5 de chaque fichier est vérifié. Le registre (HKCU) est écrit et le runtime VC++ 2005 SP1 est ajouté. Cela fonctionne aussi pour un disque dans une archive : les fichiers sont déplacés (après la vérification MD5), l'espace libre nécessaire est à peu près la taille du jeu. La clé du produit n'est pas incluse dans l'image ; si le jeu nécessite une activation en ligne sur des serveurs Relic qui n'existent plus, le contenu peut rester verrouillé
- DirectX et Visual C++ : Visual C++ 2005 et 2008 (side-by-side) : le programme lit le manifeste de l'exe, détermine quelle version de Microsoft.VC80/VC90 CRT ou OpenMP est nécessaire et, si elle n'est pas dans le système (WinSxS), place à côté du jeu un ensemble adapté issu du dossier dx. Aucun droit d'administrateur n'est nécessaire. Si la version requise n'est pas disponible, le journal et les notes indiquent laquelle. Intégrés : VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) et OpenMP pour eux
- Nouveaux modules pzp_lzx.py et pzp_cab.py : lecture de fichiers cab compressés en LZX (vcredist, msi, paquets exe) en pur Python. tools/collect_sxs.py rassemble dans le dossier dx des ensembles issus de vcredist_*.exe, msi, modules de fusion et zip : pour ajouter une autre version, donnez-lui le vcredist voulu
- Les bibliothèques DirectX/VC++ manquantes sont recherchées non seulement dans l'exe mais aussi dans les fichiers dll à côté (dans un jeu, `d3dx9_30.dll` est requise par la dll du moteur). DX_fix.bat tient compte de l'architecture du jeu (x86/x64) et ne place que les bibliothèques manquantes (auparavant, il prenait toujours x64 et copiait les 101 fichiers, ce qui cassait les jeux 32-bit)
- Le dossier dx est aussi recherché à côté de Portabilizer.exe, et pas seulement dans l'exe ; build.bat avertit si dx est introuvable
- Mode R et taille du résultat : le mode R fonctionne avec des dossiers et plusieurs disques. Après une réussite vérifiée, les dossiers et fichiers sources (tous les volumes pour les archives) et les copies temporaires sont supprimés. La racine d'un disque et les dossiers utilisateur (Downloads, Desktop, Documents) ne sont jamais supprimés. En mode R, un disque Relic n'est pas copié mais déplacé dans App. La description de l'onglet "Versions" et le conseil de la fenêtre de confirmation ont été mis à jour
- Deux cases facultatives sur l'onglet principal (désactivées par défaut, le choix est mémorisé). "Supprimer le superflu" : retire de App les installateurs VC++/DirectX/.NET, les désinstallateurs, les fichiers msi de service et les fichiers Readme dans d'autres langues (l'anglais reste), les données du jeu ne sont pas touchées. "Compresser le dossier avec NTFS" : compact /c, transparent pour le jeu, sans droits d'administrateur ; ignoré hors NTFS
- Divers : captures d'écran du jeu : la case "Captures d'écran du jeu : TGA vers PNG après la sortie" (désactivée par défaut). La conversion ne s'exécute qu'après avoir quitté le jeu, uniquement pour les captures de ce jeu, les originaux sont conservés, avec une limite de 60 secondes. On la désactive en supprimant `Screenshots_PNG.txt` à côté de Launch.bat
- build.bat : si Python est introuvable et que le dossier python_installer (ou tools, ou à côté de build.bat) contient un installateur python-*.exe, la construction propose de l'installer pour l'utilisateur actuel sans droits d'administrateur. Le Portabilizer.exe prêt n'a pas besoin de Python. L'installateur lui-même ne fait pas partie du dépôt

## v10.2

- Jeux sur disque : la version corrigée du jeu (TRAOD_P4.exe) est choisie comme exe principal au lieu de `Launcher.exe` : sans droits d'administrateur, le lanceur se ferme silencieusement et Launch.bat "ne faisait rien"
- L'image disque `Discs\<label>.iso` est désormais créée aussi lorsque le jeu se trouvait dans une archive (auparavant, elle était ignorée car le dossier de l'installateur était dans le dossier de sortie)

## v10.1

- Installateurs sur plusieurs disques : les fichiers `.cab` manquants (selon la table Media, par exemple `Release.cab` et `Common.cab` du disque 2) sont recherchés à côté, dans les dossiers voisins et dans l'archive, puis rattachés automatiquement à l'installateur ; si un fichier est absent, le journal dit clairement lequel est nécessaire et sur quel disque il se trouve
- Un ZIP/archive avec plusieurs dossiers de disques (`диск 1`, `диск 2`) est traité comme une seule tâche : l'installateur d'une archive contenant un jeu sur disque n'est plus remplacé par le `Launcher.exe` du disque

## v10.0

- Conversion des jeux sur disque. Si vous avez choisi l'installateur `.msi` d'un ancien jeu sur disque, Portabilizer effectue désormais lui-même les opérations suivantes :
- lit ses tables (les noms de disque `TRAOD1`/`TRAOD2`, les entrées de registre, les dossiers "depuis le disque") ;
- déplace les fichiers "depuis le disque" (par exemple `Data\Audio`) dans le dossier du jeu sans les copier (aucune place n'est gaspillée) ;
- crée `Registry\<game>.reg` avec les paramètres que l'installateur écrivait (dans le registre utilisateur, sans droits d'administrateur) et `keys.txt`, pour que les paramètres du jeu soient conservés ;
- construit une image du premier disque `Discs\<label>.iso` à partir du dossier contenant l'installateur (s'il contient `Data`) ; Launch.bat la monte avant le lancement et la démonte ensuite ;
- applique à l'exe des correctifs de compatibilité vérifiés (actuellement : vidéo VMR9 par défaut pour un ancien moteur, sans quoi le jeu plante à l'introduction sous Windows 10/11) ; l'original est enregistré en `.bak`
- S'il n'y a pas d'installateur (dossier de jeu prêt), le journal affiche des indications sur l'exe : quelles clés de registre il lit et s'il vérifie la présence d'un disque
- Corrigé : `{ROOT}` dans `.reg` était remplacé avec des barres obliques inverses simples (`.reg` en exige des doubles) ; les paramètres enregistrés sont désormais chargés avant les fichiers `.reg` principaux, les chemins restent donc corrects après un déplacement du dossier
- Notes sur la conversion de disques : `docs/AoD_notes.md`

## v9.4

- Anciens jeux sur disque : dossier de travail au lancement. Si l'exe est dans `bin` et qu'il y a `data` à côté de `bin`, Launch.bat exécute le jeu depuis la racine de l'installation (sinon il ne trouve pas ses données et plante au chargement)
- Un dossier `Discs` à côté de Launch.bat : les images `*.iso` qu'il contient sont montées avant le lancement et démontées après la fermeture du programme (comme "Monter" dans l'Explorateur, sans droits d'administrateur)
- Un dossier `Registry` à côté de Launch.bat : les fichiers `*.reg` sont chargés dans le registre utilisateur avant le lancement (`{ROOT}` y est remplacé par le chemin du dossier portable) ; les clés de `Registry\keys.txt` sont enregistrées dans `Registry\saved` après la sortie et chargées la fois suivante
- `Portable.ps1` est créé à cet effet ; sans les dossiers `Discs` et `Registry`, Launch.bat fonctionne comme avant

## v9.3.5

- Exe principal : les utilitaires de service d'InstallShield (_ISDel.exe et similaires) ne sont plus choisis comme programme

## v9.3.4

- MSI : avant la décompression, on vérifie quels fichiers non compressés manquent à côté du msi (par exemple, tous les fichiers du second disque ne sont pas là). Ces fichiers sont ignorés, tout le reste est décompressé ; la liste des fichiers ignorés est inscrite dans le journal

## v9.3.3

- MSI : les fichiers du composant DirectX9 (le dossier DirectX9 du disque) sont ignorés à la décompression, sans eux msiexec échouait avec l'erreur 1309

## v9.3.2

- Paquets MSI qui nécessitent le moteur InstallScript (isscript.msi, droits d'administrateur requis) : l'extraction sans installation est désormais retentée sur une copie temporaire du paquet sans les actions InstallScript. msiexec.log reste dans le dossier de résultat

## v9.3.1

- Extraction MSI sans installation corrigée : msiexec recevait un paramètre TARGETDIR mal formaté (avec des espaces dans le chemin) et affichait l'aide au lieu de travailler

## v9.3

- Nouvel onglet "Image ISO" : construit, à partir d'un dossier contenant les fichiers d'un disque, une image ISO avec le nom de volume requis (par exemple TRAOD1). Pour les anciens jeux qui demandent d'insérer le disque : l'image se monte par un clic droit "Monter" (Windows 10 et 11), apparaît comme un lecteur DVD portant ce nom, et le jeu voit le "disque"
- L'image est créée sans programmes tiers (ISO 9660 et Joliet : noms longs et Unicode, fichiers jusqu'à 4 GB)
- Traduit dans les 34 langues

## v9.2

- Raccourci sur le bureau : après la construction, Portabilizer demande s'il faut créer un raccourci. Un double-clic dessus lance le programme depuis le dossier portable
- L'icône du raccourci est tirée du programme lui-même ; si l'exe n'a pas d'icône, un .ico voisin ou l'icône de l'autorun.inf du disque est utilisé
- Le dossier de résultat contient Create_Shortcut.bat : si le dossier a été déplacé, exécutez-le et le raccourci est recréé. L'onglet "Historique" a un bouton "Raccourci sur le bureau" pour les dossiers déjà construits
- Corrigé : les fenêtres "Ouvrir"/"Enregistrer" des programmes portables n'affichent plus "Location is not available". Launch.bat crée désormais les dossiers Desktop, Downloads, Music, Pictures, Videos et Saved Games dans Data (auparavant, ils n'existaient pas et Windows ouvrait la boîte de dialogue précisément là). Pour les dossiers déjà construits, il suffit de recréer Launch.bat avec le mode "Launch.bat seulement" ou de créer ces dossiers manuellement dans Data
- Traduit dans les 34 langues

## v9.1

- Langue de l'interface : un onglet "Langue" (avec un globe), comme dans les paramètres de Windows : chaque langue s'affiche sous son propre nom, avec en dessous son nom dans la langue de l'interface. La fenêtre, les info-bulles, le journal, les boîtes de dialogue et l'historique sont traduits. Changer de langue redémarre la fenêtre ; vos paramètres sont conservés
- Langues : 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Au premier lancement, la langue de Windows est utilisée (si elle fait partie des langues traduites), sinon l'anglais
- Le fichier portabilizer.log est toujours écrit en russe, ce qui facilite le diagnostic des erreurs

## v9.0

- Plus besoin d'installer des bibliothèques : le programme voit lesquelles un jeu ou une application requiert et propose de les placer à côté de l'exe (les fichiers sont intégrés à Portabilizer)
- DirectX : version de juin 2010 et anciennes versions 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) pour les vieux jeux
- Visual C++ 2010, 2012, 2013 et 2015-2022, OpenAL (avec wrap_oal.dll)
- Les ensembles Cab que le programme ne sait pas lire lui-même ne sont plus ignorés : l'extraction est confiée à expand.exe (Windows)
- L'ensemble de bibliothèques est généré par le script tools/collect_redist.bat

## v8.9

- Mode R : un exe ordinaire n'est plus copié mais déplacé dans le dossier App. Sur un même disque, c'est instantané et sans espace supplémentaire (avant, il fallait le double d'espace pendant l'opération)
- Pour les archives et les installateurs, le mode R a toujours besoin d'espace : ils sont d'abord extraits, puis la source est supprimée. Vous pouvez extraire vers un autre disque avec le champ "Destination"
- L'info-bulle et la fenêtre de confirmation du mode R ont été mises à jour
- Icônes de crayon en pixels (bleue pour la version normale, rouge pour R) avec le thème "Classique (système)" ; les autres thèmes gardent des icônes lissées

## v8.8

- Vérification des mises à jour : le programme consulte lui-même GitHub Releases et vous prévient de la sortie d'une nouvelle version (peut être désactivée avec la case à cocher de l'onglet "Versions")
- Meilleure collaboration avec Portabilizer Launcher : versions sous forme de liste, description des nouveautés, installation en un clic

## v8.7

- Thèmes : clair, sombre, thèmes rouges pour le mode R, choix de votre propre couleur
- Recherche automatique d'un 7-Zip installé
- Bibliothèques DirectX intégrées au programme (une boîte de dialogue s'affiche si un jeu en a besoin)
- Lancement sans demande UAC pour les programmes qui exigent les droits d'administrateur
- Suppression d'une info-bulle en double sur la mémoire
