# Novidades do Portabilizer

## v11.9

- Os novos textos do programa foram traduzidos para todos os idiomas da interface
- Janela Qt: rótulos, botões e diálogos que continuavam em russo agora são traduzidos

## v11.8

- Janela Qt: o modo R (radical) agora funciona direto na nova janela, sem precisar abrir a antiga. A versão é alternada na aba "Versões", a janela fica vermelha e uma confirmação é pedida antes de a origem ser excluída. Várias pastas ou discos são informados no campo "Arquivo ou pasta" separados por " | " (no modo R o botão "Pasta..." acrescenta uma pasta à lista). O atalho "Portabilizer (R)" abre a janela Qt direto no modo R
- Janela Qt: fundo "Ondas" (ondas suaves como os protetores de tela de consoles, sem começo nem fim; é o padrão, pode ser trocado por manchas de cor). O botão "Modo completo" saiu do canto da janela para a aba "Aparência" e agora se chama "Versão antiga"
- Janela Qt: fundo animado. Um botão "Adicionar imagem animada" (GIF, WebP, APNG); opcionalmente o fim do clipe se funde suavemente com o começo, para que a emenda não apareça. O clipe é carregado na memória com limite de cerca de 256 MB
- Atalho: os ícones da área de trabalho são atualizados depois que ele é criado e, se não for possível criá-lo, o motivo é gravado no log
- Jogos X-Ray da GOG: o idioma do jogo (dublagem e textos) é levado de `languages` para `localization`, como o instalador faz. Sem isso o jogo travava na introdução com uma tela preta
- Ao final do trabalho o log mostra quanto tempo cada etapa levou
- Verificação de vírus mais rápida: o arquivo compactado em si não é verificado (o que é extraído dele é verificado, antes de qualquer coisa ser executada), e um `Extracted_archive` já verificado não é verificado de novo no final
- Jogos X-Ray de um instalador da GOG: o jogo fechava logo após abrir porque o `fsgame.ltx` não tem os caminhos de saves e logs (o instalador os acrescenta). Agora o Portabilizer os acrescenta sozinho, o arquivo anterior é mantido como `fsgame.ltx.orig`. Para uma pasta já montada, execute o modo "Somente Launch.bat"
- Conexão de um antivírus externo (MalwareTrace e outros) pelo protocolo 1-10, descrito em `docs/ANTIVIRUS_PROTOCOL.md`: o Portabilizer envia arquivos a ele (`--check <path> --json`), continua se estiver "limpo", pausa em caso de "suspeito" (abrir o antivírus / continuar por sua conta e risco / parar) e para diante de uma ameaça. Se não houver antivírus ou ele não responder pelo protocolo, a verificação do Microsoft Defender funciona como antes

## v11.7

