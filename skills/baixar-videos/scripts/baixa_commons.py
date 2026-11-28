"""Baixa arquivos do Wikimedia Commons para YOUTUBE/MATERIAL e escreve os créditos.
uso: python baixa_commons.py lista.txt   (cada linha: "nome local | File:Título no Commons")"""
import html, json, os, re, sys, time, urllib.parse, urllib.request

UA = {"User-Agent": "VideoCourseBot/1.0 (video research)"}
DEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "YOUTUBE", "MATERIAL")
CRED = os.path.join(DEST, "..", "CREDITOS DO MATERIAL.txt")

def pega(u, binario=False):
    for k in range(6):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()
            return r if binario else json.loads(r)
        except Exception as e:
            print("  tentando de novo:", str(e)[:60]); time.sleep(30 * (k + 1))
    raise RuntimeError(u)

def limpa(s): return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()

os.makedirs(DEST, exist_ok=True)
cred = open(CRED, "a", encoding="utf-8")
for linha in open(sys.argv[1], encoding="utf-8"):
    if "|" not in linha: continue
    nome, titulo = [x.strip() for x in linha.split("|", 1)]
    q = urllib.parse.urlencode(dict(action="query", titles=titulo, prop="imageinfo", iiprop="url|extmetadata|mime",
                                    iiurlwidth=1920, format="json", formatversion=2))
    pg = pega("https://commons.wikimedia.org/w/api.php?" + q)["query"]["pages"][0]
    if "imageinfo" not in pg: print("NÃO ACHEI", titulo); continue
    ii = pg["imageinfo"][0]; m = ii["extmetadata"]
    video = ii["mime"].startswith("video")
    url = ii["url"] if video or not ii.get("thumburl") else ii["thumburl"]
    url = url.split("?")[0]  # o link com "utm_..." cai no limite de pedidos mais rápido
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower() or ".jpg"
    alvo = os.path.join(DEST, nome + ext)
    if os.path.exists(alvo) and os.path.getsize(alvo) > 0: print("já tinha", nome); continue
    dados = pega(url, True)  # só cria o arquivo depois de baixar (nada de arquivo vazio se falhar)
    open(alvo, "wb").write(dados); time.sleep(20)
    lic = limpa(m.get("LicenseShortName", {}).get("value"))
    autor = limpa(m.get("Artist", {}).get("value"))[:120]
    pagina = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(titulo.replace(" ", "_"))
    cred.write(f"{nome}{ext}\n  \"{titulo[5:]}\", {autor}, {lic}, via Wikimedia Commons\n  {pagina}\n\n")
    print("ok", nome + ext, lic, os.path.getsize(alvo) // 1024, "KB")
cred.close()
