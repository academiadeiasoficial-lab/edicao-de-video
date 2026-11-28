# INSTALAR.md: instruções para o Claude

Este arquivo é para o Claude ler durante a instalação. O aluno não precisa abrir.

Regras gerais:
- Peça permissão antes de instalar qualquer coisa e explique cada passo em português simples.
- Avise antes de qualquer passo que peça senha do computador ou clique numa janela. Nunca digite senhas.
- Mac: use Homebrew. Windows: use winget, e no PowerShell use `npm.cmd` e `npx.cmd` no lugar de `npm` e `npx`.
- Nas pastas abaixo, `~` é a pasta do usuário (no Windows, `%USERPROFILE%`).
- Se uma skill com o mesmo nome já existir em `~/.claude/skills`, pergunte antes de substituir.
- No winget, acrescente sempre `--accept-package-agreements --accept-source-agreements` (sem isso ele pode parar esperando uma resposta que o aluno não vê).
- No Windows, chame o Python pelo inicializador `py -3.12` (o comando `python` pode abrir a Microsoft Store).
- **Se algum passo der erro, contorne e siga**: veja a seção "Se der problema" logo abaixo.

## Se der problema: contorne e siga

O aluno é leigo e não sabe resolver erro. Quem resolve é você. Regras:

1. **Não pare na primeira falha.** Leia a mensagem de erro, descubra a causa e tente outro caminho. Use a tabela abaixo para os problemas conhecidos.
2. **Explique em uma frase simples** o que aconteceu e o que você vai tentar ("o Windows bloqueou o comando por segurança; vou rodar de outro jeito, só para esta instalação").
3. **Um passo travado não trava o resto.** Se algo não tiver solução depois de 2 ou 3 tentativas diferentes, anote, siga com os outros passos e, no relatório final, diga o que ficou faltando e o que o aluno pode fazer.
4. **Nunca contorne mexendo em segurança de forma permanente** (desligar antivírus, mudar política do Windows para sempre, rodar tudo como administrador sem necessidade). Prefira soluções que valem só para aquele comando.
5. **Comandos que fazem perguntas travam a instalação**, porque o aluno não vê a pergunta. Sempre use as opções que pulam perguntas (`-y`, `--yes`, `-e`, `--accept-package-agreements --accept-source-agreements` no winget).

### Windows