- O arquivo da versão agora contém uma pasta `source` com o código-fonte: se o computador bloquear o `Portabilizer.exe`, o `Portabilizer.bat` executa o programa pelo Python por conta própria (antes, informava que o `portabilizer_v8.py` estava faltando)
- Janela Qt: depois de trocar o idioma ela reinicia em Qt (antes, abria a janela antiga); a lista de idiomas é legível com qualquer tema
- Nova caixa de seleção "X-Ray: substituir fsgame.ltx pelo padrão" (nas duas janelas, opção `--force-fsgame`): uma alternativa caso o jogo não inicie por causa dos caminhos no fsgame.ltx, que variam entre as distribuições. O arquivo anterior é salvo como fsgame.ltx.orig, a pasta de dados é criada em App\\_appdata_
- Janela Qt: adicionadas as abas "Diagnóstico", "Versões" (verificação de atualizações), "Imagem ISO" e "Idioma". O idioma agora vale também na nova janela. O modo R e "Vários discos" são abertos pelo botão "Modo completo"
- Jogos X-Ray: se a pasta de dados do `fsgame.ltx` (`$app_data_root$`: saves, logs, configurações) não existir, o Portabilizer a cria. Sem ela o jogo fechava logo após iniciar com o erro `assertion failed: path_exist($app_data_root$)`. Para uma pasta já montada, execute o modo "Somente Launch.bat"
- Janela Qt: as mesmas configurações da janela completa. "Aparência": temas (inclusive os seus próprios e os vermelhos para R), "Cor personalizada", tamanho da interface, transparência da janela, ajuste de cores à imagem. "Conversor": modo de execução (UAC) e caixas de seleção (TGA para PNG, desativação das otimizações de tela cheia, remoção de extras, compactação NTFS). As novas legendas estão apenas em russo por enquanto
- O Portabilizer.exe agora abre a nova janela Qt (o PySide6 está embutido no exe). O botão "Modo completo" abre a janela antiga com todas as abas, onde "Aparência" -> "Nova janela (Qt)" leva de volta. Para abrir direto a janela antiga: opção `--classic`; a versão R abre na janela antiga. Se o Qt não iniciar, abre a janela antiga
- Nova janela Qt: aba "Histórico" (repetir, executar, atalho, exclusão da cópia e da origem)
- A imagem de fundo na janela antiga agora preenche a janela inteira em largura e altura (cortada nas bordas, ajustada ao redimensionar) em vez de ficar pequena sobre o branco
- Nova janela Qt experimental (`Portabilizer-qt.bat`, requer PySide6): abas "Conversor" e "Aparência", elementos translúcidos, imagem própria ou fundo em movimento. A janela antiga continua sendo a principal, a nova ainda não está incluída no `Portabilizer.exe`
- "Cor personalizada": o fundo da janela realmente assume a cor escolhida, o fundo neutro não é mais avermelhado
- "Aparência" na janela antiga: tamanho da interface, transparência da janela, imagem de fundo com ajuste de cores
- As novas legendas estão apenas em russo por enquanto
- Instaladores da GOG em que o jogo está em `-1.bin`, `-2.bin` (volumes RAR): nos modos "Automático" e "Somente extrair" o Portabilizer os extrai sozinho, sem executar o instalador e sem direitos de administrador
- Verificação de vírus com o Microsoft Defender: antes de o trabalho começar, o arquivo de origem (com volumes e `.bin`) ou a pasta é verificado, e depois da extração o resultado é verificado. Um instalador aninhado é verificado antes de ser executado
- Diante de uma ameaça é possível excluir os arquivos, colocá-los em quarentena (o Defender decide) ou continuar mesmo assim com uma segunda confirmação. Se a verificação falhar, isso não conta como "limpo": o programa pergunta se deve continuar
- Na linha de comando: `--on-threat=stop|delete|quarantine|continue` (padrão `stop`, `continue` exige `--yes`) e `--unscanned-ok`
- As novas legendas estão apenas em russo por enquanto

## v11.6

- Jogos X-Ray 1.5: os controles padrão são gravados em `_appdata_\user.ltx` durante a montagem, então as teclas funcionam de imediato, sem entrar nas configurações e clicar em "Padrão". Controles que você já configurou não são alterados
- Pequenas correções e alterações técnicas

## v11.5

- Repacks Inno Setup / ISDone: se o ISDone mostrasse uma janela de erro (por exemplo, `Runtime error 202`) mas o código de saída continuasse zero, a extração era considerada bem-sucedida: o programa memorizava a configuração em `archives.cfg` e excluía a pasta de trabalho. Agora uma execução assim conta como falha, e a pasta de trabalho `ISDone_work` é mantida para análise
- Se o Windows não permitir executar o extrator montado (WinError 5, "Access is denied"), o log agora mostra uma explicação clara em vez de um erro enigmático: em computadores com uma política que proíbe executar programas novos e modificados, é impossível extrair um repack ISDone. A pasta portátil precisa ser criada em outro computador e transferida

## v11.4

- Jogos Unreal Engine em build Development (exe em `Binaries\Win64` sem `-Shipping` no nome) agora são reconhecidos da mesma forma que os Shipping: o `Launch.bat` executa direto o exe do projeto, não o launcher da raiz que pede para instalar DirectX e Visual C++ no sistema (um beco sem saída em um computador sem direitos de administrador)
- Se a origem for uma pasta de projeto Unreal e houver uma pasta `Engine` ao lado, o Portabilizer leva as duas: a pasta do projeto (com o nome original) e a `Engine` aparecem em `App`. Se não houver `Engine` ao lado, um aviso aparece no log e no relatório: sem ela o jogo fecha logo após abrir, então escolha a raiz do build (a pasta que contém a `Engine` e a pasta do projeto) ou um arquivo compactado dela

## v11.3

