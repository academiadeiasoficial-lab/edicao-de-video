"""Transcreve um vídeo da pasta BRUTO/ com o Whisper local, em português.

Uso (rodar a partir da pasta do projeto, com o Python do Whisper):
    ~/.whisper-env/bin/python ~/.claude/skills/transcricao/scripts/transcrever.py [VIDEO] [--modelo turbo]

Sem VIDEO, usa o vídeo mais recente de BRUTO/.
Gera em TRABALHO/:
    <nome>.transcricao.txt  texto com o tempo de cada frase (para ler)
    <nome>.srt              legenda padrão (serve para YouTube e editores)
    <nome>.json             frases e palavras com tempos exatos (para o plano-de-edicao)
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

EXTENSOES = {".mp4", ".mov", ".mkv", ".m4v", ".webm", ".avi", ".mp3", ".wav", ".m4a"}

# O Whisper chama o ffmpeg pelo nome; no Mac, garante que o do Homebrew seja encontrado.
if sys.platform == "darwin":
    os.environ["PATH"] = "/opt/homebrew/bin" + os.pathsep + os.environ.get("PATH", "")


def tempo(segundos: float, separador: str = ".") -> str:
    h, resto = divmod(segundos, 3600)
    m, s = divmod(resto, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", separador)


def pasta(nome: str) -> Path:
    """Acha a pasta ignorando maiúsculas (BRUTO, bruto, Bruto...)."""
    for p in Path(".").iterdir():
        if p.is_dir() and p.name.strip().lower() == nome.lower():
            return p
    return Path(nome)


def escolher_video(argumento: str | None) -> Path:
    if argumento:
        caminho = Path(argumento)
        if not caminho.exists():
            caminho = pasta("BRUTO") / argumento
        if not caminho.exists():
            sys.exit(f"Não encontrei o vídeo: {argumento}")
        return caminho
    videos = [p for p in pasta("BRUTO").glob("*") if p.suffix.lower() in EXTENSOES]
    if not videos:
        sys.exit("A pasta BRUTO/ está vazia. Coloque o vídeo lá e rode de novo.")
    return max(videos, key=lambda p: p.stat().st_mtime)


def extrair_audio(video: Path, destino: Path) -> None:
    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-y", "-i", str(video),
         "-vn", "-ac", "1", "-ar", "16000", str(destino)],
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("video", nargs="?")
    parser.add_argument("--modelo", default="turbo",
                        help="tiny, base, small, medium, turbo (padrão) ou large")
    args = parser.parse_args()

    video = escolher_video(args.video)
    trabalho = pasta("TRABALHO")
    trabalho.mkdir(exist_ok=True)
    nome = video.stem
    audio = trabalho / f"{nome}.audio.wav"

    print(f"Vídeo: {video}")
    print("Extraindo o áudio...")
    extrair_audio(video, audio)

    import whisper  # importado aqui para a mensagem acima aparecer logo

    print(f"Carregando o modelo '{args.modelo}' (na primeira vez ele é baixado)...")
    modelo = whisper.load_model(args.modelo)
    print("Transcrevendo (pode levar alguns minutos)...")
    resultado = modelo.transcribe(
        str(audio), language="pt", word_timestamps=True, fp16=False, verbose=False
    )

    frases = []
    for seg in resultado["segments"]:
        frases.append({
            "id": seg["id"],
            "inicio": round(seg["start"], 3),
            "fim": round(seg["end"], 3),
            "texto": seg["text"].strip(),
            "palavras": [
                {"inicio": round(w["start"], 3), "fim": round(w["end"], 3), "palavra": w["word"].strip()}
                for w in seg.get("words", [])
            ],
        })

    duracao = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
        capture_output=True, text=True,
    ).stdout.strip() or 0)

    base = trabalho / nome
    with open(f"{base}.json", "w", encoding="utf-8") as f:
        json.dump({"video": str(video), "duracao": duracao, "modelo": args.modelo,
                   "frases": frases}, f, ensure_ascii=False, indent=2)

    with open(f"{base}.transcricao.txt", "w", encoding="utf-8") as f:
        for fr in frases:
            f.write(f"[{tempo(fr['inicio'])} → {tempo(fr['fim'])}] {fr['texto']}\n")

    with open(f"{base}.srt", "w", encoding="utf-8") as f:
        for i, fr in enumerate(frases, 1):
            f.write(f"{i}\n{tempo(fr['inicio'], ',')} --> {tempo(fr['fim'], ',')}\n{fr['texto']}\n\n")

    audio.unlink(missing_ok=True)
    print(f"Pronto: {len(frases)} frases.")
    for sufixo in (".transcricao.txt", ".srt", ".json"):
        print(f"  {base}{sufixo}")


if __name__ == "__main__":
    main()
