# Plano para vídeo animado (só narração)

Num vídeo animado não existe imagem gravada por baixo: **cada segundo da narração precisa de uma cena**. Por isso o plano deixa de ser "cortes + inserções por cima" e vira um **storyboard**, uma lista de cenas em sequência que cobre o áudio do primeiro ao último segundo, sem buracos.

## Como o vídeo é montado

- **Ilustrações**: cada cena tem uma imagem parada no estilo do ESTILO.md (as referências ficam em `ESTILOS/`). As imagens não são desenhadas pelo HyperFrames. A pessoa as gera na ferramenta de imagem dela, ou elas são geradas localmente pelo `media-use`. Por isso o plano traz, para cada cena, um **prompt de imagem** pronto para copiar.
- **Animação no HyperFrames**: dá vida à imagem parada com movimento de câmera (aproximar, afastar, deslizar), profundidade (a frente separada do fundo, quando houver recorte), luz que pisca ou oscila, partículas de poeira, fumaça, granulado, vinheta, tremor, desfoque e transições entre cenas. Não há boca mexendo nem animação de personagem quadro a quadro.
- **Som**: a narração é a base. Música ambiente e efeitos sonoros reforçam o clima (via `media-use`).

## Ritmo

Em vídeo curto para redes sociais, a cena muda a cada **3 a 6 segundos**. Mais tempo que isso, só quando a fala pede contemplação, e aí com movimento de câmera contínuo. Corte de cena junto com a frase ou com a palavra de impacto: use os tempos das palavras do `.json` para o corte cair exatamente na palavra. Os primeiros 2 segundos precisam prender a atenção: imagem forte e movimento já no primeiro quadro.

## Consistência das imagens

- Escreva uma **ficha do personagem** (aparência fixa: rosto, cabelo, roupa, idade) e repita-a em todo prompt em que ele aparece. É isso que mantém o mesmo personagem de uma cena para a outra.
- Escreva um **sufixo de estilo** fixo (traço, paleta, luz, clima) a partir das referências e repita-o em todos os prompts.
- Peça as imagens já no **formato do vídeo**. Para 9:16, peça imagens verticais (por exemplo 1080×1920 ou 768×1376). Recortar uma imagem horizontal para vertical joga fora mais da metade dela e perde resolução.
- Se uma imagem de referência servir para uma cena, reaproveite-a e diga isso no plano.
- Escreva os prompts em inglês, que a maioria das ferramentas de imagem entende melhor, e explique a cena em português na descrição.

## Cortes no áudio

Continuam valendo os passos de corte da skill: pausas, repetições e retomadas. Num áudio dramático, porém, **pausas fazem parte da narração**. Só sugira cortar silêncios claramente acidentais (respiração longa, hesitação, recomeço). Na dúvida, mantenha a pausa e use-a como respiro visual, por exemplo segurando a imagem ou escurecendo a tela.

## Formato de `TRABALHO/plano.json` (modo animado)

```json
{
  "modo": "animado",
  "audio": "BRUTO/narracao.wav",
  "transcricao": "TRABALHO/narracao.json",
  "status": "aguardando_aprovacao",
  "formato": {"largura": 1080, "altura": 1920, "fps": 30},
  "assunto": "Resumo de 1 ou 2 frases",
  "clima": "Palavras que guiam o tom visual e sonoro",
  "personagens": [
    {"nome": "Protagonista", "ficha": "middle-aged Brazilian man, short black hair, thick mustache, short-sleeve white shirt..."}
  ],
  "sufixo_estilo": "2D hand-painted cartoon illustration, dark blue palette, warm orange practical light, cinematic, vertical 9:16",
  "cortes": [
    {"id": "c1", "tipo": "pausa", "inicio": 12.35, "fim": 14.10, "motivo": "..."}
  ],
  "cenas": [
    {
      "id": "s01",
      "inicio": 0.0, "fim": 4.2,
      "inicio_txt": "00:00:00.000", "fim_txt": "00:00:04.200",
      "fala": "trecho exato da narração coberto por esta cena",
      "descricao": "O que se vê, em português",
      "imagem": {"arquivo": "TRABALHO/imagens/s01.png", "status": "gerar | referencia | pronta", "prompt": "..."},
      "animacao": "Movimento e efeitos: ex. aproximação lenta 100%→112%, luz da TV piscando, poeira flutuando",
      "texto_na_tela": "Só se a cena pedir (data, nome, número). Não é legenda.",
      "som": "Efeitos e música: ex. telefone tocando abafado, drone grave",
      "transicao": "corte seco | fade para preto | flash | desfoque"
    }
  ],
  "resumo": {"duracao_original": 144.9, "tempo_cortado": 0.0, "duracao_estimada": 144.9, "total_cenas": 30, "imagens_a_gerar": 28, "observacoes": "..."}
}
```

Confira se a primeira cena começa em 0, se cada cena começa onde a anterior termina e se a última termina no fim do áudio (depois dos cortes).

## Como mostrar para aprovação

1. Assunto, clima e duração (original → estimada), e o número de cenas.
2. A ficha do personagem e o sufixo de estilo, porque eles valem para todas as imagens e são o que a pessoa mais precisa aprovar.
3. Os cortes no áudio, se houver.
4. Uma tabela de cenas com as colunas: nº, tempo, fala (resumida), o que se vê e animação. Os prompts completos ficam no `plano.json`, para a tabela não virar uma parede de texto.
5. A pergunta: aprova, ou o que mudar? Depois da aprovação, o passo seguinte é gerar as imagens. Ofereça as opções (a pessoa também pode preferir que as cenas sejam desenhadas em código, SVG animado no HyperFrames, sem gerar imagem nenhuma): a pessoa gera na ferramenta dela, a partir de uma lista de prompts em `TRABALHO/prompts-imagens.md`, ou geramos localmente.