- A senha dos arquivos de repacks Inno Setup / ISDone é encontrada automaticamente: se houver arquivos externos (`.bin`) ao lado do instalador e nenhum `archives.cfg`, o Portabilizer extrai o script de instalação do instalador com o `innounp`, encontra a senha nele e grava `archives.cfg` ao lado do instalador. As variantes de senha alternativas encontradas são gravadas no log. A extração então continua sozinha
- A extração de repacks não falha mais por causa de memória: a configuração `Memory` do srep em `cls.ini` não é reduzida (a 50% a extração falhava com o erro "broken compressed data")
- Uma pasta pronta com um programa ou jogo, sem instalador, pode ser usada como origem: ela é copiada para `App` com barra de progresso e cancelamento, o exe principal é encontrado como de costume (você pode informar o seu, inclusive um caminho completo dentro da pasta). Uma pasta com instalador continua sendo tratada como antes
- Foi adicionado o botão "Escolher pasta..." ao lado de "Vários discos...": a pasta é escolhida para portabilização em vez de ser aberta como arquivo compactado
- Jogos da engine X-Ray 1.6 (com `xrRender_R4.dll`): se ainda não existir o arquivo de configurações do jogo `_appdata_\user.ltx`, um é criado com o renderizador DirectX 11. O antigo renderizador DirectX 9 não consegue compilar shaders em algumas placas de vídeo (verificado na Intel UHD 630 integrada), e o jogo fecha com um erro de placa de vídeo. Um `user.ltx` existente não é alterado; para uma placa sem DirectX 10/11 basta definir `renderer renderer_r1` nele
- O texto das janelas de erro dos mecanismos de extração voltou a ser legível no log: o cirílico não vira mais pontos de interrogação

## v11.2

- A configuração de arquivo que funcionou (`arc.ini`) é memorizada em `archives.cfg`: na próxima vez ela é tentada primeiro, e não há mais tentativas fracassadas desnecessárias com janelas de erro
- As janelas de erro dos mecanismos de extração são lidas e fechadas automaticamente, o texto delas vai para o log do programa; diante de uma mensagem de método de compressão não suportado, o programa passa sozinho para a próxima configuração
- O build de lançamento agora embute no exe mais uma ferramenta auxiliar de extração (`innounp.exe`), assim como o `innoextract.exe` e o 7-Zip já eram embutidos

## v11.1

- Se um jogo em uma engine antiga não tiver o arquivo `fsgame.ltx` (o script do instalador o cria durante a instalação, então ele não existe na forma extraída), o Portabilizer cria um padrão na raiz do jogo. Sem ele esses jogos travavam ao iniciar com `Cannot open file "fsgame.ltx"`. Os saves e logs vão então para `App\_appdata_`, ou seja, dentro da pasta portátil. O conjunto foi testado em um jogo; se você tiver o arquivo verdadeiro, coloque-o no lugar do criado
- Escolha mais inteligente do exe principal em uma pasta com uma dúzia de arquivos: tem prioridade o exe cujo nome corresponde ao nome do programa; havendo cópias de 32 bits e de 64 bits, é usada a de 64 bits; editores, configuradores e servidores vão para o fim da fila. Você só precisa escolher quando os candidatos são realmente equivalentes
- As pastas `redist`, `prereq`, `directx` e semelhantes são tratadas como pastas de serviço: instaladores nelas (por exemplo, `D3D11Install.exe` em versões Steam) não são tomados pelo jogo e são listados no relatório de componentes do sistema
- Utilitários de teste (`testapp`) e arquivos exe das pastas `dedicated`, `server`, `editor` vão para o fim da fila: em jogos com vários arquivos exe em `bin` o principal é escolhido sem perguntas extras
- Verificação das partes do instalador Inno (`name-1.bin`, `name-2.bin`…): partes ausentes, vazias e baixadas pela metade são citadas no log antes de a extração começar
- Se instaladores de componentes do sistema (Visual C++, PhysX, DirectX, OpenAL, .NET) forem encontrados dentro de `App`, o `Install_redist.bat` é criado ao lado do resultado: ele os instala silenciosamente um a um (uma vez, como administrador, no computador do jogo)

## v11.0

