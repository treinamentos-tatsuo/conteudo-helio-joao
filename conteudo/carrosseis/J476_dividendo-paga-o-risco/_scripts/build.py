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
    ("w", [("hero", "Qual é a razão<br>de você ser<br>empresário?", 104), ("sub", "Se for só pelo pró-labore,<br>melhor ser empregado.", 62), ("cue", "Arrasta pro lado →")]),
    ("d", [("lead", "Faz a conta comigo."), ("punch", "Pró-labore é<br>o salário de<br>quem trabalha."),
           ("body", "É o que você pagaria pra alguém<br>fazer o seu trabalho:<br>30, 40, 50 mil por mês.")]),
    ("w", [("lead", "Só que empregado não assina<br>empréstimo no banco."), ("punch", "Não dá a casa<br>de garantia.<br>Não aposta o que<br>tem no futuro."),
           ("body", "Quem faz isso é o dono.")]),
    ("w", [("punch", "O que paga<br>esse risco<br>é o dividendo.", 84), ("body", "Pró-labore paga o trabalho.<br>Dividendo paga o risco.")]),
    ("d", [("lead", "Agora me fala:"), ("punch", "quanto de<br>dividendo a sua<br>empresa te pagou<br>este ano?"),
           ("body", "Não o pró-labore. O que sobrou<br>depois de pagar tudo,<br>inclusive você.")]),
    ("w", [("lead", "São 38 anos como empresário."), ("punch", "Eu já apostei<br>no futuro, apostei<br>no futuro, apostei<br>no futuro."),
           ("body", "E tomei porrada por isso. Muita.")]),
    ("r", [("lead", "Por isso eu te digo:"), ("punch", "a única coisa que<br>justifica o seu<br>trabalho é quanto<br>você tira do<br>seu negócio.", 72)]),
    ("w", [("lead", "Na minha empresa é assim:"), ("punch", "dividendo,<br>dividendo,<br>dividendo.", 84),
           ("body", "Tem que ter rateio.<br>Tem que distribuir.")]),
    ("d", [("lead", "E pra saber quanto dá pra tirar,"), ("punch", "eu não uso<br>o balanço<br>do contador."),
           ("body", "Uso o que a gente chama<br>de balanço japonês. Pro dono,<br>é muito mais útil.")]),
    ("w", [("lead", "Ele responde três perguntas,<br>todo mês. Não no fim do ano."), ("punch", "Eu estou<br>ficando mais rico<br>ou mais pobre?", 72)]),
    ("w", [("punch", "Quanto?<br>E onde está<br>esse dinheiro?", 84), ("body", "Porque lucro no papel<br>não paga dividendo.")]),
    ("d", [("lead", "Então me responde:"), ("punch", "você sabe<br>responder as três<br>sobre a sua<br>empresa hoje?"),
           ("body", "Se não sabe, você continua<br>apostando no futuro<br>e tirando só o pró-labore.")]),
    ("w", [("lead", "Eu vou selecionar alguns empresários<br>pra um diagnóstico gratuito da empresa."), ("punch", "Pra descobrir<br>por que a sua<br>empresa não te<br>paga dividendo."),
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
