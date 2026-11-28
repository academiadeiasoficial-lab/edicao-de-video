---
name: sound-layer
description: Coloca e confere os efeitos sonoros de um vídeo com animação (HyperFrames, Remotion, mapas animados, qualquer MP4 sem som) no ponto exato de cada corte, movimento e parada da imagem, usando gravações reais e uma conferência medida quadro a quadro (qa.py), porque o Claude não ouve. Use quando a pessoa pedir efeitos sonoros "no lugar certo", sound design de animação, whooshes/impactos/cliques sincronizados com o movimento, ou reclamar que o som está fora da imagem. Para ambiente contínuo (vento, mar, cidade) e o mix final com narração, use a `ambientacao-sonora`; esta skill cuida dos efeitos presos ao movimento e da conferência contra a imagem.
---

# Sound layer (efeitos no lugar certo da imagem)

Baseada no projeto opus-sound-layer (licença MIT, veja `LICENSE` e `README.md`). Os scripts estão em `scripts/` desta pasta: não precisa clonar nada.

Você não ouve. Então: sons reais, colocados pela linha do tempo da animação, olhe cada som (forma de onda e espectro) e deixe a conferência (`qa.py`) e o **Earshot** decidirem. A pessoa dá a palavra final ouvindo.

## Como rodar
- Os scripts precisam de `numpy`, `scipy`, `soundfile`, `pyloudnorm` e `matplotlib`, e do FFmpeg. O jeito mais simples é usar o mesmo Python do Earshot:
  - Mac: `~/.earshot-env/bin/python ~/.claude/skills/sound-layer/scripts/X.py ...`
  - Windows (PowerShell): `& "$env:USERPROFILE\.earshot-env\Scripts\python.exe" "$env:USERPROFILE\.claude\skills\sound-layer\scripts\X.py" ...`
  - Se a pessoa tiver o `uv`, também funciona `uv run <pasta-da-skill>/scripts/X.py ...` (é o que o README original usa).
- Rode da pasta do projeto do vídeo, onde fica a pasta `audio/`.
- Use os scripts como estão. **Nunca reescreva os scripts nem afrouxe um limite para passar na conferência.**

## Fontes de som (nesta ordem)
1. **Os sons da própria pessoa**: se ela usa a skill `ambientacao-sonora`, procure no catálogo dela (`catalogar.py --buscar`) e com `earshot rank "<descrição do som>" "<pasta de sons>"`. No `cues.json`, passe o **caminho do arquivo** direto (o `mix.py` aceita qualquer arquivo).
2. **Se faltar:** `sfx.py search "<material ação>" --type <tipo>` (Openverse/Freesound, CC0) ou a skill `foley`. Confira com o Earshot (`describe` e `realness`) antes de usar e guarde o aprovado na pasta de sons da pessoa, com o crédito.
3. **Biblioteca pronta:** `sfx.py kit` baixa 1.139 sons CC0 (pacotes Kenney e gravações do Freesound). Alguns soam como som de jogo: pergunte à pessoa se ela quer usar antes de baixar. O primeiro download demora; rode em segundo plano.
4. Nunca sintetize impacto, clique ou whoosh. Nada de som de meme.
5. O estilo do canal manda (`ESTILOS/ESTILO.md` e a skill `ambientacao-sonora`): todo som precisa de motivo na tela.

## 1. Cues (a partir da animação)
Gere `audio/cues.json` com o tempo da própria animação (springs, easings, `data-start`, keyframes do HyperFrames). **Nunca digite números de quadro na mão.** Formato: `mix.py --schema`.

| tag | quando |
|---|---|
| `cut` | troca de quadro inteira |
| `move` | quadro de maior velocidade |
| `land` | quadro em que o movimento para |
| `appear` | elemento surge |

Um cue "herói" a cada ~4 s (logo, revelação), com camada (`"a+b"`) e `stop_before`.

**Alinhamento:** use `"align": "peak"` (o padrão) em impacto, batida e whoosh. `"start"` só em som sem "respiro" antes do golpe. Um impacto com meio segundo de silêncio antes do pico, alinhado por `start`, cai atrasado no corte, e o `qa.py` não pega isso (ele só confere sincronia de cue com `peak`). Quem pega é o `earshot timeline`, por isso ele é obrigatório no passo 4.

Pausa planejada sem som (ex.: trecho só com narração, que entra depois): marque em `"silence_ok": [[início, fim]]`, senão o `qa.py` acusa silêncio.

## 2. Olhar os sons
`sfx.py sheet` (ou `browse`) desenha forma de onda e espectro. **Abra a imagem e olhe.** Recuse: dois eventos num clipe, ruído constante, clique dentro de whoosh, linhas senoidais limpas em som que deveria ser físico.

## 3. Montar
Renderize a imagem sem som primeiro (com prévia aprovada pela pessoa), depois:
```
python scripts/mix.py audio/cues.json
ffmpeg -i video_mudo.mp4 -i audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest out/final.mp4
python scripts/qa.py out/final.mp4
```
Narração e ambiente contínuo entram pela `ambientacao-sonora` (`mixar.py`, -14 LUFS, ambiente abaixando sob a voz). Use o `mix.wav` desta skill como uma das camadas, ou passe a narração no campo `voice` do `cues.json`.

## 4. Conferir
- Corrija cada FAIL mudando cues ou sons, nunca os scripts nem os limites. No máximo 2 rodadas; se sobrar FAIL, pare e relate.
- Abra `audio/qa.png` e descreva o que aparece em cada cue herói.
- Confirme com `earshot timeline out/final.mp4 --cues "..."`, se o Earshot estiver instalado.

## 5. Entregar
- `out/final.mp4` (prévia para a pessoa ouvir antes do render final)
- Créditos dos sons de fora (`audio/kit/CREDITS.md` e os que você adicionou)
- `LISTEN.md`: 5 tempos para a pessoa conferir no ouvido, cada um com o que deve soar ali.

Não diga que o som "está bom". Relate o que as conferências mostram (quantos PASS/FAIL, o que ficou pendente, o que o qa.png mostra) e deixe a pessoa ouvir. Tudo em português do Brasil.