- O painel de recomendações não fica mais calado após uma falha: há dicas para os casos "instalador não encontrado nos discos" e "falha na instalação" e, se não houver dica pronta, o painel informa isso e indica o log
- Após a portabilização, o programa avisa se há instaladores de componentes do sistema (PhysX, Visual C++, DirectX, .NET) dentro de `App`: eles precisam ser instalados uma vez no computador em que você vai jogar, e isso exige direitos de administrador
- Um arquivo compactado que não contém nem programa nem instalador, apenas imagens de disco (`.iso`), agora é tratado como um conjunto de discos de jogo: as imagens são extraídas na ordem dos números e um instalador é procurado nelas. Antes, um arquivo assim terminava com o erro "Exe principal não encontrado"
- Caixa de seleção "Desativar otimizações de tela cheia (jogos antigos)" (`--nofso` na linha de comando): com ela, jogos antigos no Windows 10/11 não ficam mais pretos nem piscam. O `Launch.bat` define a camada de compatibilidade para o jogo somente durante a execução, o registro não é alterado e não são necessários direitos de administrador. Se o exe usar DirectDraw ou Direct3D 8, uma dica para ativá-la aparece no log e nas recomendações
- InstallShield: a subpasta para grupos como `Common<Name>` agora é deduzida da estrutura do cabinet (uma pasta vazia de nível superior com esse nome), não apenas para dois grupos conhecidos. O script `setup.inx` é criptografado, então isso é uma suposição: o programa registra isso no log. Os conhecidos `CommonBundles` e `CommonSettings` funcionam como antes
- 110 novas frases foram traduzidas para todos os idiomas do programa (dicas de falha, relatório pós-portabilização, caixa de compatibilidade, modo "Vários discos", compactação NTFS e mais). Antes, eram exibidas em russo
- Os arquivos `.pyc` e as pastas `__pycache__` foram removidos do repositório e o `.gitignore` foi adicionado: o cache do Python não entra mais nos commits
- As linhas de configurações na aba "Conversor" (modo, execução, caixas de seleção) passam para uma nova linha se a janela for estreita: antes, algumas caixas ficavam cortadas e invisíveis

## v10.9

- Alterações técnicas

## v10.8

- Os arquivos de reserva `Portabilizer.bat` e `Portabilizer (R).bat` ficaram mais inteligentes. Eles executam o `Portabilizer.exe` e, se o computador o bloquear (`Access is denied` em computadores de escola e de trabalho), avisam e abrem o Portabilizer pelo Python por conta própria. Isso exige o Python instalado com Tkinter e o `portabilizer_v8.py` ao lado deles, na subpasta `source`, em `..\source` ou um nível acima (o launcher coloca os fontes em `source` sozinho)
- O `build.bat` e o processo de lançamento pegam esses arquivos bat de `assets\bat`, então `dist` e o arquivo compactado contêm arquivos idênticos
- A versão no programa foi corrigida: a versão 10.7 foi compilada com o número 10.6

## v10.7

- Alterações técnicas

## v10.6

- Alterações técnicas

## v10.5

- O erro "Cannot create symbolic link" do 7-Zip (arquivos vindos de macOS/Linux) não interrompe mais a extração quando é a única causa da falha: o Windows sem direitos de administrador não cria esses links, mas os outros arquivos são extraídos e isso basta
- Execução alternativa: `Portabilizer.bat` e `Portabilizer (R).bat` agora ficam ao lado do `Portabilizer.exe`. Em alguns computadores restritos (por exemplo, de trabalho) o exe não abre com duplo clique, mas abre pelo bat

## v10.4

