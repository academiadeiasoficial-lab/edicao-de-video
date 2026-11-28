# Gabriel Storti · Edição de vídeo

Pacote de skills do Claude para editar vídeos: transcrever, cortar silêncios e erros, montar letreiros e gráficos, animar mapas, colocar sons no lugar certo e entregar o vídeo pronto. Funciona no **Mac** e no **Windows**.

## Como instalar

Copie o texto abaixo, cole no Claude (no app, na aba Code) e vá clicando em **Permitir**. Leva de 20 a 30 minutos.

```
Quero editar vídeos com você. Instale o pacote de Edição de Vídeo do curso do Gabriel Storti, que está em https://github.com/academiadeiasoficial-lab/edicao-de-video

Sou iniciante: explique cada passo em português simples, me peça permissão antes de instalar qualquer coisa e me avise antes quando eu precisar digitar senha ou clicar em alguma janela.

1. Descubra se meu computador é Mac ou Windows e use o caminho certo:
   - Mac: Homebrew (instale se faltar).
   - Windows: winget, e no PowerShell use npm.cmd e npx.cmd. Para o Python, use "py -3.12" (o comando "python" pode abrir a Microsoft Store).

2. Confira e instale só o que faltar: Node.js LTS, Python 3.12, FFmpeg e Git. No Windows, também o Visual C++ Redistributable (Microsoft.VCRedist.2015+.x64).

3. Crie os ambientes de Python, cada um na minha pasta de usuário:
   - .whisper-env: com openai-whisper e numpy. Teste transcrevendo um áudio curto.
   - .earshot-env: com torch (versão CPU), earshot[mcp] de git+https://github.com/Leonxlnx/earshot, e numpy, scipy, soundfile, pyloudnorm e matplotlib. Depois rode "earshot doctor --fetch" (baixa cerca de 1 GB, me avise que demora).
   Instale também yt-dlp, rea-video[ocr] de git+https://github.com/JuneYaooo/rea-video, e o Playwright com o navegador Chromium.

4. Instale as skills do HyperFrames: npx skills add heygen-com/hyperframes -g -a claude-code --skill '*' -y

5. Baixe o repositório do curso numa pasta temporária, me mostre a lista de skills que tem nele e copie as skills para a minha pasta de skills do Claude (.claude/skills). Se eu já tiver alguma skill com o mesmo nome, me pergunte antes de substituir. Depois siga o arquivo INSTALAR.md do repositório para os passos extras de cada skill.

6. Crie na minha Área de Trabalho a pasta "Meus vídeos" com as subpastas BRUTO, ESTILOS, TRABALHO e FINAL.

7. No fim, me diga o que foi instalado, o que já estava instalado, se algo deu erro e como eu começo a editar meu primeiro vídeo.

Se algum passo der erro, não pare: descubra a causa, tente outro caminho (o INSTALAR.md tem uma seção "Se der problema" com as soluções mais comuns) e siga com o resto. No fim, me diga o que ficou faltando, se algo ficou.
```

## Como usar

1. Coloque o vídeo gravado na pasta **BRUTO**.
2. Abra o Claude na pasta **Meus vídeos** e escreva: **edita esse vídeo**.
3. Aprove ou ajuste o plano de edição que ele mostrar.
4. O vídeo pronto aparece na pasta **FINAL**.

Não precisa saber o nome das skills: peça do seu jeito ("tira os erros do vídeo", "faz um mapa do Brasil com satélite", "coloca som nas animações") e o Claude escolhe.

## Atualizar

Cole no Claude:

```
Atualize as skills do pacote de Edição de Vídeo do curso do Gabriel Storti (https://github.com/academiadeiasoficial-lab/edicao-de-video). Me mostre o que mudou antes de substituir.
```

## O que vem no pacote

