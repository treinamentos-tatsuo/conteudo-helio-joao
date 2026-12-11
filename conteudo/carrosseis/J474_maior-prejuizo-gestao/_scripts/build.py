#!/usr/bin/env python3
"""J474 v3 (11/12): formato do J489/J400 (capa com foto + bilhete, preto, bloco de notas, foto no meio, preto, CTA com foto).
A v2 (foto no alto + faixa preta, 10 fotos) está em instagram/_v2 e imagens/_v2; o build dela em _scripts/build-v2.py.
Fotos do acervo: DSCF3116 (capa; a DSCF3105 ficou com o J489), 0022_v2 (slide 8, telão GESTOR), MBV-TATSUOAC-227 (CTA).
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
 1: ("photo", ("DSCF3116", .45, .42, 1.1),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 44%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 69%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:240px">'
     '<div class="w7" style="font-size:46px;color:#E6E6E6">Estudei até os 15 anos.<br>O meu maior prejuízo<br>não foi crise nenhuma.</div>'
     '<div class="w9" style="font-size:64px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">Foi demorar pra</span><br><span class="hl">aprender gestão.</span></div></div>'
     '<div class="b" style="right:100px;bottom:80px;width:600px"><div class="note">Passa pro<br><span class="r">lado.</span> →</div></div>'),
 2: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Eu saí da feira,<br>limpando peixe de madrugada.</div>'
     '<div class="w9" style="font-size:64px;margin-top:40px;line-height:1.4"><span class="hl">Foi vendendo que eu</span><br><span class="hl">virei empresário.</span></div>')),
 3: ("doc", None, None,
     '<div class="t">Em 1997 eu abri o meu<br><span class="n">escritório em Rio Preto.</span></div>'
     + li("600 reais de aluguel") + li("quem vendia era eu") + li("a Regina, minha esposa, atendia o telefone e cuidava do resto") ),
 4: ("doc", None, None,
     '<div class="t">Eu era um<br><span class="n">vendedor excepcional.</span></div>'
     '<div class="p">A empresa faturava muito.</div>'
     '<div class="pk" style="font-size:46px;margin-top:34px"><span class="hl">E perdia muito.</span></div>'
     '<div class="ft">E eu não entendia por quê.</div>'),
 5: ("doc", None, None,
     '<div class="t">Porque eu era um<br><span class="n">analfabeto empresarial.</span></div>'
     '<div class="p">Todo problema de gestão eu resolvia do mesmo jeito:</div>'
     '<div class="pk" style="font-size:46px;margin-top:34px"><span class="hl">vendendo mais.</span></div>'),
 6: ("doc", None, None,
     '<div class="t">Gastar tempo e dinheiro<br><span class="n">aprendendo gestão?</span></div>'
     '<div class="p">Pra mim, o que resolvia era vender.</div>'
     '<div class="pk" style="font-size:44px;margin-top:34px">Tomava dois gols,<br><span class="hl">saía pra fazer dois.</span></div>'),
 7: ("doc", None, None,
     '<div class="t">Até que eu fui aprender.</div>'
     '<div class="pk" style="font-size:44px;margin-top:20px">O moleque que estudou até os 15<br><span class="hl">foi fazer MBA na FGV.</span></div>'),
 8: ("photo", ("0022_v2", .30, .55, 1.0),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 42%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 70%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:150px">'
     '<div class="w7" style="font-size:48px;color:#E6E6E6">Foi ali que eu entendi:</div>'
     '<div class="w9" style="font-size:56px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">vendedor e empresário</span><br><span class="hl">são profissões diferentes.</span></div>'
     '<div class="w5" style="font-size:30px;margin-top:34px;color:#CFCFCF">O vendedor resolve tudo vendendo.<br>O empresário cuida do lucro, do crescimento e da cultura.</div></div>'),
 9: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:48px">Se eu soubesse lá atrás<br>o que eu ensino hoje,</div>'
     '<div class="w9" style="font-size:62px;margin-top:40px;line-height:1.4"><span class="hl">eu teria acumulado 10,</span><br><span class="hl">talvez 100 vezes mais.</span></div>'
     '<div class="w5" style="font-size:40px;margin-top:40px">Esse foi o preço de achar<br>que aprender era gasto.</div>')),
 10: ("doc", None, None,
     '<div class="t">Dono gasta com carro novo,<br><span class="n">com escritório bonito.</span></div>'
     '<div class="p">E economiza justo no que faz a empresa dar dinheiro:</div>'
     '<div class="pk" style="font-size:46px;margin-top:34px"><span class="hl">aprender a ser empresário.</span></div>'),
 11: ("photo", ("MBV-TATSUOAC-227", .55, .52, 1.3),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 36%", "rgba(11,11,11,.85) 50%", "rgba(11,11,11,1) 58%"),
     '<div class="b" style="left:110px;right:110px;bottom:150px;text-align:center">'
     '<div class="w7" style="font-size:38px">Tudo o que eu levei 29 anos pra aprender<br>está no MBV, o meu treinamento<br>de gestão pra donos de PME.</div>'
     '<div style="margin-top:46px;font-weight:700;font-size:46px">Comenta <span class="hla" style="font-size:60px;line-height:1.25;vertical-align:middle">EMPRESARIO</span></div>'
     '<div class="w5" style="margin-top:14px;font-size:30px">que eu te mostro como deixar de resolver tudo<br>vendendo e começar a pensar como dono.</div></div>'),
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
