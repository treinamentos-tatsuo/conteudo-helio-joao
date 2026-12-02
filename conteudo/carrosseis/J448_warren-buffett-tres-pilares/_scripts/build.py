"""Monta os 10 HTMLs do J448 (carrossel notícia). Foto no topo, fundo preto embaixo,
título Montserrat 900 com a 2ª linha numa placa carmim, corpo em branco."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instagram"
OUT.mkdir(exist_ok=True)

# img, posição do foco (background-position), l1, l2, corpo (lista de parágrafos; ** = negrito)
SLIDES = [
    ("img-01.jpg", "62% 12%", "OBRIGADO,", "WARREN BUFFETT.",
     ["Ele partiu ontem, aos 96 anos. E deixou pra todo dono de empresa a aula mais simples e mais difícil que existe."], ""),
    ("img-02.png", "50% 15%", "A REGRA MAIS FAMOSA", "DO BUFFETT.",
     ["“Regra número 1: nunca perca dinheiro. Regra número&nbsp;2: nunca esqueça a regra número 1.”",
      "**Parece simples. Quase ninguém segue.**"], ""),
    ("img-03.png", "50% 15%", "FATURAR NÃO É", "GANHAR DINHEIRO.",
     ["Lembra da regra número 1? Pra ele, o que importava não era o tamanho da empresa. Era o lucro que ela gerava.",
      "**E eu conheço dono que fatura 20 milhões e perde dinheiro em cada venda.**"], "Lucratividade"),
    ("img-04.png", "50% 15%", "NA MARÉ ALTA,", "QUALQUER UM CRESCE.",
     ["Ele dizia que só quando a maré baixa dá pra ver quem estava nadando pelado.",
      "**Empresa que cresceu pendurada no banco descobre isso na primeira crise.**"], "Crescimento"),
    ("img-05.png", "50% 15%", "QUEM VOCÊ COLOCA DENTRO", "DECIDE A EMPRESA.",
     ["Ele procurava três coisas numa pessoa: integridade, inteligência e energia. Sem a primeira, as outras duas viram contra você.",
      "**Eu já vi gerente esperto quebrar mais empresa que crise.**"], "Cultura"),
    ("img-06.png", "62% 30%", "PODIA MORAR ONDE QUISESSE.", "FICOU NA MESMA CASA.",
     ["Comprou em 1958, em Omaha, e nunca se mudou. Ficou entre os homens mais ricos do mundo sem deixar de ser simples.",
      "**Riqueza de verdade não precisa de plateia.**"], ""),
    ("img-07.jpg", "50% 18%", "WARREN BUFFETT", "1930 · 2026",
     ["Lucratividade, Crescimento e Cultura. Ele viveu esses fundamentos todos os dias, por mais de 60 anos.",
      "**O mundo perdeu um gigante. A lição fica.**"], ""),
]

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#0A0A0A;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;background:#0A0A0A;font-family:'Montserrat',sans-serif;color:#fff}
.ph{position:absolute;left:0;top:0;width:1080px;height:900px;background-size:cover;background-repeat:no-repeat}
.fade{position:absolute;left:0;top:0;width:1080px;height:1350px;
  background:linear-gradient(180deg,rgba(10,10,10,0) 0px,rgba(10,10,10,0) 430px,rgba(10,10,10,.55) 620px,rgba(10,10,10,.93) 760px,#0A0A0A 860px)}
.txt{position:absolute;left:72px;right:72px;bottom:128px}
h1{font-weight:900;text-transform:uppercase;letter-spacing:-0.02em;line-height:1.06;font-size:64px}
h1 .l1{display:block}
h1 .l2{display:inline;background:#A91C20;color:#fff;padding:2px 14px 4px;line-height:1.32;
  -webkit-box-decoration-break:clone;box-decoration-break:clone;margin-left:-14px}
.kk{display:inline-block;font-size:22px;font-weight:800;letter-spacing:0.16em;text-transform:uppercase;color:#fff;border:2px solid #A91C20;padding:6px 14px;margin-bottom:22px}
.body{margin-top:34px}
.body p{font-weight:500;font-size:33px;line-height:1.38;color:#E6E6E6}
.body p+p{margin-top:20px}
.body b{font-weight:800;color:#fff}
.hl{background:#A91C20;color:#fff;padding:0 10px 2px;margin:0 -2px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.cr{position:absolute;right:28px;top:24px;font-size:15px;font-weight:500;color:rgba(255,255,255,.55);letter-spacing:.02em}
.ft{position:absolute;left:72px;right:72px;bottom:56px;display:flex;align-items:center;justify-content:space-between;
  font-size:21px;font-weight:600;letter-spacing:0.12em;text-transform:uppercase;color:#6B6B6B}
.ft .h{display:flex;align-items:center;gap:14px}
.ft .dm{width:14px;height:14px;background:#A91C20;transform:rotate(45deg)}
.dots{display:flex;gap:10px}
.dots i{width:10px;height:10px;border-radius:50%;background:#3A3A3A;display:block}
.dots i.on{background:#A91C20}
"""


def md(p):
    out, bold = [], False
    for i, part in enumerate(p.split("**")):
        out.append(f"<b>{part}</b>" if i % 2 else part)
    return "".join(out).replace("[[",'<span class="hl">').replace("]]","</span>")


for i, (img, pos, l1, l2, body, kick) in enumerate(SLIDES, 1):
    dots = "".join(f'<i class="{"on" if j == i else ""}"></i>' for j in range(1, len(SLIDES) + 1))
    paras = "".join(f"<p>{md(p)}</p>" for p in body)
    seta = " · Arraste" if i < len(SLIDES) else ""
    html = f"""<!doctype html><html lang="pt-br"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="s">
  <div class="ph" style="background-image:url('../imagens/{img}');background-position:{pos}"></div>
  <div class="fade"></div>
  {'<div class="cr">Foto: Mark Hirschey / Wikimedia Commons (CC BY-SA 2.0)</div>' if i == 1 else ""}
  <div class="txt">
    {f'<div class="kk">{kick}</div>' if kick else ""}
    <h1><span class="l1">{l1}</span><span class="l2">{l2}</span></h1>
    <div class="body">{paras}</div>
  </div>
  <div class="ft"><div class="h"><span class="dm"></span>@helio.tatsuo{seta}</div><div class="dots">{dots}</div></div>
</div>
<script>document.fonts.ready.then(()=>{{const h=document.querySelector('h1'),l=h.querySelector('.l1');let f=64;const n=l.querySelectorAll('br').length+1;
while(l.getBoundingClientRect().height>n*f*1.2&&f>54){{f--;h.style.fontSize=f+'px'}}}});</script>
</body></html>"""
    (OUT / f"slide-{i:02d}.html").write_text(html, encoding="utf-8")
print("ok", len(SLIDES))
