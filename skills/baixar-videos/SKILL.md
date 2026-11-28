---
name: baixar-videos
description: Baixa vídeos (ou só o áudio) do YouTube, Facebook, Instagram, TikTok, X/Twitter, Kwai e quase qualquer site, com o yt-dlp — um link, uma lista de links ou um canal/playlist inteiro — e salva título, canal e link para os créditos. Use sempre que a pessoa mandar um link de vídeo ou pedir para baixar, pegar, salvar ou "puxar" um vídeo, um take de referência, material de arquivo ou um áudio de qualquer lugar.
---

# Baixar vídeos de qualquer site

Explique em português simples e entregue o arquivo pronto, dizendo onde ele ficou.

## Ferramentas

- **yt-dlp**: rode com `python -m yt_dlp` (Windows) ou `python3 -m yt_dlp` (Mac). Se não estiver instalado, peça permissão e instale com `pip install -U yt-dlp`.
- **FFmpeg** (junta vídeo e áudio): `brew install ffmpeg` no Mac, `winget install Gyan.FFmpeg` no Windows.
- **Node.js**: o YouTube exige um "motor JavaScript". Passe **sempre** `--js-runtimes node` nos links do YouTube, senão faltam formatos.
- Se o yt-dlp der um erro estranho num site que antes funcionava, atualize primeiro: `pip install -U yt-dlp`.
- No Windows, se o yt-dlp não achar o FFmpeg: `--ffmpeg-location (Split-Path (Get-Command ffmpeg).Source)`.

## Onde salvar

- Se o vídeo é para um projeto, salve dentro da pasta do projeto, em `MATERIAL/VIDEOS DO YOUTUBE` (ou na pasta de material que o projeto já usa).
- Sem projeto definido: na pasta Downloads do usuário, em `Videos baixados`.
- Sempre grave o arquivo de créditos `LINKS E CANAIS.txt` na mesma pasta. Ao usar um trecho de outro canal no vídeo final, dê crédito ao canal e desconfie de canais que só repostam conteúdo alheio.

## Comandos prontos

Um vídeo, até 1080p, em MP4 que abre em qualquer editor.

Mac (Terminal):
```bash
d="<pasta de destino>"; mkdir -p "$d"
python3 -m yt_dlp --js-runtimes node -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --merge-output-format mp4 \
  -o "$d/%(title).70s [%(channel)s].%(ext)s" \
  --print-to-file "%(title)s | %(channel)s | %(webpage_url)s" "$d/LINKS E CANAIS.txt" --no-progress "<LINK>"
```

Windows (PowerShell):
```powershell
$d = "<pasta de destino>"; New-Item -ItemType Directory -Force $d | Out-Null
python -m yt_dlp --js-runtimes node -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --merge-output-format mp4 `
  -o "$d\%(title).70s [%(channel)s].%(ext)s" `
  --print-to-file "%(title)s | %(channel)s | %(webpage_url)s" "$d\LINKS E CANAIS.txt" --no-progress "<LINK>"
```

Variações (valem nos dois sistemas):

- **Vários links:** ponha um por linha num `.txt` e troque `"<LINK>"` por `-a "lista.txt"`.
- **Só ver o que tem, sem baixar:** `--print "%(title)s | %(channel)s | %(duration)s s | %(view_count)s views | %(upload_date)s"`.
- **Listar um canal ou playlist sem baixar:** `--flat-playlist --print "%(title)s | %(url)s"`.
- **Só o áudio (MP3):** `-x --audio-format mp3 -o "<pasta>/%(title).70s.%(ext)s"`.
- **Vertical (Shorts, Reels, TikTok):** o mesmo comando; o yt-dlp mantém a proporção original.
- **Trecho de um vídeo longo** (ex.: de 1:20 a 1:45): acrescente `--download-sections "*00:01:20-00:01:45" --force-keyframes-at-cuts`.
- **Qualidade máxima (4K):** troque o `-f` por `"bv*+ba/b"`. Pode vir em WebM; converta com o FFmpeg se o editor não abrir.

## Instagram, Facebook e conteúdo que pede login

- Posts públicos do Instagram e do Facebook costumam baixar direto.
- Se der "login required", "private" ou "rate-limit", use os cookies do navegador em que a pessoa já está logada: `--cookies-from-browser chrome` (ou `edge`, `firefox`, `safari`). No Chrome e no Edge, o navegador precisa estar **fechado**. Nunca peça nem digite a senha da pessoa.
- Não baixe conteúdo privado de terceiros sem autorização.

## Depois de baixar

1. Confira que o arquivo abre e tem som: `ffprobe -v error -show_entries format=duration -of csv=p=0 "<arquivo>"`.
2. Diga à pessoa o nome do arquivo, a pasta, a duração e a resolução.

## Imagens e vídeos livres (Wikimedia Commons)

Para fotos e filmagens de arquivo com licença livre e crédito automático, use `scripts/baixa_commons.py`. Ele recebe uma lista (cada linha: `nome local | File:Título no Commons`), salva em `../YOUTUBE/MATERIAL` relativo ao script e escreve `CREDITOS DO MATERIAL.txt`. Copie o script para a pasta `TRABALHO` do projeto antes de usar, ou ajuste a variável `DEST`.
