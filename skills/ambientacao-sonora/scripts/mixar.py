"""Mixa narracao + camadas de ambiente + efeitos pontuais a partir de um plano JSON.

Uso:  python mixar.py plano.json
      python mixar.py plano.json --previa     (so os primeiros 30 s, para ouvir rapido)

Plano (todos os tempos em segundos; volume_db e o ganho aplicado ao arquivo):
{
  "saida": "som/mix.wav",
  "duracao": 62.0,                       # opcional: padrao = fim da narracao
  "lufs_final": -14,                     # padrao do YouTube
  "narracao": {"arquivo": "assets/narracao.wav", "inicio": 0, "volume_db": 0},
  "camadas": [                           # ambientes continuos (repetem sozinhos se forem curtos)
    {"arquivo": "...vento.wav", "inicio": 0, "fim": 18, "volume_db": -26,
     "entrada": 1.5, "saida": 2.0, "abaixa_na_voz": true, "nome": "vento no cume"}
  ],
  "efeitos": [                           # sons presos a uma acao da imagem
    {"arquivo": "...porta.wav", "em": 12.4, "volume_db": -16, "alinhar": "inicio", "nome": "porta abre"},
    {"arquivo": "...Whoosh 03.wav", "em": 20.0, "volume_db": -20, "alinhar": "pico"}
  ],
  "musica": {"arquivo": "...", "inicio": 0, "fim": 60, "volume_db": -34, "entrada": 2, "saida": 3, "abaixa_na_voz": true}
}

"alinhar": "inicio" poe o comeco do som no tempo "em" (batidas, portas, impactos);
"pico" poe o ponto mais alto do som no tempo "em" (whoosh no meio do movimento).
"abaixa_na_voz": a camada abaixa sozinha enquanto a narracao fala (ducking).
Saida: WAV 48 kHz estereo com volume final em lufs_final e pico maximo de -1,5 dB.
"""
import json, os, subprocess, sys
import numpy as np

SR = 48000


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("ffmpeg falhou:\n" + r.stderr[-3000:])
    return r


def duracao(p):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout
    return float(out.strip())


def tempo_do_pico(p):
    """Segundo em que o som e mais alto (envelope de 20 ms)."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                         capture_output=True).stdout
    x = np.abs(np.frombuffer(raw, dtype=np.float32))
    if not len(x):
        return 0.0
    win = 160
    env = np.convolve(x, np.ones(win) / win, mode="same")
    return float(np.argmax(env)) / 8000.0


def main():
    plano_path = sys.argv[1]
    previa = "--previa" in sys.argv
    base = os.path.dirname(os.path.abspath(plano_path))
    P = json.load(open(plano_path, encoding="utf-8-sig"))  # aceita arquivo salvo pelo PowerShell/Bloco de Notas
    ab = lambda p: p if os.path.isabs(p) else os.path.join(base, p)

    inputs, chains, ducked, direct = [], [], [], []
    fmt = f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo"

    nar = P.get("narracao")
    if nar:
        nfile = ab(nar["arquivo"])
        n0 = float(nar.get("inicio", 0))
        dur_total = float(P.get("duracao") or (duracao(nfile) + n0 + 0.5))
        inputs += ["-i", nfile]
        idx = len(inputs) // 2 - 1
        chains.append(f"[{idx}:a]{fmt},volume={nar.get('volume_db', 0)}dB,adelay={int(n0*1000)}:all=1,"
                      f"apad=whole_dur={dur_total},asplit=2[voz][sc]")
    else:
        dur_total = float(P["duracao"])
    if previa:
        dur_total = min(dur_total, 30.0)

    def camada(c, rotulo):
        f = ab(c["arquivo"])
        ini = float(c.get("inicio", 0)); fim = min(float(c.get("fim", dur_total)), dur_total)
        if fim <= ini:
            return None
        L = fim - ini
        fi = float(c.get("entrada", 1.5)); fo = float(c.get("saida", 2.0))
        inputs.extend(["-stream_loop", "-1", "-i", f])
        idx = sum(1 for x in inputs if x == "-i") - 1
        chains.append(f"[{idx}:a]{fmt},atrim=0:{L:.3f},asetpts=PTS-STARTPTS,"
                      f"afade=t=in:st=0:d={min(fi, L/2):.3f},afade=t=out:st={max(L-fo, 0):.3f}:d={min(fo, L/2):.3f},"
                      f"volume={c.get('volume_db', -26)}dB,adelay={int(ini*1000)}:all=1[{rotulo}]")
        return rotulo

    for i, c in enumerate(P.get("camadas", [])):
        r = camada(c, f"amb{i}")
        if r:
            (ducked if c.get("abaixa_na_voz", True) and nar else direct).append(r)
    if P.get("musica"):
        r = camada(P["musica"], "mus")
        if r:
            (ducked if P["musica"].get("abaixa_na_voz", True) and nar else direct).append(r)

    relatorio = []
    for i, e in enumerate(P.get("efeitos", [])):
        f = ab(e["arquivo"]); em = float(e["em"])
        desloc = tempo_do_pico(f) if e.get("alinhar") == "pico" else 0.0
        t0 = max(em - desloc, 0.0)
        if t0 >= dur_total:
            continue
        inputs += ["-i", f]
        idx = sum(1 for x in inputs if x == "-i") - 1
        chains.append(f"[{idx}:a]{fmt},volume={e.get('volume_db', -18)}dB,adelay={int(t0*1000)}:all=1[fx{i}]")
        direct.append(f"fx{i}")
        relatorio.append(f"  efeito {e.get('nome', os.path.basename(f))}: entra em {t0:.2f}s"
                         + (f" (pico em {em:.2f}s)" if desloc else ""))

    mix_in = []
    if nar:
        mix_in.append("[voz]")
    if ducked:
        chains.append("".join(f"[{d}]" for d in ducked) + f"amix=inputs={len(ducked)}:normalize=0:duration=longest[ambs]")
        # abaixa os ambientes ~8 dB quando a voz fala, volta suave nas pausas
        chains.append("[ambs][sc]sidechaincompress=threshold=0.03:ratio=6:attack=25:release=450:makeup=1[ambd]")
        mix_in.append("[ambd]")
    elif nar:
        chains.append("[sc]anullsink")
    mix_in += [f"[{d}]" for d in direct]

    lufs = P.get("lufs_final", -14)
    chains.append("".join(mix_in) + f"amix=inputs={len(mix_in)}:normalize=0:duration=longest,"
                  f"atrim=0:{dur_total:.3f},loudnorm=I={lufs}:TP=-1.5:LRA=11,aresample={SR}[out]")

    saida = ab(P.get("saida", "mix.wav"))
    if previa:
        saida = saida.replace(".wav", "_previa.wav")
    os.makedirs(os.path.dirname(saida) or ".", exist_ok=True)
    cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(chains),
                                                                  "-map", "[out]", "-c:a", "pcm_s16le", saida]
    run(cmd)
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", saida, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    import re
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)
    print(f"ok: {saida}")
    print(f"  duracao {dur_total:.1f}s | volume final {i[-1] if i else '?'} LUFS | pico {pk[-1] if pk else '?'} dB")
    print(f"  camadas abaixando na voz: {len(ducked)} | efeitos: {len(P.get('efeitos', []))}")
    print("\n".join(relatorio))


if __name__ == "__main__":
    main()
