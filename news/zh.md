# Portabilizer 新功能

## v11.9

- 程序的新增文字已翻译成所有界面语言
- Qt 窗口：原先仍显示俄语的标签、按钮和对话框现已翻译

## v11.8

- Qt 窗口：模式 R（彻底模式）现在可直接在新窗口中使用，无需打开旧窗口。版本在“版本”选项卡上切换，窗口变为红色，删除源文件之前会要求确认。多个文件夹或光盘在“文件或文件夹”字段中输入，用 " | " 分隔（在模式 R 下，“文件夹...”按钮会将文件夹追加到列表）。“Portabilizer (R)”快捷方式直接以模式 R 打开 Qt 窗口
- Qt 窗口：“波浪”背景（类似游戏主机屏保的柔和波浪，无始无终；为默认背景，可切换为彩色光斑）。“完整模式”按钮从窗口角落移到了“外观”选项卡，现在名为“旧版本”
- Qt 窗口：动态背景。新增“添加动画图片”按钮（GIF、WebP、APNG）；可选择让片段结尾平滑淡入开头，看不出接缝。片段载入内存，上限约 256 MB
- 快捷方式：创建后会刷新桌面图标；如果无法创建，原因会写入日志
- 来自 GOG 的 X-Ray 游戏：游戏语言（配音和文本）会像安装程序那样从 `languages` 放入 `localization`。否则游戏会在开场处黑屏崩溃
- 工作结束时，日志会显示每个阶段耗时多久
- 病毒扫描更快：不扫描压缩包本身（扫描从中解压出的内容，并且是在运行其中任何东西之前），已扫描过的 `Extracted_archive` 在结束时不再重复扫描
- 来自 GOG 安装程序的 X-Ray 游戏：游戏启动后立即关闭，原因是 `fsgame.ltx` 中没有存档和日志路径（由安装程序添加）。Portabilizer 现在会自行添加，原文件保留为 `fsgame.ltx.orig`。对于已生成的文件夹，请运行“仅 Launch.bat”模式
- 通过 1-10 协议连接外部杀毒软件（MalwareTrace 等），协议说明见 `docs/ANTIVIRUS_PROTOCOL.md`：Portabilizer 将文件发送给它（`--check <path> --json`），结果为“安全”时继续，为“可疑”时暂停（打开杀毒软件 / 自担风险继续 / 停止），发现威胁时停止。如果没有杀毒软件，或它未按协议响应，则照旧使用 Microsoft Defender 扫描

## v11.7

