# Novedades de Portabilizer

## v11.9

- Los nuevos textos del programa están traducidos a todos los idiomas de la interfaz
- Ventana Qt: las etiquetas, botones y diálogos que seguían en ruso ahora se traducen

## v11.8

- Ventana Qt: el modo R (radical) ahora funciona directamente en la ventana nueva, sin necesidad de abrir la antigua. La versión se cambia en la pestaña "Versiones", la ventana se vuelve roja y se pide confirmación antes de borrar el origen. Varias carpetas o discos se introducen en el campo "Archivo o carpeta" separados por " | " (en el modo R, el botón "Carpeta..." añade una carpeta a la lista). El acceso directo "Portabilizer (R)" abre la ventana Qt directamente en el modo R
- Ventana Qt: fondo "Olas" (olas suaves como los salvapantallas de las consolas, sin principio ni fin; es el predeterminado y se puede cambiar a manchas de color). El botón "Modo completo" pasó de la esquina de la ventana a la pestaña "Apariencia" y ahora se llama "Versión antigua"
- Ventana Qt: fondo animado. Un botón "Añadir imagen animada" (GIF, WebP, APNG); opcionalmente, el final del clip se funde suavemente con el principio para que no se vea ninguna costura. El clip se carga en memoria con un límite de unos 256 MB
- Acceso directo: los iconos del escritorio se actualizan después de crearlo y, si no se pudo crear, el motivo se escribe en el registro
- Juegos X-Ray de GOG: el idioma del juego (voces y textos) se coloca de `languages` en `localization`, como hace el instalador. Sin esto, el juego se cerraba en la introducción con una pantalla negra
- Al terminar el trabajo, el registro muestra cuánto duró cada etapa
- Análisis antivirus más rápido: el archivo comprimido en sí no se analiza (lo que se extrae de él se analiza antes de ejecutar nada) y un `Extracted_archive` ya analizado no se vuelve a analizar al final
- Juegos X-Ray de un instalador de GOG: el juego se cerraba justo después de iniciarse porque `fsgame.ltx` no tiene las rutas de partidas guardadas y registros (las añade el instalador). Ahora Portabilizer las añade él mismo y el archivo anterior se conserva como `fsgame.ltx.orig`. Para una carpeta ya creada, ejecute el modo "Solo Launch.bat"
- Conexión de un antivirus externo (MalwareTrace y otros) mediante el protocolo 1-10, descrito en `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer le envía archivos (`--check <path> --json`), continúa con "limpio", hace una pausa con "sospechoso" (abrir el antivirus / continuar bajo su responsabilidad / detener) y se detiene ante una amenaza. Si no hay antivirus o no responde según el protocolo, el análisis de Microsoft Defender funciona como antes

## v11.7

- El archivo de la publicación ahora contiene una carpeta `source` con el código fuente: si el equipo bloquea `Portabilizer.exe`, `Portabilizer.bat` ejecuta el programa mediante Python por sí mismo (antes decía que faltaba `portabilizer_v8.py`)
- Ventana Qt: después de cambiar el idioma se reinicia en Qt (antes se abría la ventana antigua); la lista de idiomas se lee bien con cualquier tema
- Nueva casilla "X-Ray: sustituir fsgame.ltx por el estándar" (en ambas ventanas, opción `--force-fsgame`): una alternativa si el juego no arranca por las rutas de fsgame.ltx, que difieren entre distribuciones. El archivo anterior se guarda como fsgame.ltx.orig y la carpeta de datos se crea en App\\_appdata_
- Ventana Qt: se añadieron las pestañas "Diagnóstico", "Versiones" (búsqueda de actualizaciones), "Imagen ISO" e "Idioma". El idioma ahora se aplica también en la ventana nueva. El modo R y "Varios discos" se abren con el botón "Modo completo"
- Juegos X-Ray: si la carpeta de datos de `fsgame.ltx` (`$app_data_root$`: partidas guardadas, registros, ajustes) no existe, Portabilizer la crea. Sin ella, el juego se cerraba justo al arrancar con el error `assertion failed: path_exist($app_data_root$)`. Para una carpeta ya creada, ejecute el modo "Solo Launch.bat"
- Ventana Qt: los mismos ajustes que en la ventana completa. "Apariencia": temas (incluidos los propios y los rojos para R), "Color personalizado", tamaño de la interfaz, transparencia de la ventana, ajuste del color a la imagen. "Convertidor": modo de inicio (UAC) y casillas (TGA a PNG, desactivar las optimizaciones de pantalla completa, eliminar lo sobrante, compresión NTFS). Los textos nuevos están por ahora solo en ruso
- Portabilizer.exe ahora abre la nueva ventana Qt (PySide6 está integrado en el exe). El botón "Modo completo" abre la ventana antigua con todas las pestañas, donde "Apariencia" -> "Ventana nueva (Qt)" permite volver. Para abrir directamente la ventana antigua: opción `--classic`; la versión R se abre en la ventana antigua. Si Qt no arranca, se abre la ventana antigua
- Nueva ventana Qt: pestaña "Historial" (reintentar, ejecutar, acceso directo, borrar la copia y el origen)
- La imagen de fondo de la ventana antigua ahora llena toda la ventana a lo ancho y a lo alto (recortada en los bordes, ajustada al cambiar el tamaño) en lugar de quedar pequeña sobre blanco
- Nueva ventana Qt de prueba (`Portabilizer-qt.bat`, requiere PySide6): pestañas "Convertidor" y "Apariencia", elementos translúcidos, su propia imagen o un fondo en movimiento. La ventana antigua sigue siendo la principal, la nueva aún no está incluida en `Portabilizer.exe`
- "Color personalizado": el fondo de la ventana toma de verdad el color elegido y el fondo neutro ya no es rojizo
- "Apariencia" de la ventana antigua: tamaño de la interfaz, transparencia de la ventana, imagen de fondo con ajuste del color
- Los textos nuevos están por ahora solo en ruso
- Instaladores de GOG con el juego en `-1.bin`, `-2.bin` (volúmenes RAR): en los modos "Auto" y "Solo extraer", Portabilizer los descomprime él mismo, sin ejecutar el instalador y sin derechos de administrador
- Análisis antivirus con Microsoft Defender: antes de empezar el trabajo se analiza el archivo de origen (con sus volúmenes y `.bin`) o la carpeta, y después de descomprimir se analiza el resultado. Un instalador anidado se analiza antes de ejecutarlo
- Ante una amenaza puede borrar los archivos, ponerlos en cuarentena (decide Defender) o continuar de todos modos con una segunda confirmación. Si el análisis falla, esto no cuenta como "limpio": el programa pregunta si debe continuar
- En la línea de comandos: `--on-threat=stop|delete|quarantine|continue` (por defecto `stop`, `continue` requiere `--yes`) y `--unscanned-ok`
- Los textos nuevos están por ahora solo en ruso

## v11.6

- Juegos X-Ray 1.5: los controles predeterminados se escriben en `_appdata_\user.ltx` durante la creación, así que las teclas funcionan de inmediato, sin entrar en los ajustes ni pulsar "Predeterminado". Los controles que ya haya configurado no se modifican
- Pequeñas correcciones y cambios técnicos

## v11.5

- Repacks de Inno Setup / ISDone: si ISDone mostraba una ventana de error (por ejemplo, `Runtime error 202`) pero el código de salida seguía siendo cero, la descompresión antes se consideraba correcta: el programa recordaba la configuración en `archives.cfg` y borraba la carpeta de trabajo. Ahora esa ejecución se considera fallida y la carpeta de trabajo `ISDone_work` se conserva para su análisis
- Si Windows no permite ejecutar el descompresor creado (WinError 5, "Access is denied"), el registro ahora muestra una explicación clara en lugar de un error críptico: en equipos con una directiva que prohíbe ejecutar programas nuevos o modificados, es imposible descomprimir un repack ISDone. La carpeta portátil debe crearse en otro equipo y trasladarse

## v11.4

- Los juegos de Unreal Engine en compilación Development (exe en `Binaries\Win64` sin `-Shipping` en el nombre) ahora se reconocen igual que Shipping: `Launch.bat` ejecuta directamente el exe del proyecto, no el lanzador de la raíz que pide instalar DirectX y Visual C++ en el sistema (un callejón sin salida en un equipo sin derechos de administrador)
- Si el origen es una carpeta de proyecto de Unreal y a su lado hay una carpeta `Engine`, Portabilizer toma ambas: la carpeta del proyecto (con su nombre original) y `Engine` aparecen en `App`. Si no hay `Engine` al lado, aparece una advertencia en el registro y en el informe: sin ella el juego se cierra justo después de iniciarse, así que elija la raíz de la compilación (la carpeta que contiene tanto `Engine` como la carpeta del proyecto) o un archivo comprimido de ella

## v11.3

- La contraseña de los archivos de repacks Inno Setup / ISDone se encuentra automáticamente: si junto al instalador hay archivos externos (`.bin`) y no hay `archives.cfg`, Portabilizer extrae el script de instalación del instalador con `innounp`, encuentra en él la contraseña y escribe `archives.cfg` junto al instalador. Las variantes de contraseña de reserva encontradas se escriben en el registro. Después la descompresión continúa sola
- La descompresión de repacks ya no falla por la memoria: el ajuste `Memory` de srep en `cls.ini` no se reduce (al 50% la descompresión fallaba con el error "broken compressed data")
- Se puede usar como origen una carpeta lista con un programa o juego, sin instalador: se copia en `App` con barra de progreso y opción de cancelar, y el exe principal se encuentra como siempre (puede indicar el suyo, incluso con una ruta completa dentro de la carpeta). Una carpeta con instalador se sigue procesando como antes
- Se añadió un botón "Elegir carpeta..." junto a "Varios discos...": la carpeta se elige para portarla en lugar de abrirse como archivo comprimido
- Juegos con el motor X-Ray 1.6 (con `xrRender_R4.dll`): si todavía no hay archivo de ajustes del juego `_appdata_\user.ltx`, se crea uno con el renderizador DirectX 11. El antiguo renderizador DirectX 9 no consigue compilar los shaders en algunas tarjetas gráficas (comprobado en una Intel UHD 630 integrada) y el juego se cierra con un error de tarjeta gráfica. Un `user.ltx` existente no se modifica; para una tarjeta sin DirectX 10/11, basta con poner en él `renderer renderer_r1`
- El texto de las ventanas de error del motor de descompresión vuelve a ser legible en el registro: el cirílico ya no se convierte en signos de interrogación

## v11.2

- La configuración de archivo que funcionó (`arc.ini`) se recuerda en `archives.cfg`: la próxima vez se prueba primero y ya no hay intentos fallidos innecesarios con ventanas de error
- Las ventanas de error del motor de descompresión se leen y se cierran automáticamente, y su texto va al registro del programa; ante un mensaje de método de compresión no admitido, el programa pasa por sí solo a la siguiente configuración
- La compilación de la publicación ahora incrusta en el exe una herramienta auxiliar de descompresión más (`innounp.exe`), igual que antes se incrustaban `innoextract.exe` y 7-Zip

## v11.1

- Si un juego de un motor antiguo no tiene el archivo `fsgame.ltx` (el script del instalador lo crea durante la instalación, por lo que no está en la forma descomprimida), Portabilizer crea uno estándar en la raíz del juego. Sin él, esos juegos se cerraban al arrancar con `Cannot open file "fsgame.ltx"`. Las partidas guardadas y los registros van entonces a `App\_appdata_`, es decir, dentro de la carpeta portátil. El conjunto se probó en un juego; si tiene el archivo real, póngalo en lugar del creado
- Elección más inteligente del exe principal en una carpeta con una docena de archivos: tiene prioridad el exe cuyo nombre coincide con el del programa; si hay copias de 32-bit y de 64-bit, se toma la de 64-bit; los editores, configuradores y servidores van al final de la cola. Solo se le pide elegir cuando los candidatos son realmente equivalentes
- Las carpetas `redist`, `prereq`, `directx` y similares se tratan como carpetas de servicio: los instaladores que contienen (por ejemplo, `D3D11Install.exe` en las versiones de Steam) no se toman por el juego y se enumeran en el informe de componentes del sistema
- Las utilidades de prueba (`testapp`) y los archivos exe de las carpetas `dedicated`, `server`, `editor` van al final de la cola: en los juegos con varios archivos exe en `bin`, el principal se elige sin preguntas adicionales
- Comprobación de las partes de instaladores Inno (`name-1.bin`, `name-2.bin`…): las partes que faltan, están vacías o descargadas parcialmente se nombran en el registro antes de empezar a descomprimir
- Si dentro de `App` se encuentran instaladores de componentes del sistema (Visual C++, PhysX, DirectX, OpenAL, .NET), se crea `Install_redist.bat` junto al resultado: los instala en silencio uno por uno (una sola vez, como administrador, en el equipo con el juego)

## v11.0

- El panel de recomendaciones ya no se queda callado tras un fallo: hay sugerencias para los casos "no se encontró el instalador en los discos" y "la instalación falló", y si no hay una sugerencia preparada, el panel lo dice y remite al registro
- Después de portar, el programa avisa si dentro de `App` hay instaladores de componentes del sistema (PhysX, Visual C++, DirectX, .NET): hay que instalarlos una vez en el equipo en el que vaya a jugar, y para ello se necesitan derechos de administrador
- Un archivo comprimido que no contiene ni programa ni instalador, solo imágenes de disco (`.iso`), ahora se trata como un conjunto de discos de juego: las imágenes se descomprimen por orden de número y se busca en ellas un instalador. Antes, un archivo así terminaba con el error "No se encontró el exe principal"
- Casilla "Desactivar las optimizaciones de pantalla completa (juegos antiguos)" (`--nofso` en la línea de comandos): con ella, los juegos antiguos en Windows 10/11 ya no se quedan en negro ni parpadean. `Launch.bat` aplica la capa de compatibilidad al juego solo mientras se ejecuta, el registro no se modifica y no se necesitan derechos de administrador. Si el exe usa DirectDraw o Direct3D 8, aparece en el registro y en las recomendaciones una sugerencia para activarla
- InstallShield: la subcarpeta de grupos como `Common<Name>` ahora se deduce de la estructura del cabinet (una carpeta vacía de primer nivel con ese nombre), no solo para dos grupos conocidos. El script `setup.inx` está cifrado, así que es una suposición: el programa lo anota en el registro. Los conocidos `CommonBundles` y `CommonSettings` funcionan como antes
- Se tradujeron 110 frases nuevas a todos los idiomas del programa (sugerencias ante fallos, informe posterior al portado, casilla de compatibilidad, modo "Varios discos", compresión NTFS y más). Antes se mostraban en ruso
- Se eliminaron del repositorio los archivos `.pyc` y las carpetas `__pycache__` y se añadió `.gitignore`: la caché de Python ya no entra en los commits
- Las filas de ajustes de la pestaña "Convertidor" (modo, inicio, casillas) pasan a una línea nueva si la ventana es estrecha: antes algunas casillas quedaban cortadas y no se veían

## v10.9

- Cambios técnicos

## v10.8

- Los archivos de reserva `Portabilizer.bat` y `Portabilizer (R).bat` se volvieron más inteligentes. Ejecutan `Portabilizer.exe` y, si el equipo lo bloquea (`Access is denied` en equipos escolares y de trabajo), lo indican y abren Portabilizer mediante Python por sí mismos. Para ello se necesita tener instalado Python con Tkinter y que `portabilizer_v8.py` esté junto a ellos, en la subcarpeta `source`, en `..\source` o un nivel más arriba (el lanzador coloca él mismo las fuentes en `source`)
- `build.bat` y el proceso de publicación toman estos archivos bat de `assets\bat`, de modo que `dist` y el archivo comprimido contienen archivos idénticos
- Se corrigió la versión en el programa: la publicación 10.7 se compiló con el número 10.6

## v10.7

- Cambios técnicos

## v10.6

- Cambios técnicos

## v10.5

- El error de 7-Zip "Cannot create symbolic link" (archivos de macOS/Linux) ya no detiene la descompresión si es la única causa del fallo: Windows sin derechos de administrador no crea esos enlaces, pero los demás archivos se descomprimen y con eso basta
- Inicio de reserva: `Portabilizer.bat` y `Portabilizer (R).bat` ahora están junto a `Portabilizer.exe`. En algunos equipos restringidos (por ejemplo, de trabajo), el exe no se abre con doble clic, pero sí mediante el bat

## v10.4

- Nuevo tipo de instalador: disco InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Los archivos se leen directamente de los cabinets, sin ejecutar el instalador y sin derechos de administrador; se comprueba el MD5 de cada archivo. Del disco solo se toma el juego (sin DirectX, Adobe Reader, TeamSpeak ni otros idiomas), los instaladores como PhysX se colocan en `App\_redist` y se instalan una vez en el equipo de juego

## v10.3

- Juegos en disco y nuevos tipos de instalador: un juego en varios discos en una sola tarea con el botón "Varios discos..." junto al campo "Archivo". Añada carpetas, archivos comprimidos (zip, 7z, rar) e imágenes iso de uno en uno, el orden no importa. Los discos se disponen en una carpeta de trabajo con nombres latinos (Disc1, Disc2...), lo que elimina el error 1311 causado por el cirílico en las rutas. Las carpetas de origen no se modifican (la copia de trabajo se hace con enlaces duros). El instalador con la tabla de discos se encuentra automáticamente, los archivos .cab del segundo disco se adjuntan automáticamente; la copia de trabajo se borra tras una creación correcta
- Se crea una imagen `Discs\<label>.iso` para cada disco; las etiquetas de volumen (TRAOD1, TRAOD2) se toman del instalador, no de los nombres de las carpetas
- Un disco de juego sin etiqueta de volumen en el msi se reconoce por Setup.exe/AutoRun.exe junto al msi; un msi de disco se busca antes que un instalador normal. Una sola carpeta (disco de juego) en el campo "Archivo" sigue el mismo camino que un solo disco
- Los archivos de ajustes que el instalador escribe con órdenes INI (tabla IniFile) se crean durante la conversión del disco. En un juego es `Locale.ini`: sin él, el juego se cerraba con el error `Failed to load 'Locale.ini'`. La clave del registro para `Registry\keys.txt` se toma de `SOFTWARE\...`, no de las asociaciones de archivos
- Nuevo tipo: instalador Relic (gameInst.exe + Data\Install.lua). El juego se dispone directamente desde Data siguiendo la lista del instalador (archivos y .zip), sin una copia del disco de 8 GB y sin ejecutar gameInst.exe; se comprueba el MD5 de cada archivo. Se escribe el registro (HKCU) y se añade el runtime VC++ 2005 SP1. También funciona con un disco dentro de un archivo comprimido: los archivos se mueven (tras la comprobación MD5) y el espacio libre necesario es aproximadamente el tamaño del juego. La clave del producto no se incluye en la imagen; si el juego necesita activación en línea en servidores de Relic que ya no existen, el contenido puede quedar bloqueado
- DirectX y Visual C++: Visual C++ 2005 y 2008 (side-by-side): el programa lee el manifiesto del exe, averigua qué versión de Microsoft.VC80/VC90 CRT u OpenMP se necesita y, si no está en el sistema (WinSxS), pone junto al juego un conjunto adecuado de la carpeta dx. No se necesitan derechos de administrador. Si la versión requerida no está disponible, el registro y las notas indican cuál es. Incluidas: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) y OpenMP para ellas
- Nuevos módulos pzp_lzx.py y pzp_cab.py: lectura de archivos cab con compresión LZX (vcredist, msi, paquetes exe) en Python puro. tools/collect_sxs.py reúne en la carpeta dx conjuntos de vcredist_*.exe, msi, módulos de combinación y zip: para añadir otra versión, entréguele el vcredist necesario
- Las bibliotecas DirectX/VC++ que faltan se buscan no solo en el exe, sino también en los archivos dll que están a su lado (en un juego, `d3dx9_30.dll` la necesita la dll del motor). DX_fix.bat tiene en cuenta la arquitectura del juego (x86/x64) y pone solo las bibliotecas que faltan (antes siempre tomaba x64 y copiaba los 101 archivos, lo que rompía los juegos de 32-bit)
- La carpeta dx también se busca junto a Portabilizer.exe, no solo dentro del exe; build.bat avisa si no se encuentra dx
- Modo R y tamaño del resultado: el modo R funciona con carpetas y varios discos. Tras un éxito verificado se borran las carpetas y archivos de origen (todos los volúmenes en el caso de archivos comprimidos) y las copias temporales. La raíz de un disco y las carpetas del usuario (Downloads, Desktop, Documents) nunca se borran. En el modo R, un disco Relic no se copia, sino que se mueve a App. Se actualizaron la descripción de la pestaña "Versiones" y la sugerencia de la ventana de confirmación
- Dos casillas opcionales en la pestaña principal (desactivadas por defecto, la elección se recuerda). "Eliminar lo sobrante": quita de App los instaladores de VC++/DirectX/.NET, los desinstaladores, los archivos msi de servicio y los archivos Readme en otros idiomas (el inglés se queda); los datos del juego no se tocan. "Comprimir la carpeta con NTFS": compact /c, transparente para el juego, sin derechos de administrador; se omite si no es NTFS
- Otros: capturas de pantalla del juego: la casilla "Capturas del juego: TGA a PNG al salir" (desactivada por defecto). La conversión se ejecuta solo después de salir del juego, solo para las capturas de este juego, los originales se conservan, con un límite de 60 segundos. Se desactiva borrando `Screenshots_PNG.txt` junto a Launch.bat
- build.bat: si no se encuentra Python y la carpeta python_installer (o tools, o junto a build.bat) contiene un instalador python-*.exe, la compilación ofrece instalarlo para el usuario actual sin derechos de administrador. El Portabilizer.exe ya compilado no necesita Python. El instalador en sí no forma parte del repositorio

## v10.2

- Juegos en disco: se elige como exe principal la compilación parcheada del juego (TRAOD_P4.exe) en lugar de `Launcher.exe`: sin derechos de administrador el lanzador se cierra en silencio y Launch.bat "no hacía nada"
- La imagen de disco `Discs\<label>.iso` ahora se crea también cuando el juego estaba dentro de un archivo comprimido (antes se omitía porque la carpeta del instalador estaba dentro de la carpeta de salida)

## v10.1

- Instaladores de varios discos: los archivos `.cab` que faltan (según la tabla Media, por ejemplo `Release.cab` y `Common.cab` del disco 2) se buscan al lado, en las carpetas vecinas y dentro del archivo comprimido, y se adjuntan al instalador automáticamente; si un archivo no está, el registro dice claramente cuál se necesita y en qué disco está
- Un ZIP/archivo comprimido con varias carpetas de disco (`диск 1`, `диск 2`) se procesa como una sola tarea: el instalador de un archivo con un juego en disco ya no se sustituye por el `Launcher.exe` del disco

## v10.0

- Conversión de juegos en disco. Si eligió el instalador `.msi` de un juego antiguo en disco, Portabilizer ahora hace por sí mismo lo siguiente:
- lee sus tablas (las etiquetas de disco `TRAOD1`/`TRAOD2`, las entradas del registro, las carpetas "desde el disco");
- mueve los archivos "desde el disco" (por ejemplo, `Data\Audio`) a la carpeta del juego sin copiarlos (no se desperdicia espacio);
- crea `Registry\<game>.reg` con los ajustes que el instalador escribía (en el registro del usuario, sin derechos de administrador) y `keys.txt`, para que se conserven los ajustes del juego;
- crea una imagen del primer disco `Discs\<label>.iso` a partir de la carpeta que contiene el instalador (si tiene `Data`); Launch.bat la monta antes de iniciar y la desmonta después;
- aplica al exe parches de compatibilidad verificados (actualmente: vídeo VMR9 por defecto para un motor antiguo, sin el cual el juego se cierra en la introducción en Windows 10/11); el original se guarda como `.bak`
- Si no hay instalador (una carpeta de juego lista), el registro muestra indicaciones sobre el exe: qué claves del registro lee y si comprueba la presencia de un disco
- Corregido: `{ROOT}` en `.reg` se sustituía con barras invertidas simples (`.reg` necesita dobles); los ajustes guardados ahora se cargan antes de los archivos `.reg` principales, así que las rutas siguen siendo correctas tras mover la carpeta
- Notas sobre la conversión de discos: `docs/AoD_notes.md`

## v9.4

- Juegos antiguos en disco: carpeta de trabajo al iniciar. Si el exe está en `bin` y junto a `bin` hay `data`, Launch.bat ejecuta el juego desde la raíz de la instalación (de lo contrario no encuentra sus datos y se cierra al cargar)
- Una carpeta `Discs` junto a Launch.bat: las imágenes `*.iso` que contiene se montan antes de iniciar y se desmontan al salir del programa (como "Montar" en el Explorador, sin derechos de administrador)
- Una carpeta `Registry` junto a Launch.bat: los archivos `*.reg` se cargan en el registro del usuario antes de iniciar (`{ROOT}` en ellos se sustituye por la ruta de la carpeta portátil); las claves de `Registry\keys.txt` se guardan en `Registry\saved` al salir y se cargan la próxima vez
- Para ello se crea `Portable.ps1`; sin las carpetas `Discs` y `Registry`, Launch.bat funciona como antes

## v9.3.5

- Exe principal: los ayudantes de servicio de InstallShield (_ISDel.exe y similares) ya no se eligen como el programa

## v9.3.4

- MSI: antes de descomprimir se comprueba qué archivos sin comprimir faltan junto al msi (por ejemplo, no todos los archivos del segundo disco). Esos archivos se omiten y todo lo demás se descomprime; la lista de archivos omitidos se escribe en el registro

## v9.3.3

- MSI: los archivos del componente DirectX9 (la carpeta DirectX9 del disco) se omiten al descomprimir, sin ellos msiexec fallaba con el error 1309

## v9.3.2

- Paquetes MSI que necesitan el motor InstallScript (isscript.msi, se requieren derechos de administrador): la extracción sin instalación ahora se vuelve a intentar sobre una copia temporal del paquete sin las acciones de InstallScript. msiexec.log permanece en la carpeta de resultado

## v9.3.1

- Se corrigió la extracción de MSI sin instalación: msiexec recibía un parámetro TARGETDIR con formato incorrecto (con espacios en la ruta) y mostraba la ayuda en lugar de trabajar

## v9.3

- Nueva pestaña "Imagen ISO": crea, a partir de una carpeta con archivos de disco, una imagen ISO con la etiqueta de volumen necesaria (por ejemplo, TRAOD1). Para juegos antiguos que piden insertar el disco: la imagen se monta con clic derecho "Montar" (Windows 10 y 11), aparece como una unidad de DVD con esa etiqueta y el juego ve el "disco"
- La imagen se crea sin programas de terceros (ISO 9660 y Joliet: nombres largos y Unicode, archivos de hasta 4 GB)
- Traducido a los 34 idiomas

## v9.2

- Acceso directo en el escritorio: tras la creación, Portabilizer pregunta si debe crear un acceso directo. Al hacer doble clic en él se ejecuta el programa desde la carpeta portátil
- El icono del acceso directo se toma del propio programa; si el exe no tiene icono, se usa un .ico cercano o el icono del autorun.inf del disco
- La carpeta de resultado contiene Create_Shortcut.bat: si la carpeta se movió, ejecútelo y el acceso directo se crea de nuevo. La pestaña "Historial" tiene un botón "Acceso directo en el escritorio" para las carpetas ya creadas
- Corregido: las ventanas "Abrir"/"Guardar" de los programas portátiles ya no muestran "Location is not available". Launch.bat ahora crea en Data las carpetas Desktop, Downloads, Music, Pictures, Videos y Saved Games (antes no existían y Windows abría el cuadro de diálogo justo allí). Para las carpetas ya creadas, basta con volver a crear Launch.bat con el modo "Solo Launch.bat" o crear esas carpetas en Data a mano
- Traducido a los 34 idiomas

## v9.1

- Idioma de la interfaz: una pestaña "Idioma" (con un globo terráqueo), como en la configuración de Windows: cada idioma se muestra con su propio nombre y, debajo, su nombre en el idioma de la interfaz. La ventana, las ayudas, el registro, los cuadros de diálogo y el historial están traducidos. Al cambiar el idioma la ventana se reinicia; se conservan tus ajustes
- Idiomas: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- En el primer inicio se usa el idioma de Windows (si está entre los traducidos); si no, inglés
- El archivo portabilizer.log sigue escribiéndose en ruso, lo que facilita analizar los errores

## v9.0

- No hace falta instalar bibliotecas: el programa detecta cuáles necesita un juego o aplicación y ofrece colocarlas junto al exe (los archivos están integrados en Portabilizer)
- DirectX: versión de junio de 2010 y versiones antiguas 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) para juegos antiguos
- Visual C++ 2010, 2012, 2013 y 2015-2022, OpenAL (junto con wrap_oal.dll)
- Los conjuntos Cab que el programa no puede leer por sí mismo ya no se omiten: la extracción la realiza expand.exe (Windows)
- El conjunto de bibliotecas se genera con el script tools/collect_redist.bat

## v8.9

- Modo R: un exe normal ya no se copia, sino que se mueve a la carpeta App. En una misma unidad es instantáneo y no necesita espacio extra (antes se necesitaba el doble de espacio mientras se ejecutaba)
- Para archivos comprimidos e instaladores, el modo R sigue necesitando espacio: primero se extraen y solo después se elimina el origen. Puedes extraer en otra unidad con el campo "Destino"
- Se actualizaron la ayuda y la ventana de confirmación del modo R
- Iconos de lápiz de píxeles (azul para la versión normal, rojo para R) con el tema "Clásico (del sistema)"; los demás temas conservan iconos suaves

## v8.8

- Comprobación de actualizaciones: el programa consulta GitHub Releases por sí mismo y avisa cuando sale una versión nueva (se puede desactivar con la casilla de la pestaña "Versiones")
- Funciona mejor con Portabilizer Launcher: versiones en lista, descripción de novedades, instalación con un clic

## v8.7

- Temas: claro, oscuro, temas rojos para el modo R, elige tu propio color
- Búsqueda automática de un 7-Zip instalado
- Bibliotecas DirectX dentro del programa (aparece un cuadro de diálogo si a un juego le faltan)
- Inicio sin solicitud de UAC para programas que piden derechos de administrador
- Se eliminó una ayuda duplicada sobre la memoria