- Novo tipo de instalador: disco InstallShield (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Os arquivos são lidos diretamente dos cabinets, sem executar o instalador e sem direitos de administrador; o MD5 é conferido para cada arquivo. Do disco é aproveitado apenas o jogo (sem DirectX, Adobe Reader, TeamSpeak e outros idiomas), instaladores como o PhysX são colocados em `App\_redist` e instalados uma vez no computador de jogos

## v10.3

- Jogos em disco e novos tipos de instalador: um jogo em vários discos em uma única tarefa com o botão "Vários discos..." ao lado do campo "Arquivo". Adicione pastas, arquivos compactados (zip, 7z, rar) e imagens iso um a um, a ordem não importa. Os discos são organizados em uma pasta de trabalho com nomes em caracteres latinos (Disc1, Disc2...), o que elimina o erro 1311 causado por cirílico nos caminhos. As pastas de origem não são alteradas (a cópia de trabalho é feita com hard links). O instalador com a tabela de discos é encontrado automaticamente, os arquivos .cab do segundo disco são anexados automaticamente; a cópia de trabalho é excluída após uma montagem bem-sucedida
- Uma imagem `Discs\<label>.iso` é criada para cada disco, os rótulos de volume (TRAOD1, TRAOD2) são tirados do instalador, não dos nomes das pastas
- Um disco de jogo sem rótulo de volume no msi é reconhecido pelo Setup.exe/AutoRun.exe ao lado do msi; o msi de um disco é procurado antes de um instalador comum. Uma única pasta (disco de jogo) no campo "Arquivo" segue o mesmo caminho de um único disco
- Arquivos de configuração que o instalador grava com comandos INI (tabela IniFile) são criados durante a conversão do disco. Em um jogo trata-se do `Locale.ini`: sem ele o jogo fechava com o erro `Failed to load 'Locale.ini'`. A chave do registro para `Registry\keys.txt` é tirada de `SOFTWARE\...`, não das associações de arquivos
- Novo tipo: instalador Relic (gameInst.exe + Data\Install.lua). O jogo é montado direto de Data seguindo a lista do instalador (arquivos e .zip), sem uma cópia de 8 GB do disco e sem executar o gameInst.exe; o MD5 é conferido para cada arquivo. O registro (HKCU) é gravado e o runtime VC++ 2005 SP1 é adicionado. Também funciona para um disco dentro de um arquivo compactado: os arquivos são movidos (após a conferência do MD5), o espaço livre necessário é aproximadamente o tamanho do jogo. A chave do produto não é incluída na imagem; se o jogo precisar de ativação online em servidores da Relic que não existem mais, o conteúdo pode continuar bloqueado
- DirectX e Visual C++: Visual C++ 2005 e 2008 (side-by-side): o programa lê o manifesto do exe, descobre qual versão Microsoft.VC80/VC90 do CRT ou OpenMP é necessária e, se ela não estiver no sistema (WinSxS), coloca ao lado do jogo um conjunto adequado da pasta dx. Não são necessários direitos de administrador. Se a versão exigida não estiver disponível, o log e as notas informam qual é. Embutidos: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) e o OpenMP para eles
- Novos módulos pzp_lzx.py e pzp_cab.py: leitura de arquivos cab com compressão LZX (vcredist, msi, pacotes exe) em Python puro. tools/collect_sxs.py reúne na pasta dx conjuntos de vcredist_*.exe, msi, merge modules e zip: para adicionar outra versão, forneça a ele o vcredist necessário
- Bibliotecas DirectX/VC++ ausentes são procuradas não só no exe, mas também nos arquivos dll ao lado (em um jogo o `d3dx9_30.dll` é necessário para a dll da engine). O DX_fix.bat leva em conta a arquitetura do jogo (x86/x64) e coloca apenas as bibliotecas ausentes (antes, sempre usava x64 e copiava todos os 101 arquivos, o que quebrava jogos de 32 bits)
- A pasta dx também é procurada ao lado do Portabilizer.exe, não só dentro do exe; o build.bat avisa se dx não for encontrada
- Modo R e tamanho do resultado: o modo R funciona com pastas e vários discos. Após a confirmação do sucesso, as pastas e os arquivos de origem (todos os volumes, no caso de arquivos compactados) e as cópias temporárias são excluídos. A raiz de um disco e as pastas do usuário (Downloads, Desktop, Documents) nunca são excluídas. No modo R um disco Relic não é copiado, e sim movido para App. A descrição na aba "Versões" e a dica na janela de confirmação foram atualizadas
- Duas caixas de seleção opcionais na aba principal (desativadas por padrão, a escolha é memorizada). "Remover extras": remove de App os instaladores de VC++/DirectX/.NET, desinstaladores, arquivos msi de serviço e arquivos Readme em outros idiomas (o inglês fica), os dados do jogo não são tocados. "Compactar pasta com NTFS": compact /c, transparente para o jogo, sem necessidade de direitos de administrador; ignorado em sistemas que não são NTFS
- Outros: capturas de tela do jogo: a caixa "Capturas do jogo: TGA para PNG após sair" (desativada por padrão). A conversão é executada somente depois que você sai do jogo, somente para as capturas desse jogo, os originais são mantidos, com limite de 60 segundos. Ela é desativada excluindo `Screenshots_PNG.txt` ao lado do Launch.bat
- build.bat: se o Python não for encontrado e a pasta python_installer (ou tools, ou ao lado do build.bat) contiver um instalador python-*.exe, o build se oferece para instalá-lo para o usuário atual sem direitos de administrador. O Portabilizer.exe pronto não precisa do Python. O instalador em si não faz parte do repositório