- 发布压缩包现在包含带源代码的 `source` 文件夹：如果电脑阻止了 `Portabilizer.exe`，`Portabilizer.bat` 会自行通过 Python 运行程序（此前它会提示缺少 `portabilizer_v8.py`）
- Qt 窗口：更改语言后以 Qt 重新启动（此前打开的是旧窗口）；语言列表在任何主题下都清晰可读
- 新增“X-Ray：用标准文件替换 fsgame.ltx”复选框（两个窗口中都有，对应 `--force-fsgame` 开关）：当游戏因 fsgame.ltx 中的路径（各发行版不同）无法启动时的备用方案。原文件保存为 fsgame.ltx.orig，数据文件夹创建在 App\\_appdata_
- Qt 窗口：新增“诊断”、“版本”（检查更新）、“ISO 镜像”和“语言”选项卡。语言现在在新窗口中也生效。模式 R 和“多张光盘”通过“完整模式”按钮打开
- X-Ray 游戏：如果 `fsgame.ltx` 指定的数据文件夹（`$app_data_root$`：存档、日志、设置）不存在，Portabilizer 会创建它。缺少该文件夹时，游戏启动后立即关闭并报错 `assertion failed: path_exist($app_data_root$)`。对于已生成的文件夹，请运行“仅 Launch.bat”模式
- Qt 窗口：设置与完整窗口相同。“外观”：主题（包括自定义主题和用于 R 的红色主题）、“自定义颜色”、界面大小、窗口透明度、根据图片匹配颜色。“转换器”：启动模式（UAC）和复选框（TGA 转 PNG、禁用全屏优化、删除多余内容、NTFS 压缩）。新的界面文字目前只有俄语
- Portabilizer.exe 现在打开新的 Qt 窗口（exe 内置 PySide6）。“完整模式”按钮打开包含所有选项卡的旧窗口，在其中通过“外观” -> “新窗口 (Qt)”可返回。直接打开旧窗口：使用 `--classic` 开关；R 版本在旧窗口中打开。如果 Qt 启动失败，则打开旧窗口
- 新 Qt 窗口：“历史”选项卡（重新执行、运行、快捷方式、删除副本和源文件）
- 旧窗口中的背景图片现在按宽度和高度铺满整个窗口（边缘裁切，随大小调整而适应），而不是缩在白底上
- 试用版新 Qt 窗口（`Portabilizer-qt.bat`，需要 PySide6）：“转换器”和“外观”选项卡、半透明元素、自定义图片或动态背景。旧窗口仍为主窗口，新窗口尚未包含在 `Portabilizer.exe` 中
- “自定义颜色”：窗口背景现在确实采用所选颜色，中性背景不再偏红
- 旧窗口的“外观”：界面大小、窗口透明度、带颜色匹配的背景图片
- 新的界面文字目前只有俄语
- 游戏位于 `-1.bin`、`-2.bin`（RAR 分卷）中的 GOG 安装程序：在“自动”和“仅解压”模式下，Portabilizer 自行解压，无需运行安装程序，也无需管理员权限
- 使用 Microsoft Defender 扫描病毒：工作开始前扫描源文件（含分卷和 `.bin`）或文件夹，解压后扫描结果。嵌套的安装程序在运行前扫描
- 发现威胁时，可以删除文件、隔离文件（由 Defender 决定），或经第二次确认后仍然继续。如果扫描失败，不视为“安全”：程序会询问是否继续
- 命令行：`--on-threat=stop|delete|quarantine|continue`（默认 `stop`，`continue` 需要 `--yes`）以及 `--unscanned-ok`
- 新的界面文字目前只有俄语

## v11.6

- X-Ray 1.5 游戏：生成时会将默认按键设置写入 `_appdata_\user.ltx`，按键立即可用，无需进入设置点击“Default”。您已配置好的按键不会改动
- 一些小的技术修复和改动

## v11.5

- Inno Setup / ISDone 重打包版：如果 ISDone 弹出错误窗口（例如 `Runtime error 202`）但退出代码仍为零，此前解压会被视为成功：程序将配置记入 `archives.cfg` 并删除工作文件夹。现在这样的运行视为失败，并保留工作文件夹 `ISDone_work` 供分析
- 如果 Windows 不允许运行生成的解压程序（WinError 5，"Access is denied"），日志现在会给出清晰的说明，而不是难懂的错误：在策略禁止运行新程序和修改过的程序的电脑上，无法解压 ISDone 重打包版。必须在另一台电脑上制作便携文件夹再拷贝过来

## v11.4

- Development 构建的 Unreal Engine 游戏（`Binaries\Win64` 中名称不含 `-Shipping` 的 exe）现在与 Shipping 构建同样能被识别：`Launch.bat` 直接运行项目 exe，而不是会要求向系统安装 DirectX 和 Visual C++ 的根目录启动器（在没有管理员权限的电脑上是死路）
- 如果源是 Unreal 项目文件夹且旁边有 `Engine` 文件夹，Portabilizer 会两者一起处理：项目文件夹（保留原名）和 `Engine` 出现在 `App` 中。如果旁边没有 `Engine`，日志和报告中会出现警告：缺少它游戏启动后立即关闭，因此请选择构建根目录（同时包含 `Engine` 和项目文件夹的文件夹）或其压缩包

## v11.3

