---
name: plano-de-edicao
description: Monta o plano de edição de um vídeo do YouTube a partir da transcrição em TRABALHO/ e do guia ESTILOS/ESTILO.md. Entende o assunto, sugere cortes (pausas longas, repetições, retomadas) e marca onde entram letreiros, gráficos, listas e zooms, com início, fim e descrição. Salva em TRABALHO/plano.json e mostra o plano para aprovação antes de qualquer edição. Use sempre que a pessoa pedir para planejar, roteirizar a edição, "ver onde cortar", sugerir cortes ou efeitos, ou começar a editar um vídeo, mesmo que ela não diga "plano". Também serve para vídeos animados feitos só a partir de uma narração, sem gravação de câmera: nesse caso o plano vira uma lista de cenas que cobre o áudio inteiro.
---

# Plano de edição

Transforma a transcrição num plano concreto e revisável. O plano é uma **proposta**: nada é cortado, renderizado ou criado (nenhuma composição HyperFrames, nenhum arquivo em `FINAL/`) até a pessoa aprovar. Isso importa porque cortar e animar dá trabalho, e um corte errado pode tirar o sentido de uma fala. A pessoa conhece o próprio vídeo melhor do que qualquer análise.

## 1. Reunir o material

- **Transcrição**: procure `TRABALHO/<nome>.json`. Se não existir, rode antes a skill `transcricao`. Se houver mais de uma, pergunte qual vídeo planejar.
- **Estilo**: leia `ESTILOS/ESTILO.md` (e olhe as imagens de referência da pasta, se houver). Cada canal e cada projeto tem um estilo diferente: não reaproveite o estilo de outro projeto sem a pessoa pedir. Se o ESTILO.md não existir, pergunte à pessoa como ela quer este vídeo (tom, letreiros ou não, legendas, formato 9:16 ou 16:9) e, com as respostas, preencha uma cópia de `~/.claude/skills/plano-de-edicao/assets/ESTILO-modelo.md` em `ESTILOS/ESTILO.md`. Dá para seguir com escolhas neutras e anotar no plano que o estilo ainda não foi preenchido. Quando o ESTILO.md tiver regras (limite de pausa, frequência de zoom, cores), elas valem mais do que os padrões desta skill.

## Pastas do projeto

Esta skill vale para qualquer projeto (cada vídeo tem a sua pasta). `BRUTO/`, `TRABALHO/`, `FINAL/` e `ESTILOS/` são os nomes padrão, mas aceite variações de maiúsculas ou de nome (`bruto/`, `Bruto/`, `estilo/`...). Se o material bruto estiver solto na pasta, sem subpastas, pergunte à pessoa se pode criar `BRUTO/`, `TRABALHO/` e `FINAL/` e organizar os arquivos nelas.

**Vídeo animado?** Se em `BRUTO/` só houver áudio, ou se o ESTILO.md ou a pessoa disser que o vídeo é animado, leia `references/animado.md` antes de seguir. Os passos 2, 3 e 6 continuam valendo, mas os passos 4 e 5 mudam.

## 2. Entender o vídeo

Leia a transcrição inteira antes de sugerir qualquer coisa. Identifique o assunto, o objetivo do vídeo, as partes principais (abertura, blocos, fechamento) e os momentos fortes: números, comparações, enumerações, frases de impacto, piadas. As sugestões precisam servir ao conteúdo. Um zoom numa frase qualquer só atrapalha.

## 3. Achar os cortes

Rode o detector para ter os candidatos com tempo exato:

Mac:
```bash
~/.whisper-env/bin/python ~/.claude/skills/plano-de-edicao/scripts/achar_cortes.py TRABALHO/<nome>.json --pausa 0.8
```

Windows (PowerShell):
```powershell
& "$env:USERPROFILE\.whisper-env\Scripts\python.exe" "$env:USERPROFILE\.claude\skills\plano-de-edicao\scripts\achar_cortes.py" TRABALHO\<nome>.json --pausa 0.8
```

Use o limite de pausa do ESTILO.md quando houver. Depois, julgue cada candidato:

