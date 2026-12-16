"""Template do modelo Joel (texto puro, Montserrat, fundo branco / grafite / carmim).
Copiar pra <peça>/_scripts/build.py, trocar a lista SLIDES e rodar: python build.py
Gera instagram/slide-XX.html. Render: ver render.sh ao lado (ou o comando no modelo.md).

Cada slide = (fundo, [blocos])
  fundo: "w" branco #FFFFFF | "d" grafite #111111 | "r" carmim #A91C20
  blocos (na ordem em que aparecem, alinhados à esquerda, centralizados na vertical):
    ("hero",  "texto")          capa: título gigante (112 px, 800)
    ("sub",   "texto")          capa: subtítulo grande (81 px, 700)
    ("cue",   "Arrasta pro lado →")  capa: chamada pequena
    ("lead",  "texto")          linha de setup pequena (42 px, 500, cinza)
    ("punch", "texto")          a frase forte (65 px, 800). ("punch", "texto", 72) muda o tamanho
    ("body",  "texto")          explicação/consequência (42 px, 500, cinza)
    ("one",   "texto")          slide de uma linha só (84 px, 800)
    ("caps",  "TEXTO")          negação seca em caixa alta (84 px, 800)
    ("years", [("1990","Plano Collor e o confisco"), ...])   linha do tempo
    ("news",  {"brand":"g1","bar":"#C4170C","fg":"#fff","sec":"ECONOMIA","title":"...","date":"19/11/2026 11h38","serif":False})
  Texto: <br> quebra linha na mão; **trecho** = negrito (800).
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instagram"
OUT.mkdir(exist_ok=True)

def bk(n, prob, titulo, autor, bg):
    return (bg, [("punch", prob, 62), ("book", {"img": f"../_scripts/capas/capa-{n:02d}.png", "t": titulo, "a": autor})])

SLIDES = [
    ("w", [("hero", "06 problemas<br>x 06 livros"), ("cue", "Arrasta pro lado →")]),
    bk(2, "1. Muito faturamento<br>e pouco lucro", "Lucro Primeiro", "Mike Michalowicz", "w"),
    bk(3, "2. Sua equipe<br>só “obedece”<br>e ninguém compra<br>sua visão", "O Líder 360º", "John C. Maxwell", "w"),
    bk(4, "3. Sempre te<br>“falta tempo”", "Mais Esperto<br>que o Diabo", "Napoleon Hill", "w"),
    bk(5, "4. Você pensa certo<br>1 dia e se perde<br>nos outros 6", "Atitude Mental<br>Positiva", "Hill & Stone", "w"),
    bk(6, "5. Comunicação<br>travada", "Como Falar<br>Corretamente<br>e Sem Inibições", "Reinaldo Polito", "w"),
    bk(7, "6. Você reclama que<br>o cenário é difícil", "Receita<br>Previsível", "Aaron Ross &<br>Marylou Tyler", "w"),
    ("d", [("lead", "Livro abre a cabeça."),
           ("punch", "Mas nenhum desses seis<br>entra na sua empresa<br>e arruma por você.", 64),
           ("body", "Não senta com o seu financeiro,<br>com o seu time, com o seu comercial.")]),
    ("r", [("lead", "Livro te dá a ideia."), ("punch", "Quem coloca<br>em prática<br>na sua empresa<br>é você.", 84)]),
    ("w", [("lead", "Eu tenho um treinamento<br>pra donos de empresa<br>onde ensino gestão:"),
           ("punch", "lucro, crescimento<br>e cultura,<br>nessa ordem.", 72),
           ("body", "**Comenta PRÁTICA**<br>**que eu te mando o link.**")]),
]

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Roboto+Slab:wght@700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;font-family:'Montserrat',sans-serif;
   display:flex;flex-direction:column;justify-content:center;padding:0 100px}
.w{background:#FFFFFF;color:#3C3C3C;--soft:#5E5E5E;--hand:#A4A4A4}
.d{background:#111111;color:#FFFFFF;--soft:#CFCFCF;--hand:#7C7C7C}
.r{background:#A91C20;color:#FFFFFF;--soft:#F2D9D9;--hand:#E08E91}
.hero{font-weight:800;font-size:112px;line-height:1.25;letter-spacing:-0.01em}
.sub{font-weight:700;font-size:81px;line-height:1.19;margin-top:30px}
.cue{font-weight:500;font-size:42px;color:var(--soft);margin-top:44px}
.lead{font-weight:500;font-size:42px;line-height:1.35;color:var(--soft)}
.punch{font-weight:800;line-height:1.18;letter-spacing:-0.005em}
.body{font-weight:500;font-size:42px;line-height:1.35;color:var(--soft)}
.one,.caps{font-weight:800;font-size:84px;line-height:1.12}
.body b,.lead b{font-weight:700;color:inherit}
.w .body b{color:#3C3C3C}
.lead+.punch{margin-top:36px}
.punch+.punch{margin-top:40px}
.punch+.body,.one+.body,.caps+.punch{margin-top:44px}
.one+.body{margin-top:28px;font-size:36px}
.caps+.punch{margin-top:16px}
.lead+.years{margin-top:44px}
.years{display:flex;flex-direction:column;gap:30px}
.years div{display:flex;align-items:baseline;gap:22px}
.years b{font-weight:800;font-size:62px;letter-spacing:-0.01em;min-width:150px}
.years span{font-weight:500;font-size:37px}
.punch+.news{margin-top:44px}
.news{background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 10px 40px rgba(0,0,0,.35)}
.news .bar{display:flex;align-items:center;gap:24px;padding:22px 32px;font-weight:800;font-size:44px;border-bottom:2px solid #E5E5E5}
.news .sec{font-weight:500;font-size:40px;letter-spacing:.02em}
.news .t{padding:30px 32px 10px;color:#151515;font-weight:700;font-size:54px;line-height:1.2}
.news .t.serif{font-family:'Roboto Slab',Georgia,serif}
.news .dt{padding:0 32px 30px;color:#6B6B6B;font-size:24px;font-weight:500}
.punch+.book{margin-top:64px}
.book{display:flex;align-items:flex-end;gap:52px}
.book img{height:560px;display:block;box-shadow:0 18px 40px rgba(0,0,0,.28),0 0 0 1px rgba(0,0,0,.06)}
.d .book img{box-shadow:0 18px 50px rgba(0,0,0,.7)}
.book .bt{font-weight:500;font-size:38px;line-height:1.3;color:var(--soft)}
.book .ba{font-weight:800;font-size:38px;line-height:1.3;margin-top:14px}
.hd{position:absolute;left:100px;bottom:72px;font-weight:600;font-size:25px;color:var(--hand)}
"""