- Inno Setup / ISDone 重打包版压缩包的密码可自动找到：如果安装程序旁有外部压缩包（`.bin`）且没有 `archives.cfg`，Portabilizer 会用 `innounp` 从安装程序中提取安装脚本，从中找出密码，并在安装程序旁写入 `archives.cfg`。找到的备用密码会写入日志。随后解压自动继续
- 解压重打包版不再因内存问题失败：`cls.ini` 中 srep 的 `Memory` 设置不会被调低（此前解压到 50% 时以 "broken compressed data" 错误失败）
- 没有安装程序的现成程序或游戏文件夹可以用作源：它会复制到 `App` 中，带进度条和取消功能，主 exe 照常查找（也可以自行指定，包括文件夹内的完整路径）。带安装程序的文件夹仍按以前的方式处理
- 在“多张光盘...”旁新增“选择文件夹...”按钮：所选文件夹用于移植，而不是作为压缩包打开
- X-Ray 1.6 引擎游戏（带 `xrRender_R4.dll`）：如果还没有 `_appdata_\user.ltx` 游戏设置文件，会以 DirectX 11 渲染器创建一个。旧的 DirectX 9 渲染器在某些显卡上无法编译着色器（已在集成显卡 Intel UHD 630 上验证），游戏会以显卡错误退出。已有的 `user.ltx` 不会改动；对于不支持 DirectX 10/11 的显卡，只需在其中设置 `renderer renderer_r1`
- 解压引擎错误窗口的文本在日志中恢复可读：西里尔字母不再变成问号

## v11.2

- 成功的压缩包配置（`arc.ini`）会记录在 `archives.cfg` 中：下次优先尝试，不再有伴随错误窗口的多余失败尝试
- 解压引擎的错误窗口会被自动读取并关闭，其文本写入程序日志；遇到不支持的压缩方法提示时，程序自行切换到下一个配置
- 发布版构建现在向 exe 中又嵌入了一个辅助解压工具（`innounp.exe`），就像此前嵌入 `innoextract.exe` 和 7-Zip 一样

## v11.1

- 如果旧引擎游戏没有 `fsgame.ltx` 文件（由安装脚本在安装时创建，因此解压形式中没有），Portabilizer 会在游戏根目录创建一个标准文件。缺少它时，这类游戏启动即崩溃并提示 `Cannot open file "fsgame.ltx"`。存档和日志随后保存到 `App\_appdata_`，即便携文件夹内部。这套内容在一个游戏上测试过；如果您有原版文件，请用它替换生成的文件
- 在包含十几个文件的文件夹中更智能地选择主 exe：名称与程序名一致的 exe 优先；同时有 32 位和 64 位版本时选 64 位；编辑器、配置工具和服务器排到队尾。只有当候选项确实不分伯仲时才会让您选择
- `redist`、`prereq`、`directx` 及类似文件夹视为辅助文件夹：其中的安装程序（例如 Steam 版本中的 `D3D11Install.exe`）不会被当作游戏，并列入系统组件报告
- 测试工具（`testapp`）以及 `dedicated`、`server`、`editor` 文件夹中的 exe 文件排到队尾：对于 `bin` 中有多个 exe 文件的游戏，无需额外询问即可选出主程序
- Inno 安装程序分卷检查（`name-1.bin`、`name-2.bin`…）：缺失、为空和下载不完整的分卷会在解压开始前在日志中列出名称
- 如果在 `App` 中发现系统组件安装程序（Visual C++、PhysX、DirectX、OpenAL、.NET），会在结果旁创建 `Install_redist.bat`：它逐个静默安装这些组件（在运行游戏的电脑上以管理员身份执行一次）

## v11.0