- **pausa**: corte o silêncio, mas deixe uma pequena respiração (cerca de 0,15 s de cada lado, ou o que o ESTILO.md pedir) para a fala não ficar "picotada". Pausas dramáticas intencionais ficam.
- **repeticao**: a mesma palavra dita duas vezes seguidas ("o o", "então então"). Corte a primeira.
- **retomada**: a pessoa errou e recomeçou a frase. Mantenha a última tentativa e corte a anterior inteira. Confira na transcrição se é mesmo uma retomada e não uma repetição proposital, como numa ênfase ou num bordão.
- Procure também, lendo o texto, o que o script não pega: vícios de linguagem (se o ESTILO.md pedir para cortar) e trechos fora do assunto.

## 4. Planejar as inserções

Para cada inserção, defina início e fim alinhados à fala (use os tempos das palavras no .json) e uma descrição que dê para executar depois sem precisar reler o vídeo.

- **letreiro**: nomes, termos-chave, frases para destacar. Descreva o texto exato.
- **grafico**: quando há números ou comparação. Descreva tipo, dados e rótulos.
- **lista**: quando a pessoa enumera ("três motivos", "primeiro… segundo…"). Coloque os itens e o momento em que cada um aparece.
- **zoom**: ênfase, piada, frase de impacto. Indique intensidade e se entra rápido ou devagar.

Espaçe as inserções, para que não haja duas competindo no mesmo instante, e respeite as frequências do ESTILO.md.

Lembre que os tempos do plano são do **vídeo bruto**. Quando o plano for executado, os cortes mudam a posição de tudo que vem depois, e quem fizer a edição precisa recalcular.

## 5. Salvar `TRABALHO/plano.json`

Use este formato. Os tempos vão em segundos (número) e no formato legível (texto):

```json
{
  "video": "BRUTO/meu-video.mp4",
  "transcricao": "TRABALHO/meu-video.json",
  "status": "aguardando_aprovacao",
  "assunto": "Resumo de 1 ou 2 frases sobre o que o vídeo trata",
  "estrutura": [
    {"parte": "Abertura", "inicio": 0.0, "fim": 18.4}
  ],
  "cortes": [
    {
      "id": "c1",
      "tipo": "pausa | repeticao | retomada | vicio | fora_do_assunto",
      "inicio": 12.35, "fim": 14.10,
      "inicio_txt": "00:00:12.350", "fim_txt": "00:00:14.100",
      "motivo": "Silêncio de 1,75 s entre 'vídeo' e 'hoje'",
      "trecho": "texto que será removido, se houver"
    }
  ],
  "insercoes": [
    {
      "id": "i1",
      "tipo": "letreiro | grafico | lista | zoom",
      "inicio": 20.0, "fim": 24.5,
      "inicio_txt": "00:00:20.000", "fim_txt": "00:00:24.500",
      "descricao": "Letreiro no terço inferior: 'Whisper — transcrição gratuita'",
      "fala_no_momento": "o Whisper transcreve de graça"
    }
  ],
  "resumo": {
    "duracao_original": 312.4,
    "tempo_cortado": 41.2,
    "duracao_estimada": 271.2,
    "observacoes": "Notas para a pessoa, por exemplo: ESTILO.md ainda não preenchido"
  }
}
```

## 6. Mostrar o plano e pedir aprovação

Depois de salvar o arquivo, **sempre** mostre o plano no chat de forma legível e pare para esperar a resposta. Não comece a editar na mesma mensagem.

1. Uma frase sobre o assunto e a duração: original → estimada.
2. Uma tabela de **cortes** com as colunas: nº, início, fim, tipo e o que sai.
3. Uma tabela de **inserções** com as colunas: nº, início, fim, tipo e descrição.
4. Uma pergunta clara: aprovar tudo, ou ajustar itens específicos (por exemplo, "tira o c3, muda o i2 para 00:45").

Quando a pessoa pedir mudanças, atualize o `plano.json`, mostre de novo só o que mudou e pergunte outra vez. Só quando ela aprovar, mude `"status"` para `"aprovado"` e conte quais são os próximos passos possíveis: aplicar os cortes com FFmpeg e criar as inserções com HyperFrames.
