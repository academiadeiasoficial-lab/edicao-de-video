"""Acha candidatos a corte na transcrição: pausas longas, palavras repetidas e retomadas.

Uso:
    ~/.whisper-env/bin/python ~/.claude/skills/plano-de-edicao/scripts/achar_cortes.py TRABALHO/<nome>.json [--pausa 0.8]

Imprime um JSON com os candidatos. É só um ponto de partida: quem decide o que
entra no plano é a leitura do conteúdo, não este script.
"""

import argparse
import json
import re
from difflib import SequenceMatcher


def normalizar(texto: str) -> str:
    return re.sub(r"[^\w\s]", "", texto.lower()).strip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("transcricao")
    parser.add_argument("--pausa", type=float, default=0.8,
                        help="silêncio mínimo, em segundos, para virar candidato a corte")
    args = parser.parse_args()

    with open(args.transcricao, encoding="utf-8") as f:
        dados = json.load(f)
    frases = dados["frases"]
    palavras = [p for fr in frases for p in fr["palavras"]]

    pausas = []
    # Silêncio no começo do vídeo, antes da primeira palavra
    if palavras and palavras[0]["inicio"] >= args.pausa:
        pausas.append({"inicio": 0.0, "fim": palavras[0]["inicio"],
                       "duracao": round(palavras[0]["inicio"], 2), "antes": "(início)",
                       "depois": palavras[0]["palavra"]})
    for a, b in zip(palavras, palavras[1:]):
        silencio = b["inicio"] - a["fim"]
        if silencio >= args.pausa:
            pausas.append({"inicio": a["fim"], "fim": b["inicio"], "duracao": round(silencio, 2),
                           "antes": a["palavra"], "depois": b["palavra"]})
    # Silêncio no fim, depois da última palavra
    if palavras and dados.get("duracao", 0) - palavras[-1]["fim"] >= args.pausa:
        pausas.append({"inicio": palavras[-1]["fim"], "fim": dados["duracao"],
                       "duracao": round(dados["duracao"] - palavras[-1]["fim"], 2),
                       "antes": palavras[-1]["palavra"], "depois": "(fim)"})

    # Mesma palavra dita duas vezes seguidas ("o o", "então então")
    repeticoes = []
    for a, b in zip(palavras, palavras[1:]):
        if normalizar(a["palavra"]) and normalizar(a["palavra"]) == normalizar(b["palavra"]):
            repeticoes.append({"inicio": a["inicio"], "fim": b["inicio"], "palavra": a["palavra"]})

    # Frase recomeçada: começa igual à anterior ou é muito parecida com ela.
    # Normalmente a última tentativa é a boa, então a sugestão é cortar a anterior.
    retomadas = []
    for anterior, atual in zip(frases, frases[1:]):
        t1, t2 = normalizar(anterior["texto"]), normalizar(atual["texto"])
        if not t1 or not t2:
            continue
        inicio_igual = t1.split()[:3] == t2.split()[:3] and len(t1.split()) >= 3
        parecida = SequenceMatcher(None, t1, t2).ratio() >= 0.6
        if inicio_igual or parecida:
            # O tempo da primeira palavra é mais preciso que o início do segmento
            de = anterior["palavras"][0]["inicio"] if anterior["palavras"] else anterior["inicio"]
            ate = atual["palavras"][0]["inicio"] if atual["palavras"] else atual["inicio"]
            retomadas.append({"cortar_inicio": de, "cortar_fim": ate,
                              "tentativa_descartada": anterior["texto"], "tentativa_mantida": atual["texto"]})

    print(json.dumps({"duracao": dados.get("duracao"), "pausas": pausas,
                      "repeticoes": repeticoes, "retomadas": retomadas},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
