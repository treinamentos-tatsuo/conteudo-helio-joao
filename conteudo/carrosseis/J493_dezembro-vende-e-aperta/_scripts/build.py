"""Monta os 10 HTMLs do J493 (carrossel notícia). Foto no topo, fundo preto embaixo,
título Montserrat 900 com a 2ª linha numa placa carmim, corpo em branco."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instagram"
OUT.mkdir(exist_ok=True)

# img, posição do foco (background-position), l1, l2, corpo (lista de parágrafos; ** = negrito)
SLIDES = [
    ("img-01.png", "50% 40%", "DEZEMBRO É O MÊS<br>QUE MAIS VENDE", "E O QUE MAIS<br>APERTA O CAIXA.",
     ["Sexta, 18/12, vence a conta. E o Natal que você vendeu ainda nem entrou."], ""),
    ("img-02.png", "50% 40%", "SEXTA, 18 DE DEZEMBRO,", "VENCE TUDO JUNTO.",
     ["Segunda parcela do 13º, INSS e FGTS da folha. O prazo seria dia 20, mas cai num domingo."], ""),
    ("img-03.png", "50% 40%", "O 13º VAI PÔR", "R$ 399 BILHÕES NA RUA.",
     ["É a conta do Dieese pra 2026. O cliente gasta no Natal, e muito disso no cartão parcelado.",
      "**Guarda essa parte.**"], ""),
    ("img-04.png", "50% 40%", "VOCÊ VENDE EM DEZEMBRO", "E RECEBE EM FEVEREIRO.",
     ["A venda parcelada entra aos poucos. A folha e o 13º saem à vista, no dia 18."], ""),
    ("img-05.png", "50% 40%", "AÍ O DONO ANTECIPA", "O PRÓPRIO DINHEIRO.",
     ["Antecipa o cartão ou pega empréstimo, com a Selic em 13,75%, mantida na quarta, 9/12.",
      "**Paga juro pra usar a venda que já é dele.**"], ""),
    ("img-06.png", "50% 40%", "O 13º NÃO É SURPRESA.", "VENCE TODO ANO<br>NO MESMO DIA.",
     ["Quem guardou um doze avos por mês chega no dia 18 tranquilo.",
      "**Quem não guardou paga o banco pra lembrar.**"], "1ª lição"),
    ("img-07.png", "50% 40%", "VENDA PARCELADA", "NÃO É DINHEIRO NO CAIXA.",
     ["Lembra? O Natal vai pro cartão. Conheço dono que bateu recorde em dezembro e não tinha como pagar a folha no dia 18.",
      "**Faturou muito, recebeu pouco e ainda achou que o problema era vender mais.**"], "2ª lição"),
    ("img-08.jpg", "50% 24%", "ANTECIPAR TODO DEZEMBRO", "COME A MARGEM CALADO.",
     ["O preço na prateleira é o mesmo. O que sobra pra você, não.",
      "**É juro que não aparece em lugar nenhum, só no fim do ano.**"], "3ª lição"),
    ("img-09.jpg", "60% 30%", "DEZEMBRO É SEMPRE ASSIM", "PRA QUEM NÃO SE PREPARA.",
     ["Aí você me diz: Hélio, todo fim de ano aperta. Aperta porque o 13º do ano que vem começa a ser guardado em janeiro, e quase ninguém guarda.",
      "**Previsão de caixa é saber hoje quanto vai sair no dia 18 de dezembro de 2027.**"], ""),
    ("img-10.jpg", "50% 11%", "VOCÊ TEM O DINHEIRO<br>DO DIA 18", "OU VAI PEDIR<br>PRO BANCO?",
     ["Se você não sabe quanto sai na sexta, eu me preocuparia seriamente.",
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