- 失败后建议面板不再沉默：针对“光盘上未找到安装程序”和“安装失败”两种情况提供提示；如果没有现成提示，面板会说明并指向日志
- 移植完成后，如果 `App` 中有系统组件安装程序（PhysX、Visual C++、DirectX、.NET），程序会告知您：需要在用来游戏的电脑上安装一次，并且需要管理员权限
- 既不含程序也不含安装程序、只有光盘镜像（`.iso`）的压缩包，现在按一套游戏光盘处理：按编号顺序解压镜像并查找安装程序。此前这类压缩包以“未找到主 exe”错误结束
- “禁用全屏优化（旧游戏）”复选框（命令行为 `--nofso`）：启用后旧游戏在 Windows 10/11 上不再黑屏或闪烁。`Launch.bat` 仅在运行期间为游戏设置兼容层，不修改注册表，也无需管理员权限。如果 exe 使用 DirectDraw 或 Direct3D 8，日志和建议中会提示启用该选项
- InstallShield：`Common<Name>` 之类分组的子文件夹现在根据 cabinet 结构推断（以该名称命名的空顶层文件夹），而不仅限于两个已知分组。`setup.inx` 脚本是加密的，因此这只是推测：程序会在日志中注明。已知的 `CommonBundles` 和 `CommonSettings` 照旧处理
- 110 条新短语已翻译为程序的所有语言（失败提示、移植后报告、兼容性复选框、“多张光盘”模式、NTFS 压缩等）。此前它们以俄语显示
- 从仓库中删除了 `.pyc` 文件和 `__pycache__` 文件夹，并添加了 `.gitignore`：Python 缓存不再进入提交
- 当窗口较窄时，“转换器”选项卡上的设置行（模式、启动、复选框）会换行：此前部分复选框被截断而看不见

## v10.9

- 技术性改动

## v10.8

- 备用的 `Portabilizer.bat` 和 `Portabilizer (R).bat` 变得更智能。它们运行 `Portabilizer.exe`，如果电脑阻止了它（学校和单位电脑上的 `Access is denied`），它们会给出提示并自行通过 Python 打开 Portabilizer。这需要安装带 Tkinter 的 Python，并且 `portabilizer_v8.py` 位于旁边、`source` 子文件夹、`..\source` 或上一级目录中（启动器会自行把源代码放入 `source`）
- `build.bat` 和发布流程从 `assets\bat` 取用这些 bat 文件，因此 `dist` 和压缩包中的文件完全一致
- 修正了程序内的版本号：10.7 版本构建时使用了编号 10.6

## v10.7

- 技术性改动

## v10.6

- 技术性改动

## v10.5

- 如果 7-Zip 的 "Cannot create symbolic link" 错误（来自 macOS/Linux 的压缩包）是唯一的失败原因，它不再中止解压：没有管理员权限的 Windows 无法创建此类链接，但其他文件都已解压，这就足够了
- 备用启动方式：`Portabilizer.bat` 和 `Portabilizer (R).bat` 现在位于 `Portabilizer.exe` 旁边。在某些受限电脑（例如单位电脑）上，双击 exe 打不开，但可以通过 bat 打开

## v10.4

- 新的安装程序类型：InstallShield 光盘（`setup.exe` + `data1.hdr` + `data1.cab`、`data2.cab`...）。直接从 cabinet 中读取文件，无需运行安装程序，也无需管理员权限；每个文件都校验 MD5。只从光盘提取游戏（不含 DirectX、Adobe Reader、TeamSpeak 和其他语言），PhysX 之类的安装程序放入 `App\_redist`，在游戏电脑上安装一次

## v10.3

