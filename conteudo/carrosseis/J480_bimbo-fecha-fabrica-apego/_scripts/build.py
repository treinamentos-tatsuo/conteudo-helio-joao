"""Monta os 10 HTMLs do J480 (carrossel notícia). Foto no topo, fundo preto embaixo,
título Montserrat 900 com a 2ª linha numa placa carmim, corpo em branco."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instagram"
OUT.mkdir(exist_ok=True)

# img, posição do foco (background-position), l1, l2, corpo (lista de parágrafos; ** = negrito)
SLIDES = [
    ("img-01.jpg", "50% 30%;background-size:auto 900px", "A DONA DA PULLMAN<br>FECHOU", "UMA FÁBRICA DE<br>R$ 80 MILHÕES.",
     ["E você aí, sem coragem de fechar a filial que não se paga."], ""),
    ("img-02.png", "50% 40%", "QUARTA, 2 DE DEZEMBRO,", "EM GUARAPUAVA,<br>NO PARANÁ.",
     ["O Grupo Bimbo, dono de Pullman e Ana Maria, fechou a fábrica de bolos e panetones. Mais de 100 pessoas demitidas."], ""),
    ("img-03.png", "50% 40%", "EM 2022, A WICKBOLD", "INVESTIU<br>R$ 80 MILHÕES ALI.",
     ["Pra fazer até 14 milhões de panetones por ano.",
      "**Guarda essa parte.**"], ""),
    ("img-04.png", "50% 40%", "A BIMBO INCORPOROU<br>A WICKBOLD EM JULHO.", "EM DEZEMBRO,<br>A FÁBRICA FECHOU.",
     ["A nota fala em eficiência operacional. Não diz se a fábrica dava prejuízo."], ""),
    ("img-05.png", "50% 40%", "NA PEQUENA E MÉDIA,", "NINGUÉM TEM CORAGEM<br>DE FECHAR.",
     ["A loja que não se paga há três anos continua aberta. Foi o dono que montou, e fechar dói no orgulho."], ""),
    ("img-06.png", "50% 40%", "O QUE VOCÊ JÁ GASTOU", "NÃO VOLTA MAIS.",
     ["Lembra? R$ 80 milhões, e a fábrica fechou do mesmo jeito.",
      "**Aí você me diz: Hélio, eu já coloquei 500 mil ali. E vai colocar mais quanto pra não admitir?**"], "1ª lição"),
    ("img-07.png", "50% 40%", "QUEM CHEGA DE FORA", "NÃO TEM DÓ DE NADA.",
     ["Não sabe que a filial foi o seu primeiro sonho. Abre a planilha e corta o que não dá lucro.",
      "**O que ele vê em cinco meses, você não quis ver em cinco anos.**"], "2ª lição"),
    ("img-08.jpg", "50% 17%", "APEGO", "SAI DO SEU BOLSO.",
     ["Conheço dono que tira dinheiro da loja que dá lucro pra sustentar a que nunca deu. Todo mês.",
      "**E ainda chama isso de não desistir.**"], "3ª lição"),
    ("img-09.jpg", "60% 0%", "FECHAR É CHATO", "PRA CACETE.",
     ["Mas quem fecha cedo escolhe a hora. Quem fecha tarde fecha no susto, devendo pro banco e pro fornecedor.",
      "**E aí não é mais uma filial. É a empresa inteira.**"], ""),
    ("img-10.jpg", "50% 11%", "QUAL PARTE DA SUA EMPRESA", "VOCÊ SUSTENTA<br>POR ORGULHO?",
     ["Se você não sabe qual loja, produto ou cliente dá lucro, eu me preocuparia seriamente.",
      "**[[Comenta DIAGNÓSTICO]] que eu vou selecionar alguns empresários pra fazer um diagnóstico gratuito da empresa.**"], ""),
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
  <div class="txt">
    {f'<div class="kk">{kick}</div>' if kick else ""}
    <h1><span class="l1">{l1}</span><span class="l2">{l2}</span></h1>
    <div class="body">{paras}</div>
  </div>
  <div class="ft"><div class="h"><span class="dm"></span>@helio.tatsuo{seta}</div><div class="dots">{dots}</div></div>
</div>
<script>document.fonts.ready.then(()=>{{const h=document.querySelector('h1'),l=h.querySelector('.l1');let f=64;const n=l.querySelectorAll('br').length+1;
while(l.getBoundingClientRect().height>n*f*1.2&&f>54){{f--;h.style.fontSize=f+'px'}}const t=document.querySelector('.txt');if(t.offsetTop>790){{t.style.top='790px';t.style.bottom='auto'}}}});</script>
</body></html>"""
    (OUT / f"slide-{i:02d}.html").write_text(html, encoding="utf-8")
print("ok", len(SLIDES))
