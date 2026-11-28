"""Cataloga as pastas de efeitos sonoros do usuario (sem baixar nada, sem sintetizar).

As pastas ficam em acervos.json, ao lado deste script, no formato
      {"nome-do-acervo": "caminho/da/pasta/de/sons", ...}
Uso:  python catalogar.py --pasta meu-acervo "<caminho>"  -> registra uma pasta em acervos.json
      python catalogar.py            -> grava acervo.json ao lado deste script
      python catalogar.py --buscar vento mar   -> lista os sons com essas palavras

Para cada arquivo: caminho, canal, duracao, canais de audio, volume medio (LUFS),
pico, se e longo o bastante para virar camada de ambiente (loop) e etiquetas tiradas
do nome do arquivo e da pasta (vento, mar, fogo, cidade, multidao, porta...).
"""
import json, os, re, subprocess, sys

CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "acervos.json")


def carregar_acervos():
    if os.path.exists(CONFIG):
        return json.load(open(CONFIG, encoding="utf-8"))
    return {}


ACERVOS = carregar_acervos()
EXT = (".wav", ".mp3", ".ogg", ".flac", ".m4a", ".aif", ".aiff")
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "acervo.json")

# etiqueta -> palavras (pt/en) que aparecem em nomes de arquivo
ETIQUETAS = {
    "vento": ["wind", "vento", "breeze", "gust", "blizzard", "storm wind"],
    "chuva": ["rain", "chuva", "drizzle", "thunder", "trovao", "storm"],
    "mar": ["sea", "ocean", "wave", "mar", "onda", "surf", "beach", "underwater", "submarin"],
    "agua": ["water", "agua", "drip", "river", "stream", "splash", "bubble"],
    "fogo": ["fire", "fogo", "flame", "burn", "crackl", "chamas"],
    "cidade": ["city", "cidade", "traffic", "street", "rua", "urban", "car horn", "siren"],
    "multidao": ["crowd", "multid", "people", "pessoas", "applause", "cheer", "walla", "scream", "grito"],
    "natureza": ["forest", "floresta", "jungle", "nature", "night", "crickets", "insect"],
    "passaros": ["bird", "passar", "crow", "corvo", "seagull", "gaivota", "owl"],
    "sala": ["room tone", "roomtone", "interior", "office", "hum", "ac unit"],
    "maquina": ["machine", "maquina", "engine", "motor", "generator", "factory", "industrial", "metal", "creak", "rangido"],
    "transporte": ["train", "trem", "plane", "aviao", "airplane", "aero", "helicopter", "ship", "navio", "car", "bonde", "tram", "bell"],
    "guerra": ["bomb", "bomba", "explos", "gun", "tiro", "war", "guerra", "siren", "geiger", "radiation"],
    "porta": ["door", "porta", "gate", "lock", "key", "knock"],
    "passos": ["footstep", "passo", "walk", "step", "running"],
    "tensao": ["tension", "tensao", "suspense", "horror", "drone", "dark", "riser", "heartbeat", "coracao", "eerie"],
    "transicao": ["whoosh", "woosh", "swoosh", "swipe", "swish", "transition", "riser"],
    "impacto": ["impact", "hit", "boom", "slam", "punch", "thud", "stinger"],
    "interface": ["click", "pop", "notification", "ding", "bell", "beep", "chat", "correct", "scroll", "typing", "keyboard"],
    "papel": ["paper", "papel", "page", "book", "scribble", "pencil"],
    "musica": ["music", "musica", "trilha", "song", "piano", "theme", "fundo musical"],
}


def ffprobe_dur(p):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=channels",
                              "-of", "json", p], capture_output=True, text=True, timeout=60).stdout
        d = json.loads(out)
        dur = float(d["format"]["duration"])
        ch = max((s.get("channels", 0) for s in d.get("streams", [])), default=0)
        return dur, ch
    except Exception:
        return None, None


def loudness(p):
    """LUFS integrado e pico (dB) via ebur128; rapido o bastante para efeitos curtos."""
    try:
        r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", p, "-t", "120", "-af", "ebur128=peak=true",
                            "-f", "null", "-"], capture_output=True, text=True, timeout=180).stderr
        i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
        pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)
        return (float(i[-1]) if i else None), (float(pk[-1]) if pk else None)
    except Exception:
        return None, None


