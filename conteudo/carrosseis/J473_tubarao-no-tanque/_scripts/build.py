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

SLIDES = [
    ("w", [("hero", "Coloca um<br>tubarão na<br>sua empresa.", 104), ("sub", "Antes que o mercado<br>coloque um pra você.", 62), ("cue", "Arrasta pro lado →")]),
    ("d", [("lead", "Tem uma história antiga<br>dos pescadores do Japão."), ("punch", "O japonês só paga<br>caro por peixe fresco."),
           ("body", "E os barcos iam cada vez mais longe.<br>O peixe chegava sem valor.")]),
    ("w", [("lead", "Aí colocaram tanques<br>de água nos barcos."), ("punch", "Água limpa,<br>espaço de sobra,<br>nenhum perigo."),
           ("body", "O peixe chegava vivo.<br>Mas mole, sem gosto, sem preço.")]),
    ("w", [("lead", "O problema nunca foi a viagem."), ("punch", "Foi o peixe<br>ficar parado.", 84)]),
    ("d", [("lead", "Até que um pescador fez<br>o que parecia loucura:"), ("punch", "jogou um tubarão<br>pequeno dentro<br>do tanque."),
           ("body", "O tubarão comia um ou outro.<br>O resto nadava a viagem inteira<br>e chegava fresco.")]),
    ("w", [("lead", "Agora troca o barco<br>pela sua empresa."), ("punch", "Tem dono vivendo<br>num tanque de<br>água limpa<br>há dez anos.")]),
    ("d", [("lead", "O caixa fecha, o cliente antigo renova,<br>ninguém pede as contas."), ("punch", "A meta é a mesma<br>do ano passado.<br>E você bate<br>sem suar."),
           ("body", "Ninguém te questiona.<br>Ninguém te cobra número.")]),
    ("w", [("lead", "De fora, isso parece sucesso."), ("punch", "Mas conforto<br>não para a empresa.<br>Deixa ela lenta."),
           ("body", "E lentidão não dói. Você só percebe<br>quando alguém passa na frente.")]),
    ("w", [("lead", "Em 38 anos de empresa,<br>eu aprendi isto:"), ("punch", "cedo ou tarde,<br>o mercado joga<br>um tubarão<br>no seu tanque."),
           ("body", "Um concorrente mais rápido,<br>um cliente grande que vai embora,<br>uma margem que some.")]),
    ("r", [("lead", "E o tubarão do mercado<br>não come um peixe só."), ("punch", "Por isso o dono bom<br>não espera ele chegar.", 60),
           ("punch", "Coloca o dele<br>no tanque antes.", 72)]),
    ("d", [("lead", "E tubarão não é gritar com o time."), ("punch", "É meta que você<br>ainda não sabe bater,<br>prazo que aperta<br>e número na mesa<br>toda semana.", 60),
           ("body", "Desconforto com direção.<br>Sem direção, é só sofrimento.")]),
    ("w", [("lead", "Agora me responde:"), ("punch", "qual foi a última<br>meta que você colocou<br>sem saber se<br>ia conseguir bater?"),
           ("body", "Se você não lembra, faz tempo<br>que a sua empresa está<br>parada no tanque.")]),
    ("w", [("lead", "Eu vou selecionar alguns empresários<br>pra um diagnóstico gratuito da empresa."), ("punch", "Pra achar o tubarão<br>que a sua empresa<br>precisa agora."),
           ("body", "**Comenta DIAGNÓSTICO**<br>**que eu te mando o link no direct.**")]),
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