- 光盘游戏和新的安装程序类型：使用“文件”字段旁的“多张光盘...”按钮，在一个任务中处理多张光盘的游戏。逐个添加文件夹、压缩包（zip、7z、rar）和 iso 镜像，顺序无关紧要。各光盘以拉丁字母名称（Disc1、Disc2...）放置在工作文件夹中，从而消除由路径中的西里尔字母引起的 1311 错误。源文件夹不会改动（工作副本使用硬链接创建）。自动找到带光盘表的安装程序，自动附加第二张光盘的 .cab 文件；构建成功后删除工作副本
- 为每张光盘生成一个 `Discs\<label>.iso` 镜像，卷标（TRAOD1、TRAOD2）取自安装程序，而非文件夹名称
- msi 中没有卷标的游戏光盘通过 msi 旁的 Setup.exe/AutoRun.exe 识别；先查找光盘 msi，再查找普通安装程序。“文件”字段中的单个文件夹（游戏光盘）与单张光盘的处理方式相同
- 安装程序用 INI 命令写入的设置文件（IniFile 表）会在光盘转换时创建。某个游戏中它是 `Locale.ini`：缺少它时游戏会以 `Failed to load 'Locale.ini'` 错误关闭。`Registry\keys.txt` 的注册表项取自 `SOFTWARE\...`，而非文件关联
- 新类型：Relic 安装程序（gameInst.exe + Data\Install.lua）。按照安装程序的清单（文件和 .zip）直接从 Data 中布置游戏，无需复制 8 GB 的光盘，也无需运行 gameInst.exe；每个文件都校验 MD5。写入注册表（HKCU）并添加 VC++ 2005 SP1 运行库。对压缩包内的光盘同样适用：文件在 MD5 校验后移动，所需可用空间约等于游戏大小。镜像中不包含产品密钥；如果游戏需要在已不存在的 Relic 服务器上在线激活，部分内容可能仍处于锁定状态
- DirectX 和 Visual C++：Visual C++ 2005 和 2008（side-by-side）：程序读取 exe 清单，判断需要哪个版本的 Microsoft.VC80/VC90 CRT 或 OpenMP，如果系统（WinSxS）中没有，就从 dx 文件夹将合适的一套放到游戏旁边。无需管理员权限。如果没有所需版本，日志和备注中会说明是哪个版本。内置：VC80 8.0.50727.762 (x86)、8.0.50727.6195 (x86, x64)、VC90 9.0.30729.6161 (x86, x64) 及其 OpenMP
- 新模块 pzp_lzx.py 和 pzp_cab.py：用纯 Python 读取 LZX 压缩的 cab 文件（vcredist、msi、exe 包）。tools/collect_sxs.py 从 vcredist_*.exe、msi、合并模块和 zip 中收集组件集到 dx 文件夹：如需添加其他版本，给它提供所需的 vcredist
- 缺失的 DirectX/VC++ 库不仅在 exe 中查找，也在旁边的 dll 文件中查找（某个游戏中 `d3dx9_30.dll` 是引擎 dll 所需）。DX_fix.bat 会考虑游戏位数（x86/x64），只放入缺失的库（此前总是取 x64 并复制全部 101 个文件，导致 32 位游戏损坏）
- dx 文件夹也会在 Portabilizer.exe 旁查找，而不只在 exe 内部；如果找不到 dx，build.bat 会发出警告
- 模式 R 和结果大小：模式 R 支持文件夹和多张光盘。在验证成功后删除源文件夹和文件（压缩包则包括所有分卷）以及临时副本。磁盘根目录和用户文件夹（Downloads、Desktop、Documents）永远不会删除。在模式 R 下，Relic 光盘不复制，而是移动到 App 中。“版本”选项卡上的说明和确认窗口中的提示已更新
- 主选项卡上新增两个可选复选框（默认关闭，选择会被记住）。“删除多余内容”：从 App 中删除 VC++/DirectX/.NET 安装程序、卸载程序、辅助 msi 文件和其他语言的 Readme 文件（保留英语），不触碰游戏数据。“用 NTFS 压缩文件夹”：compact /c，对游戏透明，无需管理员权限；在非 NTFS 上跳过
- 其他：游戏截图：“游戏截图：退出后将 TGA 转为 PNG”复选框（默认关闭）。仅在退出游戏后进行转换，只处理本游戏的截图，保留原文件，限时 60 秒。删除 Launch.bat 旁的 `Screenshots_PNG.txt` 即可关闭
- build.bat：如果未找到 Python，而 python_installer 文件夹（或 tools，或 build.bat 旁）中有 python-*.exe 安装程序，构建时会提议为当前用户安装它，无需管理员权限。构建好的 Portabilizer.exe 不需要 Python。安装程序本身不属于仓库