| Sintoma | Causa | O que fazer |
|---|---|---|
| `python` abre a Microsoft Store ou diz que não existe, mesmo depois de instalar | Atalho falso do Windows ("aliases de execução") | Use o inicializador `py -3.12` no lugar de `python`, ou o caminho completo `%LOCALAPPDATA%\Programs\Python\Python312\python.exe`. Para os ambientes, crie com `py -3.12 -m venv <pasta>` e depois use sempre o Python de dentro do ambiente (`<pasta>\Scripts\python.exe`). |
| Erro em vermelho dizendo que a execução de scripts está desabilitada (`npx.ps1`, `npm.ps1`, `install.ps1`) | Política de execução do PowerShell | Use `npm.cmd` e `npx.cmd`. Para um instalador `.ps1`, rode só aquele arquivo com `powershell -ExecutionPolicy Bypass -File .\install.ps1 ...`. Não mude a política do computador. |
| Programa recém-instalado "não encontrado" | O terminal ainda não leu o novo caminho | Recarregue o caminho na mesma janela: `$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')`. Se ainda falhar, use o caminho completo do programa ou peça ao aluno para fechar e abrir o Claude. |
| `winget` não existe | Windows antigo ou sem o "Instalador de Aplicativo" | Peça ao aluno para atualizar o "Instalador de Aplicativo" (App Installer) pela Microsoft Store, ou baixe os instaladores oficiais (nodejs.org, python.org, git-scm.com, gyan.dev para o FFmpeg). No instalador do Python, marque "Add python.exe to PATH". |
| winget pede para aceitar termos e fica parado | Pergunta escondida | Repita com `--accept-package-agreements --accept-source-agreements`. |
| A pasta criada na Área de Trabalho não aparece | A Área de Trabalho está dentro do OneDrive | Descubra o caminho real com `[Environment]::GetFolderPath('Desktop')` e crie a pasta lá. |
| Comandos com `~`, `/` ou `$env:` falham | Você está rodando no Git Bash, não no PowerShell (ou o contrário) | Confira qual terminal está usando e adapte: no Git Bash, use `~` e `/c/Users/...`; no PowerShell, use `$env:USERPROFILE` e `\`. |
| Download parado ou cortado no meio (modelos do Whisper, Earshot, torch) | Antivírus ou internet instável | Tente de novo; o pip e os modelos retomam. Se o antivírus bloquear, avise o aluno e peça para ele liberar só aquele arquivo, sem desligar o antivírus. |
| Erro "Microsoft Visual C++ 14.0 is required" ou DLL faltando | Falta o Visual C++ Redistributable | `winget install --id Microsoft.VCRedist.2015+.x64 -e`, e confira se está usando o Python 3.12 (as versões mais novas às vezes não têm pacote pronto). |
| Erro de caminho longo demais (`path too long`) | Limite antigo do Windows | Crie os ambientes em pastas curtas, direto na pasta do usuário, como já está nas instruções. |
| Script `.sh` (de Mac/Linux) não roda | O Windows não tem bash por padrão | Rode com o Git Bash: `"C:\Program Files\Git\bin\bash.exe" caminho/do/script.sh`. |

### Mac

| Sintoma | Causa | O que fazer |
|---|---|---|
| `python3.12 -m venv` falha (`ensurepip`, `libexpat`, `pyexpat`) | Problema conhecido do Python do Homebrew em algumas versões do macOS | Instale o uv (`brew install uv`) e crie o ambiente com `uv venv --python 3.12 <pasta>`; instale os pacotes com `uv pip install --python <pasta>/bin/python <pacotes>`. |
| Homebrew não instalado | Mac novo | O instalador do Homebrew pede a senha do Mac, e você não pode digitar senhas. Mostre ao aluno o comando oficial de brew.sh para ele colar no app Terminal, explique que a senha não aparece enquanto ele digita, e espere ele avisar que terminou. |
| Janela pedindo para instalar as "Ferramentas de Linha de Comando" | O Mac precisa delas para o Git e o Homebrew | Peça ao aluno para clicar em Instalar e esperar terminar. |
| `brew` não encontrado logo depois de instalar | O terminal ainda não conhece o caminho | Use `/opt/homebrew/bin/brew` (Macs com chip Apple) ou `/usr/local/bin/brew` (Macs Intel). |
| Erro de permissão ao instalar com o brew | O Homebrew pertence a outro usuário do Mac | Explique ao aluno e use alternativas que não precisam do brew (uv para Python, instalador oficial do nodejs.org). |

## 1. Programas

| Programa | Mac | Windows |
|---|---|---|
| Node.js LTS (22 ou mais novo) | `brew install node` | `winget install --id OpenJS.NodeJS.LTS -e` |
| Python 3.12 | `brew install python@3.12` | `winget install --id Python.Python.3.12 -e` |
| FFmpeg | `brew install ffmpeg` | `winget install --id Gyan.FFmpeg -e` |
| Git | `brew install git` | `winget install --id Git.Git -e` |
| Visual C++ Redistributable | não precisa | `winget install --id Microsoft.VCRedist.2015+.x64 -e` |

No Windows, feche e abra o PowerShell depois de instalar, para os programas aparecerem.

## 2. Ambientes de Python

Crie cada ambiente na pasta do usuário. O comando para criar muda conforme o sistema:
- Mac: `python3.12 -m venv <pasta>` (se falhar, use o uv, como na seção "Se der problema").
- Windows: `py -3.12 -m venv "$env:USERPROFILE\<pasta>"`.

Depois de criado, instale os pacotes **sempre com o Python de dentro do ambiente** (`<pasta>/bin/python -m pip install ...` no Mac; `<pasta>\Scripts\python.exe -m pip install ...` no Windows). Assim não importa qual Python o computador chama de `python`.

1. **`.whisper-env`** (transcrição): crie `~/.whisper-env` e, dentro dele, instale `openai-whisper numpy yt-dlp`. Teste transcrevendo um áudio curto.
2. **`.earshot-env`** (os "ouvidos" das skills de som):
   - crie `~/.earshot-env`
   - `pip install torch --index-url https://download.pytorch.org/whl/cpu`
   - `pip install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"`
   - `pip install numpy scipy soundfile pyloudnorm matplotlib`
   - `earshot doctor --fetch` (baixa cerca de 1,1 GB de modelos; avise que demora)
3. **rea-video** (análise de vídeos de referência): `pip install "rea-video[ocr] @ git+https://github.com/JuneYaooo/rea-video"` no Python do sistema ou no `.whisper-env`. Ele precisa de uma chave de API de um modelo de visão, configurada pelo aluno quando for usar.
4. **Navegador para renderizar**: `npm install -g playwright` e `npx playwright install chromium`.

No Mac, o Python do ambiente fica em `~/.whisper-env/bin/python`; no Windows, em `%USERPROFILE%\.whisper-env\Scripts\python.exe` (o mesmo vale para `.earshot-env`).

## 3. Skills deste repositório