### Base
| Skill | O que faz |
|---|---|
| transcricao | Transforma a fala do vídeo em texto, com o tempo de cada frase. Roda no computador, de graça. |
| plano-de-edicao | Monta o plano: onde cortar e onde entram letreiros, gráficos e zooms. Mostra para você aprovar antes. |

### Cortes
| Skill | O que faz |
|---|---|
| cut-silences | Tira silêncios e pausas longas. |
| cut-mistakes | Tira gaguejos, frases repetidas e retomadas. |
| ffmpeg-skill | 42 ferramentas de edição: cortar, juntar, legendar, acertar volume, exportar para cada rede. |

### Montagem (HyperFrames)
| Skill | O que faz |
|---|---|
| hyperframes | Monta e renderiza o vídeo final com letreiros, gráficos e legendas. |
| hyperframes-cli | Cria o projeto, mostra a prévia e renderiza. |
| hyperframes-registry | Cerca de 450 efeitos prontos: transições, títulos, gráficos, câmera. |
| media-use | Busca ou cria música, efeitos, imagens, ícones e narração. |
| figma | Traz logos e cores do Figma para o vídeo. |
| slideshow | Apresentação de slides animada. |
| remotion-to-hyperframes | Traz vídeos feitos em outras ferramentas para o HyperFrames. |
| reverse-any-video | Recria um vídeo de referência como projeto editável. |
| style-sampling | Faz um vídeo novo imitando um estilo pronto. |
| hyperframes-video-beats | Gráficos e chamadas sincronizados com a fala em vídeo longo. |

### Estilos e animação
| Skill | O que faz |
|---|---|
| style-library | Biblioteca de estilos visuais para reaproveitar. |
| video-storytelling | Organiza o visual de vídeo longo com apresentador. |
| gsap | Guia de animação usado pelas outras skills. |
| lemo-opuscar | Curtas inteiros em 101 estilos visuais. |
| gbro-collage-info | Vídeo vertical explicativo em estilo colagem de papel. |
| cartoon-3d-short | Short de desenho 2D num cenário 3D. |
| mapcast | Mapa com imagem de satélite, país destacado, borda e bandeira. |

### Som
| Skill | O que faz |
|---|---|
| foley | Encontra os momentos que pedem som e coloca efeitos gratuitos no ponto certo. |
| sound-layer | Efeito sonoro em cada movimento da animação, com conferência de sincronia. |
| ambientacao-sonora | Som de fundo e mixagem final no volume certo para o YouTube. |
| earshot (programa) | Os "ouvidos" do Claude: confere se o som combina e está no tempo. |

### Apoio
| Skill | O que faz |
|---|---|
| rea-video | Destrincha como um vídeo de referência foi feito, cena por cena. Precisa de chave de API de visão. |
| baixar-videos | Baixa vídeo ou áudio do YouTube, Instagram e TikTok, com os créditos. |
| humanizador | Tira a "cara de IA" de textos em português. |
| humanizer | Tira a "cara de IA" de textos em inglês. |
| video-use (opcional) | Edita conversando. Precisa de chave da ElevenLabs. |

## Créditos e licenças

As skills da pasta `skills/` deste repositório são deste curso, menos estas, que mantêm a licença e o crédito originais dentro da própria pasta:
- **sound-layer**: opus-sound-layer, de Bodila51 (MIT).
- **cartoon-3d-short**: Claude Animated Shorts, de Mr omi (MIT).

As demais são instaladas direto dos repositórios dos autores (veja `INSTALAR.md`): HeyGen (HyperFrames, Apache-2.0), Nate Herk (Herk Edit Kit, MIT), 21prnv (mapcast, MIT), pyang5166 (gbro-collage-info, MIT), kajisho5 (ffmpeg-skill, MIT), JuneYaooo (rea-video, Apache-2.0), blader (humanizer, MIT), profdorly (humanizador, MIT), LemoLab (lemo-opuscar), ekcheungAI (foley, MIT), Leonxlnx (earshot, MIT) e Browser Use (video-use, MIT).