## v10.2

- 光盘游戏：选择打过补丁的游戏版本（TRAOD_P4.exe）而非 `Launcher.exe` 作为主 exe：没有管理员权限时启动器会悄无声息地关闭，Launch.bat “毫无反应”
- 当游戏位于压缩包内时，现在也会创建 `Discs\<label>.iso` 光盘镜像（此前会跳过，因为安装程序文件夹位于输出文件夹内部）

## v10.1

- 多光盘安装程序：缺失的 `.cab` 文件（依据 Media 表，例如光盘 2 上的 `Release.cab` 和 `Common.cab`）会在旁边、相邻文件夹和压缩包内查找，并自动附加到安装程序；如果缺少某个文件，日志会明确说明需要哪个文件以及它在哪张光盘上
- 包含多个光盘文件夹（`диск 1`、`диск 2`）的 ZIP/压缩包作为一个任务处理：含光盘游戏的压缩包中的安装程序不再被光盘上的 `Launcher.exe` 取代

## v10.0

- 光盘游戏转换。如果您选择了光盘上旧游戏的 `.msi` 安装程序，Portabilizer 现在会自行完成以下工作：
- 读取其数据表（`TRAOD1`/`TRAOD2` 光盘卷标、注册表项、“从光盘读取”的文件夹）；
- 将“从光盘读取”的文件（例如 `Data\Audio`）移入游戏文件夹而不复制（不浪费空间）；
- 创建 `Registry\<game>.reg`，其中包含安装程序原本写入的设置（写入用户注册表，无需管理员权限），以及 `keys.txt`，使游戏设置得以保留；
- 从包含安装程序的文件夹（如果其中有 `Data`）生成第一张光盘的镜像 `Discs\<label>.iso`；Launch.bat 在启动前挂载它，之后卸载；
- 对 exe 应用经过验证的兼容性补丁（目前：为某个旧引擎默认使用 VMR9 视频，否则游戏在 Windows 10/11 上会在开场处崩溃）；原文件保存为 `.bak`
- 如果没有安装程序（现成的游戏文件夹），日志会给出有关 exe 的提示：它读取哪些注册表项，以及是否检查光盘
- 修复：`.reg` 中的 `{ROOT}` 被替换为单反斜杠（`.reg` 需要双反斜杠）；已保存的设置现在先于主 `.reg` 文件加载，因此移动文件夹后路径仍然正确
- 光盘转换说明：`docs/AoD_notes.md`

## v9.4

- 旧光盘游戏：启动工作目录。如果 exe 在 `bin` 中且 `bin` 旁有 `data`，Launch.bat 从安装根目录运行游戏（否则它找不到数据，加载时崩溃）
- Launch.bat 旁的 `Discs` 文件夹：其中的 `*.iso` 镜像在启动前挂载，程序退出后卸载（类似资源管理器中的“装载”，无需管理员权限）
- Launch.bat 旁的 `Registry` 文件夹：启动前将 `*.reg` 文件载入用户注册表（其中的 `{ROOT}` 替换为便携文件夹的路径）；`Registry\keys.txt` 中列出的注册表项在退出后保存到 `Registry\saved`，下次载入
- 为此会创建 `Portable.ps1`；没有 `Discs` 和 `Registry` 文件夹时，Launch.bat 照旧工作

## v9.3.5

- 主 exe：InstallShield 的辅助工具（_ISDel.exe 等）不再被选为程序

## v9.3.4

- MSI：解压前检查 msi 旁缺少哪些未压缩文件（例如第二张光盘的文件不全）。这些文件会跳过，其余全部解压；跳过的文件列表写入日志

## v9.3.3

- MSI：解压时跳过 DirectX9 组件的文件（光盘上的 DirectX9 文件夹），否则 msiexec 会以错误 1309 失败

## v9.3.2

- 需要 InstallScript 引擎的 MSI 包（isscript.msi，要求管理员权限）：现在会在去除 InstallScript 操作的临时包副本上重试免安装提取。msiexec.log 保留在结果文件夹中