Copie todas as pastas de `skills/` deste repositório para `~/.claude/skills/`: transcricao, plano-de-edicao, baixar-videos, ambientacao-sonora, sound-layer e cartoon-3d-short.

## 4. Skills que vêm direto da fonte oficial

Estas skills são de outros autores e são instaladas direto do repositório deles, que fica sempre atualizado. Para cada uma, prefira `npx skills add <repositório> -g -a claude-code --skill '*' -y` (as opções `-a claude-code` e `-y` evitam perguntas que travariam a instalação). Se não funcionar, clone o repositório numa pasta temporária e copie a pasta indicada para `~/.claude/skills/`.

| Skill | Repositório | Pasta da skill | Observação |
|---|---|---|---|
| hyperframes, hyperframes-cli, hyperframes-registry, media-use, figma, slideshow, remotion-to-hyperframes, reverse-any-video, style-sampling | heygen-com/hyperframes | (instala todas) | `npx skills add heygen-com/hyperframes -g -a claude-code --skill '*' -y` |
| mapcast | 21prnv/mapcast | `skills/mapcast` | baixa mapas e Chromium no primeiro uso |
| gbro-collage-info | pyang5166/gbro-collage-info | raiz do repositório | rode `scripts/check_setup.sh` (no Windows, pelo Git Bash) |
| ffmpeg-skill | kajisho5/ffmpeg-skill | `skills/ffmpeg-skill` | |
| rea-video | JuneYaooo/rea-video | `skills/rea-video` | precisa do pacote do passo 2.3 |
| humanizer | blader/humanizer | raiz do repositório | textos em inglês |
| humanizador | profdorly/humanizador | raiz do repositório | textos em português |
| lemo-opuscar | lemomo-ai/lemo-opuscar | `plugin/skills/lemo-opuscar` | copie a pasta para `~/.claude/skills/lemo-opuscar` (o comando `claude plugin` não existe no app do Claude, não use). No primeiro uso ele baixa a biblioteca de estilos em `~/lemo-opuscar` |
| foley | ekcheungAI/foley-skill | `foley` | usa o Earshot do passo 2.2 |
| video-use (opcional) | browser-use/video-use | siga o `install.md` do repositório | precisa de uma chave da ElevenLabs; pergunte ao aluno se ele quer instalar |

### Kit do Herk (cortes, estilos e gráficos sincronizados)

O Herk Edit Kit (nateherkai/herk-edit-kit, licença MIT) traz as skills **cut-silences**, **cut-mistakes**, **hyperframes-video-beats**, **style-library**, **video-storytelling** e **gsap**, que usam os scripts e a biblioteca de estilos do próprio kit.

1. Clone o kit na pasta do usuário: `git clone https://github.com/nateherkai/herk-edit-kit.git ~/herk-edit-kit`
2. Dentro dela: `npm ci` e `npm run setup` (no Windows, `npm.cmd`).
3. Copie para `~/.claude/skills/` só estas pastas de `~/herk-edit-kit/.claude/skills/`: `cut-silences`, `cut-mistakes`, `hyperframes-video-beats`, `style-library`, `video-storytelling` e `gsap`. As de HyperFrames do kit não precisam: já vieram do repositório oficial da HeyGen.
4. Explique ao aluno que essas skills chamam os scripts de `~/herk-edit-kit` (é lá que elas procuram `scripts/` e `style-library/`).
5. **Transcrição:** o kit usa a ElevenLabs por padrão (paga). Para fazer de graça, use a skill `transcricao` (Whisper local) e passe a transcrição pronta para o kit, como o próprio README dele permite.
6. **Marca:** os exemplos com a marca AI Automation Society que vêm no kit não podem ser usados nos vídeos do aluno; troque pela identidade visual dele.

## 5. Pasta de trabalho

Crie na Área de Trabalho a pasta `Meus vídeos` com as subpastas `BRUTO`, `ESTILOS`, `TRABALHO` e `FINAL`. Copie `~/.claude/skills/plano-de-edicao/assets/ESTILO-modelo.md` para `ESTILOS/ESTILO.md`.

## 6. Conferência final

Diga ao aluno:
- o que foi instalado e o que já estava instalado;
- se algum passo deu erro, e o que fazer;
- como começar: colocar o vídeo em `BRUTO`, abrir o Claude na pasta `Meus vídeos` e escrever "edita esse vídeo".

## Atualizar

Quando o aluno pedir para atualizar: baixe a versão nova deste repositório, mostre quais skills mudaram e substitua só depois que ele confirmar. Para as skills do passo 4, rode `npx skills update -g` (ou de novo o `npx skills add` do passo 4; no lemo-opuscar, copie de novo a pasta do repositório).
