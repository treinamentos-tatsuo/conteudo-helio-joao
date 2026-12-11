"""Monta os 10 HTMLs do J485 (carrossel notícia). Foto no topo, fundo preto embaixo,
título Montserrat 900 com a 2ª linha numa placa carmim, corpo em branco."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instagram"
OUT.mkdir(exist_ok=True)

# img, posição do foco (background-position), l1, l2, corpo (lista de parágrafos; ** = negrito)
SLIDES = [
    ("img-01.jpg", "30% 0%;background-size:auto 900px", "O HABIB'S FICOU<br>FAMOSO PELO PREÇO", "E FOI PARAR NA<br>RECUPERAÇÃO JUDICIAL.",
     ["R$ 265 milhões de dívida. E o problema não foi a esfiha."], ""),
    ("img-02.png", "50% 40%", "TUDO COMEÇOU", "NUMA PADARIA.",
     ["O fundador estudava medicina quando o pai foi morto num assalto. Assumiu o balcão e, em 1988, abriu o primeiro Habib's."], ""),
    ("img-03.png", "50% 40%", "O PREÇO BAIXO", "ERA A MARCA.",
     ["A esfiha chegou a custar 50 centavos. Pra isso, o grupo tinha fábrica própria de pão, de queijo e de sorvete.",
      "**Guarda essa parte.**"], ""),
    ("img-04.png", "50% 40%", "AÍ A VENDA", "MUDOU DE LUGAR.",
     ["Veio a pandemia, o salão esvaziou e o pedido foi pro aplicativo. E o aplicativo fica com uma parte de cada venda."], ""),
    ("img-05.png", "50% 40%", "E O DINHEIRO", "FICOU CARO.",
     ["Com os juros lá em cima, a dívida pesou. Em agosto, o grupo pediu recuperação judicial com R$ 265,2 milhões de dívida."], ""),
    ("img-06.png", "50% 40%", "NA PEQUENA E MÉDIA,", "O PREÇO É O MESMO<br>HÁ CINCO ANOS.",
     ["O custo subiu, o cartão come uma parte, o banco come outra.",
      "**Aí você me diz: Hélio, se eu aumentar, eu perco cliente. E se não aumentar, perde a empresa.**"], ""),
    ("img-07.png", "50% 40%", "A FÁBRICA BAIXAVA O CUSTO", "DA ESFIHA.<br>NÃO DO RESTO.",
     ["Lembra? Pão, queijo e sorvete feitos em casa. Mas a taxa do app e o juro do banco ninguém fabrica.",
      "**Preço baixo só para em pé com o custo inteiro mais baixo ainda.**"], "1ª lição"),
    ("img-08.jpg", "50% 0%", "CUSTO DE VENDER", "TAMBÉM É CUSTO.",
     ["Conheço dono que vende pelo app, parcela em 12 vezes no cartão e acha que a margem é a mesma do balcão.",
      "**Não é. E ele só descobre quando o caixa não fecha.**"], "2ª lição"),
    ("img-09.jpg", "50% 29%", "DÍVIDA FEITA COM JURO BAIXO", "SE PAGA COM JURO ALTO.",
     ["O empréstimo que cabia no caixa há dois anos hoje come o lucro do mês.",
      "**E juro você não fabrica em casa.**"], "3ª lição"),
    ("img-10.jpg", "50% 11%", "QUANTO CUSTA VENDER", "CADA REAL NA<br>SUA EMPRESA?",
     ["Se você não sabe, eu me preocuparia seriamente. O seu preço pode estar pagando pra você trabalhar.",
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
