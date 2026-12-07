"""Monta os 10 HTMLs do J471 (carrossel notícia). Foto no topo, fundo preto embaixo,
título Montserrat 900 com a 2ª linha numa placa carmim, corpo em branco."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instagram"
OUT.mkdir(exist_ok=True)

# img, posição do foco (background-position), l1, l2, corpo (lista de parágrafos; ** = negrito)
SLIDES = [
    ("img-01.jpg", "62% 0%;background-size:auto 900px", "O ATACADÃO VENDEU<br>AS PRÓPRIAS LOJAS", "E CONTINUA<br>DENTRO DELAS.",
     ["Agora paga aluguel. E tem conta nisso."], ""),
    ("img-02.jpg", "40% 0%;background-size:auto 900px", "22 IMÓVEIS", "POR R$ 975 MILHÕES.",
     ["Vendidos em fevereiro pra dois fundos. O Atacadão ficou como inquilino, com contrato de 15 anos."], ""),
    ("img-03.png", "50% 40%", "EM OUTUBRO,", "ANUNCIOU MAIS 22.",
     ["Agora pro fundo do Pátria, à espera do Cade. O objetivo declarado: mais caixa.",
      "**Guarda essa parte.**"], ""),
    ("img-04.png", "50% 40%", "O NOME DISSO É", "SALE AND LEASEBACK.",
     ["Você vende o prédio e aluga de volta. A loja não fecha, só muda o dono da parede."], ""),
    ("img-05.png", "50% 40%", "NA PEQUENA E MÉDIA,", "O DINHEIRO MORA<br>NA PAREDE.",
     ["Galpão quitado, terreno pra valorizar, carro no nome da empresa. E falta caixa pro 13º."], ""),
    ("img-06.png", "50% 40%", "DINHEIRO PARADO", "NÃO PAGA FOLHA.",
     ["Lembra? O Atacadão trocou parede por caixa.",
      "**Imóvel valoriza devagar. A conta vence todo mês.**"], "1ª lição"),
    ("img-07.png", "50% 40%", "ALUGUEL É CUSTO FIXO.", "SE A VENDA CAI,<br>ELE NÃO CAI.",
     ["Vender o imóvel e alugar de volta só serve pra quem sabe quanto a operação rende.",
      "**Sem esse número, você troca um problema por outro.**"], "2ª lição"),
    ("img-08.jpg", "50% 11%", "PATRIMÔNIO", "NÃO É CAIXA.",
     ["Eu já vi muito dono rico no papel pegando empréstimo pra pagar o décimo terceiro.",
      "**O dinheiro existia. Só não estava onde a empresa precisava.**"], "3ª lição"),
    ("img-09.jpg", "50% 22%", "ONDE ESTÁ", "O SEU DINHEIRO?",
     ["Na operação, no estoque, no prazo que você dá pro cliente ou parado num imóvel.",
      "**Dinheiro que não gira não paga conta.**"], ""),
    ("img-10.jpg", "50% 31%", "ESTE MÊS TEM 13º.", "VOCÊ SABE ONDE<br>ESTÁ O SEU CAIXA?",
     ["Se a resposta é \"no imóvel\", a folha vai sentir.",
      "**[[Comenta RAIOX]] que eu te mando o link da aula onde você faz o raio-x da sua empresa.**"], ""),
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
