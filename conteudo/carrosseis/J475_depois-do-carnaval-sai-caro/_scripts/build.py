"""Monta os 10 HTMLs do J475 (carrossel notícia). Foto no topo, fundo preto embaixo,
título Montserrat 900 com a 2ª linha numa placa carmim, corpo em branco."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "instagram"
OUT.mkdir(exist_ok=True)

# img, posição do foco (background-position), l1, l2, corpo (lista de parágrafos; ** = negrito)
SLIDES = [
    ("img-01.png", "50% 40%", "“DEPOIS DO CARNAVAL<br>A GENTE ARRUMA 2027.”", "ESSA FRASE<br>VAI SAIR CARA.",
     ["Quatro prazos vencem antes da folia."], ""),
    ("img-02.png", "50% 40%", "TODO DEZEMBRO", "É A MESMA CONVERSA.",
     ["Janeiro é parado, fevereiro tem Carnaval, depois a gente vê. Eu escuto isso de dono em toda virada de ano."], ""),
    ("img-03.jpg", "50% 0%;background-size:auto 900px", "ATÉ MEADOS DE DEZEMBRO,", "O IMPOSTO NOVO<br>GANHA NÚMERO.",
     ["O Senado fixa a alíquota da CBS, que substitui PIS e Cofins em 2027. O TCU calculou 11,3%."], ""),
    ("img-04.png", "50% 40%", "16 DE DEZEMBRO:", "A SEMANA CAI<br>PRA 42 HORAS.",
     ["São duas horas a menos por funcionário, com dois dias de descanso e o mesmo salário."], ""),
    ("img-05.png", "50% 40%", "18 DE DEZEMBRO:", "SAI A SEGUNDA<br>PARCELA DO 13º.",
     ["O dia 20 cai num domingo. O dinheiro sai antes."], ""),
    ("img-06.png", "50% 40%", "31 DE DEZEMBRO:", "ACABA O REGIME<br>DE CAIXA NO SIMPLES.",
     ["O que você vendeu a prazo e ainda não recebeu entra no imposto de dezembro, que vence em 20 de janeiro.",
      "**Guarda essa parte.**"], ""),
    ("img-07.png", "50% 40%", "JANEIRO NÃO É PARADO.", "É QUANDO A CONTA CHEGA.",
     ["Lembra? Você vai pagar imposto sobre dinheiro que ainda nem entrou.",
      "**O que você não decide em dezembro, você paga em janeiro.**"], "1ª lição"),
    ("img-08.jpg", "50% 24%", "REGRA NOVA", "NÃO ESPERA O CARNAVAL.",
     ["A folha muda dia 16 e o imposto ganha número antes do Natal.",
      "**Quem deixa pra março decide sem escolha.**"], "2ª lição"),
    ("img-09.jpg", "50% 26%", "13º PAGO", "NÃO É ANO FECHADO.",
     ["Eu já vi muito dono pagar o 13º, entrar em janeiro aliviado e ficar sem caixa em fevereiro.",
      "**Previsão de caixa é saber em dezembro o que vai sair até março.**"], "3ª lição"),
    ("img-10.jpg", "50% 6%", "DEZEMBRO NÃO É<br>MÊS DE DESCANSO.", "É MÊS DE DECISÃO.",
     ["Escala do time pras 42 horas, cobrança de quem te deve antes do dia 31, conta do que sai até março.",
      "**O ano que vem já começou. Só não avisaram o seu caixa.**"], ""),
    ("img-11.jpg", "50% 52%", "VOCÊ SABE QUANTO<br>VAI SAIR", "DO SEU CAIXA ATÉ<br>20 DE JANEIRO?",
     ["Se não sabe, vai descobrir no extrato.",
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
