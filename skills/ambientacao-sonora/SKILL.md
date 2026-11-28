---
name: ambientacao-sonora
description: Ambientação de som dos vídeos com sons reais — escolhe e mixa camadas de ambiente (vento, mar, chuva, fogo, cidade, multidão, máquina, sala, tensão) e efeitos presos às ações da tela, com entrada e saída suaves, ambiente abaixando sozinho sob a narração e volume final no padrão do YouTube (-14 LUFS). Use sempre que a pessoa pedir para ambientar, pôr som de fundo, som ambiente, efeitos sonoros, sound design, "deixar o som imersivo/cinematográfico", ou quando um vídeo estiver pronto para a mixagem final.
---

# Ambientação sonora

O som ambienta, não briga com a voz. **Antes de pôr qualquer som, pergunte: o que na tela justifica esse som?** Se nada justifica, não entra.

## Regras que nunca mudam
- **Prefira sons reais** (gravações), não sons sintetizados. Só baixe sons de sites quando a pessoa pedir, e sempre com licença livre.
- **O som casa com o lugar e o momento:** nada de passarinho em cena de fogo, guerra ou cidade à noite. Ouça antes de usar: muitos arquivos de "vento" têm pássaros misturados.
- **Tudo abaixo da voz.** A narração manda. Ambiente baixo e contínuo, efeitos pontuais.
- **Nada de "barulhão do nada"**, drone constante ou efeito repetido toda hora.
- **Whoosh de transição:** use os que soam como ar de verdade; os muito sintéticos cansam.
- **Prévia antes do render:** mande o som mixado com o vídeo para a pessoa ouvir e espere o "pode renderizar".

## O estilo de cada canal
Se o projeto tiver `ESTILOS/ESTILO.md`, siga o que ele diz sobre música de fundo, ambiente e efeitos. Se não disser nada, pergunte à pessoa antes da primeira mixagem:
1. Pode ter **música de fundo**? (Muitos canais narrados preferem sem.)
2. **Ambiente contínuo** sempre, ou só quando a cena pede?
3. **Efeitos** em cada ação/animação, ou só nos momentos fortes?

Anote as respostas no ESTILO.md para não perguntar de novo.

## Ferramentas (pasta `scripts/` desta skill)

Use o Python do Whisper: `~/.whisper-env/bin/python` no Mac ou `%USERPROFILE%\.whisper-env\Scripts\python.exe` no Windows. Ele precisa de `numpy` (instale com permissão se faltar). O FFmpeg precisa estar instalado.

1. **Registrar as pastas de sons da pessoa** (uma vez por pasta): pergunte onde ela guarda os efeitos sonoros e rode
   `python scripts/catalogar.py --pasta <nome-do-acervo> "<caminho da pasta>"`.
   Se ela não tiver nenhum som ainda, use a skill `foley` ou `sound-layer` para conseguir sons livres (CC0) e salve numa pasta dela, por exemplo `Efeitos Sonoros` dentro de Músicas ou Documentos.
2. **Catalogar** (rápido nas próximas vezes; só mede arquivos novos): `python scripts/catalogar.py` → `scripts/acervo.json` com duração, volume (LUFS), pico, se serve de ambiente (≥ 8 s) e etiquetas: vento, chuva, mar, agua, fogo, cidade, multidao, natureza, passaros, sala, maquina, transporte, guerra, porta, passos, tensao, transicao, impacto, interface, papel, musica.
3. **Procurar sons:** `python scripts/catalogar.py --buscar vento` (ou `--buscar mar tensao`). **Ouça antes**: confira se tem passarinho, voz ou música misturada.
4. **Montar o plano** `som/plano.json` dentro da pasta do vídeo (formato no topo de `scripts/mixar.py`): narração, camadas de ambiente com início/fim/volume/entrada/saída, efeitos com o segundo exato (`alinhar: "inicio"` para batida/porta/impacto, `"pico"` para whoosh) e, só se o estilo permitir, música.
5. **Mixar:** `python scripts/mixar.py som/plano.json --previa` (30 s para ouvir rápido) e depois sem `--previa`. Sai WAV 48 kHz estéreo em -14 LUFS, pico -1,5 dB, com as camadas abaixando sozinhas quando a voz fala.
6. **Ouvir antes de entregar (Earshot, os "ouvidos" do Claude)**, se estiver instalado: `~/.earshot-env/bin/earshot` no Mac ou `%USERPROFILE%\.earshot-env\Scripts\earshot.exe` no Windows. Não diga que um som "combina" ou "está no tempo" sem um número do Earshot.
   - Achar o som pela descrição: `earshot rank "vento frio e uivante, sem pássaros" "<pasta de sons>" --top 5`.
   - Achar o melhor trecho num arquivo longo: `earshot find ARQUIVO "<descrição>" --kind texture` (ambiente) ou `--kind event` (efeito).
   - Conferir se é gravação real ou sintetizado: `earshot realness ARQUIVO`. Em efeitos curtos é confiável; em ambientes longos e escuros trate como alerta e confira com `describe`.
   - `earshot describe ARQUIVO` diz o que o som parece e acusa música ou apito misturado.
   - Conferir a mixagem pronta com o vídeo: `earshot timeline VIDEO_COM_SOM.mp4 --cues "t1,t2,..."` e corrigir o que estiver atrasado ou adiantado (mais de 40 ms), enterrado (menos de 6 dB acima do fundo) ou estourando.
   - Não use `earshot forge`/`sfx`/`kit` (som feito em código) no resultado final, a menos que a pessoa peça.
7. **Faltou som?** Use a skill `foley` (`scripts/fetch_cc0.py`) para buscar gravações reais CC0 no Openverse (Freesound). Ouça com o Earshot e o que for aprovado copie para a pasta de sons da pessoa, guardando o link da fonte. Depois rode `catalogar.py` de novo.
8. **Juntar com o vídeo** na própria edição (HyperFrames/ffmpeg) ou substituindo a trilha: `ffmpeg -i video.mp4 -i som/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k saida.mp4`.

## Volumes de partida (ajuste ouvindo)
- Narração: 0 dB (é a referência).
- Ambiente contínuo: **-24 a -30 dB** (vento/mar/cidade); tensão de fundo: **-32 a -36 dB**.
- Efeito de ação (porta, impacto, avião): **-14 a -20 dB**; whoosh de transição: **-18 a -24 dB**; interface (pop, clique): **-20 a -26 dB**.
- Música, onde é permitida: **-30 a -34 dB** sob a voz.
- Entrada/saída de camada: 1,5–3 s (cinematográfico) ou 0,3–0,8 s (Short rápido).

## Como montar uma boa ambientação
1. Liste as cenas com início e fim (do roteiro, do `plano.json` da edição, ou da análise `rea-video`).
2. Para cada cena: **onde estamos?** (lugar → 1 camada de ambiente) e **o que acontece?** (ações visíveis → efeitos no segundo certo).
3. Troca de lugar = troca de ambiente com cruzamento suave (a camada que sai e a que entra se sobrepõem 1–2 s).
4. Deixe "respiros": nas pausas da narração o ambiente sobe um pouco sozinho (o ducking faz isso) e a pessoa se sente dentro da cena.
5. Revise: tire tudo o que não tem motivo na tela; confira que nenhum efeito cobre uma palavra importante.
6. Quando a pessoa aprovar um som para o canal (ex.: "esse é o vento das cenas de montanha"), anote no `ESTILOS/ESTILO.md` do projeto para reaproveitar.
