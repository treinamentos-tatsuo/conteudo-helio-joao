#!/usr/bin/env python3
"""J492 v1 (12/12): formato do J400/J401 (capa com foto + bilhete, preto, bloco de notas, foto no meio, preto, CTA com foto).
Fotos do acervo `fotos para carrosséis/Hélio/`: mbv-recebido-2026-11-06_01 (capa), mbv-recebido-2026-11-06_11 (slide 8, apontando pro gráfico), MBV-TATSUOAC-185 (CTA).
O CSS e os helpers (HEAD, doc, li, lg) vêm do J360, em _css.py."""
import pathlib, sys
from PIL import Image, ImageOps
SCR = pathlib.Path(__file__).parent; ROOT = SCR.parent; IMG = ROOT/"imagens"; OUT = ROOT/"instagram"
ACV = pathlib.Path.home()/"Desktop"/"fotos para carrosséis"/"Hélio"
IMG.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True)
exec((SCR/"_css.py").read_text(encoding="utf-8"))

def photo(n, name, fx, fy, z=1.0):
    src = next(p for p in ACV.iterdir() if p.name.startswith(name))
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB"); W, H = 1080, 1350
    sc = max(W/im.width, H/im.height)*z; im = im.resize((round(im.width*sc), round(im.height*sc)), Image.LANCZOS)
    l = min(max(0, round(fx*im.width-W/2)), im.width-W); t = min(max(0, round(fy*im.height-H/2)), im.height-H)
    im.crop((l, t, l+W, t+H)).save(IMG/f"img-{n:02d}.png")

PRETO = lambda body: ('<div class="b" style="left:110px;right:110px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">' + body + '</div>')
S = {
 1: ("photo", ("mbv-recebido-2026-11-06_01", .50, .57, 1.15),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 44%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 69%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:240px">'
     '<div class="w7" style="font-size:46px;color:#E6E6E6">A empresa fatura 1 milhão.<br>O dono tira 40 mil<br>e chama de dividendo.</div>'
     '<div class="w9" style="font-size:62px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">Isso não é dividendo</span><br><span class="hl">p*** nenhuma.</span></div></div>'
     '<div class="b" style="right:100px;bottom:80px;width:600px"><div class="note">É salário<br><span class="r">disfarçado.</span> →</div></div>'),
 2: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Isso é pró-labore<br>com outro nome.</div>'
     '<div class="w9" style="font-size:60px;margin-top:40px;line-height:1.4"><span class="hl">Uma classificação fiscal</span><br><span class="hl">pra pagar menos imposto.</span></div>')),
 3: ("doc", None, None,
     '<div class="t">Pró-labore<br><span class="n">é salário.</span></div>'
     '<div class="p">Igualzinho ao salário que você paga pro seu CLT.</div>'
     '<div class="pk" style="font-size:44px;margin-top:34px">Dividendo é a remuneração<br><span class="hl">do seu capital e do seu risco.</span></div>'),
 4: ("doc", None, None,
     '<div class="t">Fatura 1 milhão e<br><span class="n">ganha 40, 50 mil?</span></div>'
     '<div class="pk" style="font-size:46px;margin-top:20px">Você é empregado<br><span class="hl">da própria empresa.</span></div>'
     '<div class="ft">E ainda tomando um risco gigante.</div>'),
 5: ("doc", None, None,
     '<div class="t">Quando a empresa cresce,<br><span class="n">o dono perde a mão<br>dos números.</span></div>'
     '<div class="p">Trabalha, trabalha. Fatura, fatura, fatura.</div>'
     '<div class="pk" style="font-size:42px;margin-top:34px"><span class="hl">E não vê o patrimônio crescer.</span></div>'),
 6: ("doc", None, None,
     '<div class="t">A DRE, muitas vezes,<br><span class="n">quem faz não é você.</span></div>'
     + li("é a menina do financeiro") + li("é o contador") + li("sei lá quem é") +
     '<div class="ft">Você precisa ter certeza de que<br><span class="hl">o seu risco está sendo remunerado.</span></div>'),
 7: ("doc", None, None,
     '<div class="t">Por isso eu ensino<br><span class="n">o balanço japonês.</span></div>'
     '<div class="p">Ler um balanço patrimonial fiscal é difícil pra quem dirige uma pequena e média empresa.</div>'
     '<div class="pk" style="font-size:44px;margin-top:34px">O balanço japonês é<br><span class="hl">o controle do ativo líquido.</span></div>'),
 8: ("photo", ("mbv-recebido-2026-11-06_11", .50, .45, 1.1),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 42%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 70%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:170px">'
     '<div class="w7" style="font-size:48px;color:#E6E6E6">E ele tem uma regra:</div>'
     '<div class="w9" style="font-size:62px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">os números se puxam</span><br><span class="hl">no dia primeiro do mês.</span></div>'
     '<div class="w5" style="font-size:36px;margin-top:30px;color:#CFCFCF">Impreterivelmente.</div></div>'),
 9: ("doc", None, None,
     '<div class="t">No dia primeiro,<br><span class="n">eu faço assim:</span></div>'
     + li("puxo o saldo das contas correntes") + li("somo o que tenho a receber") + li("somo o estoque de produto acabado") + li("tiro o que devo pra fornecedor") +
     '<div class="ft"><span class="hl">Esse é o meu saldo.</span></div>'),
 10: ("doc", None, None,
     '<div class="t">E o saldo me diz se<br><span class="n">o resultado vai bater.</span></div>'
     '<div class="p">Quando chega o número da controladoria, eu já sei se ele confere ou não.</div>'
     '<div class="pk" style="font-size:46px;margin-top:34px"><span class="hl">Aqui eu checo.</span><br><span class="hl">Eu confiro.</span></div>'
     '<div class="ft">Tem empresário que não está nem aí. Os outros falam e ele engole.</div>'),
 11: ("photo", ("MBV-TATSUOAC-185", .438, .685, 1.6),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 36%", "rgba(11,11,11,.85) 50%", "rgba(11,11,11,1) 58%"),
     '<div class="b" style="left:110px;right:110px;bottom:150px;text-align:center">'
     '<div class="w7" style="font-size:40px">Vamos deixar de ser<br>analfabeto empresarial?</div>'
     '<div class="w5" style="font-size:30px;margin-top:24px">No MBV eu ensino o dono a ter clareza nos números<br>pra fazer o dividendo acontecer.</div>'
     '<div style="margin-top:46px;font-weight:700;font-size:46px">Comenta <span class="hla" style="font-size:64px;line-height:1.25;vertical-align:middle">CLAREZA</span></div>'
     '<div class="w5" style="margin-top:14px;font-size:30px">que eu mando o link no seu direct.</div></div>'),
}
NOARROW = set()
for n in ([int(x) for x in sys.argv[1:]] or sorted(S)):
    kind, ph, grad, body = S[n]
    if kind == "doc":
        html = HEAD + doc(body, n not in NOARROW) + '</body></html>'
    elif kind == "plain":
        html = HEAD + f'<div class="slide">{body}</div></body></html>'
    else:
        photo(n, *ph)
        html = HEAD + f'<div class="slide"><img class="ph" style="top:0" src="../imagens/img-{n:02d}.png"><div class="shade" style="background:{grad}"></div>{body}</div></body></html>'
    (OUT/f"slide-{n:02d}.html").write_text(html, encoding="utf-8"); print(f"[{n:02d}] ok")
