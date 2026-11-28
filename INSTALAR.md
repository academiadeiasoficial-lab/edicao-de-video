# INSTALAR.md: instruções para o Claude

Este arquivo é para o Claude ler durante a instalação. O aluno não precisa abrir.

Regras gerais:
- Peça permissão antes de instalar qualquer coisa e explique cada passo em português simples.
- Avise antes de qualquer passo que peça senha do computador ou clique numa janela. Nunca digite senhas.
- Mac: use Homebrew. Windows: use winget, e no PowerShell use `npm.cmd` e `npx.cmd` no lugar de `npm` e `npx`.
- Nas pastas abaixo, `~` é a pasta do usuário (no Windows, `%USERPROFILE%`).
- Se uma skill com o mesmo nome já existir em `~/.claude/skills`, pergunte antes de substituir.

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

Crie cada ambiente na pasta do usuário:

1. **`.whisper-env`** (transcrição): `python -m venv ~/.whisper-env` e, dentro dele, `pip install openai-whisper numpy yt-dlp`. Teste transcrevendo um áudio curto.
2. **`.earshot-env`** (os "ouvidos" das skills de som):
   - `python -m venv ~/.earshot-env`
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

Estas skills são de outros autores e são instaladas direto do repositório deles, que fica sempre atualizado. Para cada uma, prefira `npx skills add <repositório> -g` (escolha **Claude Code** quando perguntar). Se não funcionar, clone o repositório numa pasta temporária e copie a pasta indicada para `~/.claude/skills/`.

| Skill | Repositório | Pasta da skill | Observação |
|---|---|---|---|
| hyperframes, hyperframes-cli, hyperframes-registry, media-use, figma, slideshow, remotion-to-hyperframes, reverse-any-video, style-sampling | heygen-com/hyperframes | (instala todas) | `npx skills add heygen-com/hyperframes --all -g` |
| mapcast | 21prnv/mapcast | `skills/mapcast` | baixa mapas e Chromium no primeiro uso |
| gbro-collage-info | pyang5166/gbro-collage-info | raiz do repositório | rode `scripts/check_setup.sh` (no Windows, pelo Git Bash) |
| ffmpeg-skill | kajisho5/ffmpeg-skill | `skills/ffmpeg-skill` | |
| rea-video | JuneYaooo/rea-video | `skills/rea-video` | precisa do pacote do passo 2.3 |
| humanizer | blader/humanizer | raiz do repositório | textos em inglês |
| humanizador | profdorly/humanizador | raiz do repositório | textos em português |
| lemo-opuscar | lemomo-ai/lemo-opuscar | `plugin/skills/lemo-opuscar` | ou como plugin: `claude plugin marketplace add lemomo-ai/lemo-opuscar` e `claude plugin install lemo-opuscar@lemolab`. No primeiro uso ele baixa a biblioteca de estilos em `~/lemo-opuscar` |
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

Quando o aluno pedir para atualizar: baixe a versão nova deste repositório, mostre quais skills mudaram e substitua só depois que ele confirmar. Para as skills do passo 4, rode de novo `npx skills add <repositório> -g` (ou `claude plugin update` no caso do lemo-opuscar).
