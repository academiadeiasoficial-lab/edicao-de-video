---
name: transcricao
description: Transcreve localmente, com o Whisper e em português, o vídeo da pasta BRUTO/ e salva em TRABALHO/ o texto com o tempo de início e fim de cada frase (também .srt e .json). Use sempre que a pessoa pedir para transcrever, tirar o texto, gerar legenda ou "ver o que eu falei" num vídeo, ou quando outra etapa da edição (como o plano-de-edicao) precisar da transcrição e ela ainda não existir em TRABALHO/.
---

# Transcrição

Transcreve o vídeo bruto no próprio computador (grátis, sem enviar nada para a internet) e deixa a transcrição pronta para as próximas etapas da edição.

## O que precisa estar instalado

| | Mac | Windows |
|---|---|---|
| Python do Whisper (pacote `openai-whisper`) | `~/.whisper-env/bin/python` | `%USERPROFILE%\.whisper-env\Scripts\python.exe` |
| FFmpeg | `brew install ffmpeg` | `winget install Gyan.FFmpeg` |
| Script desta skill | `~/.claude/skills/transcricao/scripts/transcrever.py` | `%USERPROFILE%\.claude\skills\transcricao\scripts\transcrever.py` |

Se o Python do Whisper não existir, crie o ambiente `.whisper-env` na pasta do usuário e instale `openai-whisper` nele, pedindo permissão antes.

## Pastas do projeto

Esta skill vale para qualquer projeto (cada vídeo tem a sua pasta). `BRUTO/`, `TRABALHO/`, `FINAL/` e `ESTILOS/` são os nomes padrão, mas aceite variações de maiúsculas ou de nome (`bruto/`, `Bruto/`, `estilo/`...). Se o material bruto estiver solto na pasta, sem subpastas, pergunte à pessoa se pode criar `BRUTO/`, `TRABALHO/` e `FINAL/` e organizar os arquivos nelas.

## Passo a passo

1. Veja o que há em `BRUTO/`. Se houver mais de um vídeo e a pessoa não disse qual, pergunte qual deles transcrever. Se houver só um, use esse. Se a pasta estiver vazia, peça para ela colocar o vídeo lá.
2. Se já existir `TRABALHO/<nome>.json` para esse vídeo, avise e pergunte se quer refazer, porque transcrever de novo leva tempo.
3. Rode o script **a partir da pasta do projeto**:
   Mac:
   ```bash
   ~/.whisper-env/bin/python ~/.claude/skills/transcricao/scripts/transcrever.py "BRUTO/<video>"
   ```
   Windows (PowerShell):
   ```powershell
   $env:PYTHONIOENCODING = 'utf-8'
   & "$env:USERPROFILE\.whisper-env\Scripts\python.exe" "$env:USERPROFILE\.claude\skills\transcricao\scripts\transcrever.py" "BRUTO\<video>"
   ```
   - O modelo padrão é o `turbo`: boa precisão em português e velocidade razoável. Na primeira vez, ele baixa cerca de 1,5 GB.
   - Para um teste rápido, use `--modelo small`. Para a máxima precisão, use `--modelo large`, que é mais lento.
   - Um vídeo longo pode levar vários minutos, então rode o comando em segundo plano e avise a pessoa.
   - Se o comando falhar por falta de permissão para baixar o modelo ou para ler arquivos do sistema, rode-o de novo fora da proteção (sandbox) do terminal. O script só lê `BRUTO/` e escreve em `TRABALHO/`.
4. Quando terminar, mostre à pessoa as primeiras frases de `TRABALHO/<nome>.transcricao.txt` e diga quantas frases saíram, quanto tempo o vídeo tem e onde os arquivos ficaram.

## O que o script gera em `TRABALHO/`

| Arquivo | Para quê |
|---|---|
| `<nome>.transcricao.txt` | Leitura humana: uma frase por linha, no formato `[00:00:01.200 → 00:00:04.560] texto` |
| `<nome>.srt` | Legenda padrão, que pode subir no YouTube ou abrir em qualquer editor |
| `<nome>.json` | Frases **e palavras** com tempos exatos. O `plano-de-edicao` usa este arquivo para achar pausas e retomadas |

## Revisão

O Whisper às vezes erra nomes próprios, marcas e termos técnicos. Se a pessoa apontar erros, corrija o texto nos três arquivos sem mexer nos tempos.