## v9.3.1

- 修复了 MSI 免安装提取：msiexec 收到格式错误的 TARGETDIR 参数（路径含空格时），显示帮助而不执行操作

## v9.3

- 新增“ISO 镜像”选项卡：从包含光盘文件的文件夹生成带所需卷标（例如 TRAOD1）的 ISO 镜像。适用于要求插入光盘的旧游戏：右键选择“装载”挂载镜像（Windows 10 和 11），它显示为带该卷标的 DVD 驱动器，游戏即可识别到“光盘”
- 生成镜像无需第三方程序（ISO 9660 和 Joliet：长文件名和 Unicode，文件最大 4 GB）
- 已翻译为全部 34 种语言

## v9.2

- 桌面快捷方式：构建完成后 Portabilizer 会询问是否创建快捷方式。双击它即可从便携文件夹运行程序
- 快捷方式图标取自程序本身；如果 exe 没有图标，则使用附近的 .ico 或光盘 autorun.inf 中指定的图标
- 结果文件夹中包含 Create_Shortcut.bat：如果文件夹被移动，运行它即可重新创建快捷方式。“历史”选项卡为已生成的文件夹提供“桌面快捷方式”按钮
- 修复：便携程序中的“打开”/“保存”窗口不再显示 "Location is not available"。Launch.bat 现在会在 Data 中创建 Desktop、Downloads、Music、Pictures、Videos 和 Saved Games 文件夹（此前它们不存在，而 Windows 恰好在那里打开对话框）。对于已生成的文件夹，只需用“仅 Launch.bat”模式重新创建 Launch.bat，或在 Data 中手动创建这些文件夹
- 已翻译为全部 34 种语言

## v9.1

- 界面语言：新增“语言”选项卡（带地球图标），与 Windows 设置类似：每种语言以其自身名称显示，下方是该语言在界面语言中的名称。窗口、提示、日志、对话框和历史记录均已翻译。更改语言会重启窗口；您的设置会保留
- 语言：34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- 首次启动时使用 Windows 的语言（如果在已翻译的语言之列），否则使用英语
- portabilizer.log 文件仍以俄语写入，这样更便于排查错误

## v9.0

- 无需安装库：程序会识别游戏或应用所需的库，并提议将其放在 exe 旁边（这些文件已内置于 Portabilizer）
- DirectX：2010 年 6 月版以及 2005-2009 年的旧版本（d3dx9_24…43、d3dx10、XACT、XAudio、xinput），适用于老游戏
- Visual C++ 2010、2012、2013 和 2015-2022，OpenAL（连同 wrap_oal.dll）
- 程序自身无法读取的 Cab 包不再被跳过：由 expand.exe（Windows）负责解压
- 库集合由 tools/collect_redist.bat 脚本生成

## v8.9

- 模式 R：普通 exe 不再被复制，而是移动到 App 文件夹。在同一驱动器上这是瞬间完成的，且无需额外空间（以前运行期间需要两倍的空间）
- 对于压缩包和安装程序，模式 R 仍然需要空间：它们会先被解压，然后才删除源文件。您可以通过“目标”字段解压到另一个驱动器
- 已更新模式 R 的提示和确认窗口
- 像素风铅笔图标（普通版本为蓝色，R 为红色），用于“经典（系统）”主题；其他主题保留平滑图标

## v8.8

- 更新检查：程序自行检查 GitHub Releases，并在新版本发布时通知您（可通过“版本”选项卡上的复选框关闭）
- 与 Portabilizer Launcher 配合更好：版本以列表显示、“新功能”说明、一键安装

## v8.7

- 主题：浅色、深色、适用于模式 R 的红色主题，可自选颜色
- 自动搜索已安装的 7-Zip
- DirectX 库内置于程序中（如果游戏缺少这些库，会出现对话框）
- 对要求管理员权限的程序，可在不出现 UAC 提示的情况下启动
- 移除了重复的内存提示