# palavras que confundem quando aparecem dentro de outra ("crow" em "crowds", "chat" em "chatter", "car" em "card")
_INTEIRAS = {"crow", "chat", "car", "bell", "hit", "pop", "key", "dark", "sea", "war", "gun", "ship", "hum", "owl",
             "rua", "mar", "fogo", "passo", "page", "book", "lock", "step", "song", "theme", "night", "boom", "slam"}


def _padrao(p):
    return re.compile(r"\b" + re.escape(p) + (r"(s|es)?\b" if p in _INTEIRAS else ""))


_PADROES = {e: [_padrao(p) for p in ps] for e, ps in ETIQUETAS.items()}


def etiquetas(caminho):
    t = re.sub(r"([a-z])([A-Z])", r"\1 \2", caminho)  # CamelCase -> palavras separadas
    t = re.sub(r"[_\-\\/.,()]+", " ", t).lower()
    return sorted(e for e, ps in _PADROES.items() if any(p.search(t) for p in ps))


def catalogar():
    antigo = {}
    if os.path.exists(SAIDA):
        for it in json.load(open(SAIDA, encoding="utf-8"))["sons"]:
            antigo[it["caminho"]] = it
    sons = []
    for canal, raiz in ACERVOS.items():
        if not os.path.isdir(raiz):
            continue
        for dp, dns, fns in os.walk(raiz):
            dns[:] = [d for d in dns if d != "__MACOSX"]
            for f in fns:
                if f.startswith("._") or not f.lower().endswith(EXT):
                    continue
                p = os.path.join(dp, f)
                st = os.stat(p)
                old = antigo.get(p)
                if old and old.get("tamanho") == st.st_size:
                    old["etiquetas"] = etiquetas(os.path.relpath(p, raiz))
                    sons.append(old); continue
                dur, ch = ffprobe_dur(p)
                lufs, pico = loudness(p) if dur else (None, None)
                sons.append({
                    "caminho": p, "canal": canal, "arquivo": f,
                    "pasta": os.path.relpath(dp, raiz), "tamanho": st.st_size,
                    "duracao": round(dur, 2) if dur else None, "canais": ch,
                    "lufs": lufs, "pico_db": pico,
                    "serve_de_ambiente": bool(dur and dur >= 8),
                    "etiquetas": etiquetas(os.path.relpath(p, raiz)),
                })
                print(f"  {canal:13s} {dur or 0:7.1f}s  {f}", flush=True)
    json.dump({"acervos": ACERVOS, "sons": sons}, open(SAIDA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(sons)} sons catalogados em {SAIDA}")


def buscar(palavras):
    if not os.path.exists(SAIDA):
        catalogar()
    sons = json.load(open(SAIDA, encoding="utf-8"))["sons"]
    ps = [w.lower() for w in palavras]
    achados = [s for s in sons if all(w in s["etiquetas"] or w in s["caminho"].lower() for w in ps)]
    achados.sort(key=lambda s: (-(s["duracao"] or 0)))
    for s in achados[:60]:
        amb = "AMBIENTE" if s["serve_de_ambiente"] else "efeito  "
        print(f"{amb} {s['duracao'] or 0:6.1f}s {str(s['lufs']):>6} LUFS  [{','.join(s['etiquetas'])}]  {s['caminho']}")
    print(f"{len(achados)} encontrados")


def registrar(nome, pasta):
    acervos = carregar_acervos()
    acervos[nome] = os.path.abspath(os.path.expanduser(pasta))
    json.dump(acervos, open(CONFIG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Acervo '{nome}' registrado: {acervos[nome]}")


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[1] == "--pasta":
        registrar(sys.argv[2], sys.argv[3])
    elif not ACERVOS:
        print("Nenhuma pasta de sons registrada. Use: python catalogar.py --pasta <nome> <caminho>")
    elif len(sys.argv) > 2 and sys.argv[1] == "--buscar":
        buscar(sys.argv[2:])
    else:
        catalogar()
