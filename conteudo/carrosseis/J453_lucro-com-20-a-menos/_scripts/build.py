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
    ("w", [("hero", "2027 não é ano<br>pra amador.", 100), ("sub", "E eu vou te dizer<br>o que eu faria<br>no seu lugar."), ("cue", "Arrasta pro lado →")]),
    ("d", [("punch", "Primeiro, o imposto.", 72),
           ("news", {"brand": "Agência Brasil", "bar": "#FFFFFF", "fg": "#0B3D6E", "sec": "ECONOMIA",
                     "title": "Governo prevê arrecadar R$&nbsp;636 bilhões com nova CBS em 2027",
                     "date": "31/08/2026 | 20h25", "serif": False})]),
    ("w", [("lead", "Em 1º de janeiro a CBS entra cobrando."),
           ("punch", "E o split payment<br>tira o imposto do caixa<br>na hora da venda."),
           ("body", "Aquele dinheiro que girava a sua<br>empresa por quase 40 dias<br>vai direto pro governo.")]),
    ("w", [("one", "2026 foi difícil?"), ("body", "Espera. Amarra as calças,<br>porque 2027 vai ser muito pior.")]),
    ("d", [("lead", "Se eu estivesse no seu lugar,<br>eu sei o que eu faria:"),
           ("punch", "puxava<br>o freio de mão.", 84),
           ("body", "Segurava a despesa e arrumava<br>tudo o que dá pra arrumar<br>da porta pra dentro.")]),
    ("w", [("lead", "E fazia a conta que<br>quase nenhum dono faz:"), ("punch", "e se eu faturar<br>20% a menos?", 84)]),
    ("r", [("lead", "Porque em 2027 a regra é uma só:"),
           ("punch", "a sua empresa tem que<br>dar lucro faturando<br>20% a menos.", 64),
           ("punch", "Se ela só fica de pé<br>vendendo mais,<br>ela já está caindo.", 64)]),
    ("w", [("lead", "Mas o dono faz o contrário."),
           ("punch", "Fecha o orçamento<br>de 2027 contando<br>com 20% a mais."),
           ("body", "Contrata pela venda que ainda não veio.<br>E paga a folha de junho<br>com o limite do banco.")]),
    ("d", [("lead", "Pela sensação que eu tenho,"),
           ("punch", "2027 vai ser<br>uma quebradeira<br>gigante.", 72),
           ("body", "E quem espera o problema<br>chegar pra agir é sempre<br>o primeiro da fila.")]),
    ("w", [("lead", "E se a conta mesmo assim não fechar,"),
           ("punch", "não quebra pobre.", 84),
           ("body", "Não põe a casa da família de garantia<br>no banco pra salvar um CNPJ<br>que não dá lucro.")]),
    ("d", [("lead", "Agora me responde:"),
           ("punch", "se a sua venda cair<br>20% em março,<br>a sua empresa<br>ainda dá lucro?"),
           ("body", "Se você não sabe essa conta,<br>2027 vai fazer ela por você.")]),
    ("w", [("lead", "No dia 7 eu dou uma aula pra você<br>preparar a sua empresa pra 2027."),
           ("punch", "Quanto tem que sobrar,<br>quanto vender<br>e como pôr o time<br>no plano.", 60),
           ("body", "**Comenta 2027**<br>**que eu te mando o link no direct.**")]),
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