## v10.2

- Jogos em disco: o build corrigido do jogo (TRAOD_P4.exe) é escolhido como exe principal em vez do `Launcher.exe`: sem direitos de administrador o launcher fecha silenciosamente, e o Launch.bat "não fazia nada"
- A imagem de disco `Discs\<label>.iso` agora também é criada quando o jogo estava dentro de um arquivo compactado (antes, era pulada porque a pasta do instalador ficava dentro da pasta de saída)

## v10.1

- Instaladores de vários discos: arquivos `.cab` ausentes (segundo a tabela Media, por exemplo `Release.cab` e `Common.cab` do disco 2) são procurados ao lado, em pastas vizinhas e dentro do arquivo compactado e anexados ao instalador automaticamente; se um arquivo faltar, o log diz claramente qual é necessário e em qual disco ele está
- Um ZIP ou outro arquivo compactado com várias pastas de discos (`диск 1`, `диск 2`) é processado como uma única tarefa: o instalador de um arquivo com um jogo em disco não é mais substituído pelo `Launcher.exe` do disco

## v10.0

- Conversão de jogos em disco. Se você escolher o instalador `.msi` de um jogo antigo em disco, o Portabilizer agora faz o seguinte sozinho:
- lê suas tabelas (os rótulos de disco `TRAOD1`/`TRAOD2`, entradas de registro, pastas "do disco");
- move os arquivos "do disco" (por exemplo, `Data\Audio`) para a pasta do jogo sem copiá-los (nenhum espaço é desperdiçado);
- cria `Registry\<game>.reg` com as configurações que o instalador gravava (no registro do usuário, sem direitos de administrador) e `keys.txt`, para que as configurações do jogo sejam mantidas;
- monta uma imagem do primeiro disco `Discs\<label>.iso` a partir da pasta que contém o instalador (se ela tiver `Data`); o Launch.bat a monta antes de iniciar e a desmonta depois;
- aplica ao exe correções de compatibilidade verificadas (atualmente: vídeo VMR9 por padrão para uma engine antiga, sem o qual o jogo trava na introdução no Windows 10/11); o original é salvo como `.bak`
- Se não houver instalador (uma pasta de jogo pronta), o log mostra pistas sobre o exe: quais chaves de registro ele lê e se verifica a presença de disco
- Corrigido: `{ROOT}` em `.reg` era substituído por barras invertidas simples (o `.reg` precisa de duplas); as configurações salvas agora são carregadas antes dos arquivos `.reg` principais, para que os caminhos continuem corretos após mover a pasta
- Notas sobre a conversão de discos: `docs/AoD_notes.md`

## v9.4

- Jogos antigos em disco: pasta de trabalho na execução. Se o exe estiver em `bin` e houver `data` ao lado de `bin`, o Launch.bat executa o jogo a partir da raiz da instalação (caso contrário ele não encontra seus dados e trava durante o carregamento)
- Uma pasta `Discs` ao lado do Launch.bat: as imagens `*.iso` dela são montadas antes de iniciar e desmontadas depois que o programa é fechado (como "Montar" no Explorador, sem direitos de administrador)
- Uma pasta `Registry` ao lado do Launch.bat: os arquivos `*.reg` são carregados no registro do usuário antes de iniciar (`{ROOT}` neles é substituído pelo caminho da pasta portátil); as chaves de `Registry\keys.txt` são salvas em `Registry\saved` após a saída e carregadas na próxima vez
- O `Portable.ps1` é criado para isso; sem as pastas `Discs` e `Registry` o Launch.bat funciona como antes

## v9.3.5

- Exe principal: os auxiliares de serviço do InstallShield (_ISDel.exe e semelhantes) não são mais escolhidos como o programa

## v9.3.4

- MSI: antes da extração, verifica-se quais arquivos não compactados estão faltando ao lado do msi (por exemplo, nem todos os arquivos do segundo disco). Esses arquivos são pulados, todo o restante é extraído; a lista de arquivos pulados é gravada no log

## v9.3.3

- MSI: os arquivos do componente DirectX9 (a pasta DirectX9 no disco) são pulados durante a extração, sem eles o msiexec falhava com o erro 1309

## v9.3.2

- Pacotes MSI que precisam do mecanismo InstallScript (isscript.msi, exige direitos de administrador): a extração sem instalação agora é tentada novamente em uma cópia temporária do pacote sem as ações InstallScript. O msiexec.log permanece na pasta de resultado