def md(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)


def block(b):
    kind = b[0]
    if kind == "years":
        rows = "".join(f"<div><b>{y}</b><span>{md(t)}</span></div>" for y, t in b[1])
        return f'<div class="years">{rows}</div>'
    if kind == "news":
        n = b[1]
        sec = f'<span class="sec">{n["sec"]}</span>' if n.get("sec") else ""
        return (f'<div class="news"><div class="bar" style="background:{n["bar"]};color:{n["fg"]}">'
                f'{n["brand"]}{sec}</div><div class="t{" serif" if n.get("serif") else ""}">{n["title"]}</div>'
                f'<div class="dt">{n["date"]}</div></div>')
    if kind == "book":
        n = b[1]
        return (f'<div class="book"><img src="{n["img"]}"><div><div class="bt">{n["t"]}</div>'
                f'<div class="ba">{n["a"]}</div></div></div>')
    style = f' style="font-size:{b[2]}px"' if len(b) > 2 else ""
    if kind == "punch" and len(b) == 2:
        style = ' style="font-size:65px"'
    return f'<div class="{kind}"{style}>{md(b[1])}</div>'


for i, (bg, blocks) in enumerate(SLIDES, 1):
    inner = "\n    ".join(block(b) for b in blocks)
    html = f"""<!doctype html><html lang="pt-br"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="s {bg}">
    {inner}
  <div class="hd">@helio.tatsuo</div>
</div></body></html>"""
    (OUT / f"slide-{i:02d}.html").write_text(html, encoding="utf-8")
print("ok", len(SLIDES))
