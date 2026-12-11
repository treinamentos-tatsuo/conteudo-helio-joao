#!/usr/bin/env python3
"""J489 v1 (11/12): formato do J400/J401 (capa com foto + bilhete, preto, bloco de notas, foto no meio, preto, CTA com foto).
Fotos do acervo `fotos para carrosséis/Hélio/`: DSCF3105 (capa, apontando pra cabeça), mbv-recebido-2026-11-06_17 (slide 8, P&B), MBV-TATSUOAC-230 (CTA).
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
 1: ("photo", ("DSCF3105", .45, .40, 1.0),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 44%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 69%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:240px">'
     '<div class="w7" style="font-size:46px;color:#E6E6E6">Em 2008 eu perdi uma operação<br>que dava 500 mil euros por mês.</div>'
     '<div class="w9" style="font-size:64px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">E não foi por causa</span><br><span class="hl">da crise.</span></div></div>'
     '<div class="b" style="right:100px;bottom:80px;width:600px"><div class="note">Foi por minha<br><span class="r">causa.</span> →</div></div>'),
 2: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Na época, eu dizia<br>que foi o subprime.</div>'
     '<div class="w9" style="font-size:64px;margin-top:40px;line-height:1.4"><span class="hl">Não foi. Foi o</span><br><span class="hl">empresário que eu era.</span></div>')),
 3: ("doc", None, None,
     '<div class="t">A gente voava em<br><span class="n">céu de brigadeiro.</span></div>'
     + li("escritórios em Portugal e na Espanha") + li("operação em Angola") + li("vendendo até na França") +
     '<div class="ft">Parecia que nada podia dar errado.</div>'),
 4: ("doc", None, None,
     '<div class="t">Em 2007, na véspera da crise:</div>'
     + li("levei 140 brasileiros pra Europa, com tudo pago") + li("convenção com 850 pessoas em plenário") + li("franqueado e vendedor pra todo lado") +
     '<div class="ft"><span class="hl">Em 2008, perdemos tudo.</span></div>'),
 5: ("doc", None, None,
     '<div class="t">Eu virei empresário<br><span class="n">por causa da venda.</span></div>'
     '<div class="p">Todo problema eu resolvia do mesmo jeito: vendendo, vendendo, vendendo.</div>'
     '<div class="pk" style="font-size:46px;margin-top:40px"><span class="hl">Nunca pensei</span><br><span class="hl">em lucro líquido.</span></div>'),
 6: ("doc", None, None,
     '<div class="t">Sobrava dinheiro porque<br>a gente vendia muito.<br><span class="n">Não por gestão.</span></div>'
     + li("margem de contribuição: ninguém olhava") + li("gasto fixo: ninguém olhava") + li("resultado operacional: ninguém olhava") +
     '<div class="ft">Era uma maluquice, sem entender nada.</div>'),
 7: ("doc", None, None,
     '<div class="t">Por que eu digo que<br><span class="n">o erro foi meu?</span></div>'
     + li("eu não me antecipei") + li("eu não planejei") + li("eu não tinha caixa pra aguentar a crise") +
     '<div class="ft"><span class="hl">Nunca me preocupei em ter reserva.</span></div>'),
 8: ("photo", ("mbv-recebido-2026-11-06_17", .45, .45, 1.15),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 42%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 70%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:170px">'
     '<div class="w7" style="font-size:48px;color:#E6E6E6">Empresa de venda sem controle<br>é um bicho indomável.</div>'
     '<div class="w9" style="font-size:64px;margin-top:34px;line-height:1.35;text-shadow:none"><span class="hl">E perigoso na mão de</span><br><span class="hl">louco, assim como eu.</span></div></div>'),
 9: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:48px">Tem empresário dizendo que<br>em 2027 vai ter crise.</div>'
     '<div class="w5" style="font-size:46px;margin-top:40px">Vai não.</div>'
     '<div class="w9" style="font-size:66px;margin-top:40px;line-height:1.4"><span class="hl">A crise já está</span><br><span class="hl">acontecendo.</span></div>')),
 10: ("doc", None, None,
     '<div class="t">Em 2008 eu agi<br>por reação.</div>'
     '<div class="p">Esperei a corda apertar pra reagir. Muita gente vai fazer igual em 2027.</div>'
     '<div class="pk" style="font-size:46px;margin-top:34px"><span class="hl">Hoje eu ajo</span><br><span class="hl">por antecipação.</span></div>'
     '<div class="ft">Por isso às vezes eu pareço chato com os meus negócios. É porque eu sei o que é uma empresa de venda.</div>'),
 11: ("photo", ("MBV-TATSUOAC-230", .6, .56, 1.25),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 36%", "rgba(11,11,11,.85) 50%", "rgba(11,11,11,1) 58%"),
     '<div class="b" style="left:110px;right:110px;bottom:150px;text-align:center">'
     '<div class="w7" style="font-size:38px">A sua empresa vende bem.<br>E você sabe a margem, o gasto fixo<br>e quanto de caixa ela tem<br>pra atravessar uma crise?</div>'
     '<div class="w5" style="font-size:30px;margin-top:24px">No MBV eu ensino o dono a controlar<br>a empresa com número.</div>'
     '<div style="margin-top:46px;font-weight:700;font-size:46px">Comenta <span class="hla" style="font-size:64px;line-height:1.25;vertical-align:middle">CONTROLE</span></div>'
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
