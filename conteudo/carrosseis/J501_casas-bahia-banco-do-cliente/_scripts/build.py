"""Monta os 10 HTMLs do J501 (carrossel notícia). Foto no topo, fundo preto embaixo,
título Montserrat 900 com a 2ª linha numa placa carmim, corpo em branco."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instagram"
OUT.mkdir(exist_ok=True)

# img, posição do foco (background-position), l1, l2, corpo (lista de parágrafos; ** = negrito)
SLIDES = [
    ("img-01.jpg", "50% 0%;background-size:auto 900px", "UMA PAGOU O BANCO<br>E ABRIU 200 LOJAS.", "A OUTRA VIROU O<br>BANCO DO CLIENTE.",
     ["E hoje deve R$ 17,3 bilhões."], ""),
    ("img-02.jpg", "40% 0%;background-size:auto 900px", "CASAS BAHIA,", "R$ 17,3 BILHÕES<br>EM DÍVIDAS.",
     ["Pediu recuperação judicial em agosto, com 28 mil credores, depois de um prejuízo de R$ 10 bilhões no trimestre."], ""),
    ("img-03.png", "50% 40%", "O CARNÊ", "NASCEU COM A EMPRESA.",
     ["Desde os anos 50 ela vende no crediário. Hoje são R$ 6,3 bilhões a receber de cliente, e ela mesma espera perder 13% disso.",
      "**Guarda essa parte.**"], ""),
    ("img-04.jpg", "45% 0%;background-size:auto 820px", "HAVAN,", "200 LOJAS E<br>O BANCO PAGO.",
     ["Em 2025, quitou as dívidas com banco. Em novembro, abriu a 200ª loja e projeta R$ 22 bilhões de faturamento."], ""),
    ("img-05.png", "50% 40%", "NA PEQUENA E MÉDIA,", "O CREDIÁRIO TEM<br>OUTRO NOME.",
     ["O fiado, o boleto pra 60 dias, o parcelado sem juros que quem banca é você."], ""),
    ("img-06.png", "50% 40%", "PRAZO PRO CLIENTE", "É DINHEIRO QUE SAI<br>DO SEU CAIXA.",
     ["Você vende hoje, paga o fornecedor em 30 dias e recebe em 10 parcelas.",
      "**A diferença, quem cobre é o banco. E o banco cobra.**"], "1ª lição"),
    ("img-07.png", "50% 40%", "QUEM FINANCIA O CLIENTE", "COM DINHEIRO DO BANCO<br>TRABALHA PRO BANCO.",
     ["A própria Casas Bahia disse à Justiça que depende do crediário e que o juro alto pesou.",
      "**Quando a Selic sobe, quem paga é a sua margem.**"], "2ª lição"),
    ("img-08.jpg", "50% 24%", "CALOTE", "NÃO É AZAR.",
     ["Lembra? Ela já conta com perder 13% do que tem a receber. Conheço dono que nunca fez essa conta e chama o fiado de cliente fiel.",
      "**Se você não sabe quanto perde no prazo, está dando desconto sem saber.**"], "3ª lição"),
    ("img-09.jpg", "50% 26%", "CRESCER COM CAIXA PRÓPRIO", "É MAIS DEVAGAR.<br>E MAIS SEGURO.",
     ["A Havan pagou o banco antes de abrir mais loja.",
      "**Crescer com dinheiro do banco é rápido até o dia em que o juro sobe.**"], ""),
    ("img-10.jpg", "3% 67%;background-size:1250px auto", "QUEM ESTÁ BANCANDO", "O SEU CLIENTE?",
     ["Se a resposta é o banco, eu me preocuparia seriamente.",
      "**[[Comenta CAIXA]] que eu te mostro como crescer sem virar o banco do seu cliente, do jeito que eu ensino no MBV, o meu treinamento de gestão pra donos de PME.**"], ""),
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