## v9.3.1

- Corrigida a extração MSI sem instalação: o msiexec recebia um parâmetro TARGETDIR formatado incorretamente (com espaços no caminho) e mostrava a ajuda em vez de funcionar

## v9.3

- Nova aba "Imagem ISO": cria, a partir de uma pasta com os arquivos de um disco, uma imagem ISO com o rótulo de volume necessário (por exemplo, TRAOD1). Para jogos antigos que pedem para inserir o disco: a imagem é montada com o botão direito em "Montar" (Windows 10 e 11), aparece como uma unidade de DVD com esse rótulo, e o jogo enxerga o "disco"
- A imagem é criada sem programas de terceiros (ISO 9660 e Joliet: nomes longos e Unicode, arquivos de até 4 GB)
- Traduzido para todos os 34 idiomas

## v9.2

- Atalho na área de trabalho: após a montagem o Portabilizer pergunta se deve criar um atalho. Um duplo clique nele executa o programa a partir da pasta portátil
- O ícone do atalho é tirado do próprio programa; se o exe não tiver ícone, é usado um .ico próximo ou o ícone do autorun.inf do disco
- A pasta de resultado contém Create_Shortcut.bat: se a pasta tiver sido movida, execute-o e o atalho é criado novamente. A aba "Histórico" tem um botão "Atalho na área de trabalho" para pastas já montadas
- Corrigido: as janelas "Abrir"/"Salvar" em programas portáteis não mostram mais "Location is not available". O Launch.bat agora cria em Data as pastas Desktop, Downloads, Music, Pictures, Videos e Saved Games (antes elas não existiam, e o Windows abria o diálogo exatamente ali). Para pastas já montadas, basta recriar o Launch.bat com o modo "Somente Launch.bat" ou criar essas pastas em Data manualmente
- Traduzido para todos os 34 idiomas

## v9.1

- Idioma da interface: uma aba "Idioma" (com um globo), como nas configurações do Windows: cada idioma aparece com seu próprio nome e, abaixo, o nome no idioma da interface. A janela, as dicas, o registro, as caixas de diálogo e o histórico estão traduzidos. Ao trocar o idioma, a janela reinicia; suas configurações são mantidas
- Idiomas: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Na primeira execução, é usado o idioma do Windows (se estiver entre os traduzidos); caso contrário, inglês
- O arquivo portabilizer.log continua sendo escrito em russo, o que facilita a análise de erros

## v9.0

- Não é preciso instalar bibliotecas: o programa vê quais um jogo ou aplicativo precisa e oferece colocá-las ao lado do exe (os arquivos estão embutidos no Portabilizer)
- DirectX: junho de 2010 e versões antigas 2005-2009 (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) para jogos antigos
- Visual C++ 2010, 2012, 2013 e 2015-2022, OpenAL (junto com wrap_oal.dll)
- Conjuntos Cab que o programa não consegue ler sozinho não são mais ignorados: a extração fica por conta do expand.exe (Windows)
- O conjunto de bibliotecas é gerado pelo script tools/collect_redist.bat

## v8.9

- Modo R: um exe comum não é mais copiado, mas movido para a pasta App. No mesmo disco isso é instantâneo e não exige espaço extra (antes, era preciso o dobro de espaço durante a execução)
- Para arquivos compactados e instaladores, o modo R ainda precisa de espaço: eles são extraídos primeiro e só depois a origem é excluída. Você pode extrair para outro disco usando o campo "Destino"
- A dica e a janela de confirmação do modo R foram atualizadas
- Ícones de lápis em pixels (azul para a versão comum, vermelho para R) com o tema "Clássico (do sistema)"; os outros temas mantêm ícones suaves

## v8.8

- Verificação de atualizações: o programa consulta o GitHub Releases por conta própria e avisa quando sai uma nova versão (pode ser desativada na caixa de seleção da aba "Versões")
- Funciona melhor com o Portabilizer Launcher: versões em lista, descrição das novidades, instalação com um clique

## v8.7

- Temas: claro, escuro, temas vermelhos para o modo R, escolha sua própria cor
- Busca automática por um 7-Zip instalado
- Bibliotecas DirectX dentro do programa (aparece uma caixa de diálogo se um jogo não as tiver)
- Inicialização sem solicitação do UAC para programas que pedem direitos de administrador
- Removida uma dica duplicada sobre memória
