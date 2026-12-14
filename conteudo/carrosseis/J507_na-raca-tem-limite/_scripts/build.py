#!/usr/bin/env python3
"""J507 v1 (14/12): releitura com outras palavras do carrossel de 12/04/2026 ("Todo empreendedor começa assim", DXCN_XpEeCc, 52 mil views),
no formato do J505/J506 (capa com foto + bilhete, preto, bloco de notas, foto no meio, preto, CTA com foto).
Fotos: 0023_v2 (capa, na frente do slide "Dois tipos de empresário: EMPREENDEDOR"), MBV-TATSUOAC-335 (slide 6, mão na cabeça), mbv-ultimo-recebido-2026-11-03_03 (CTA)."""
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
 1: ("photo", ("0023_v2", .466, .53, 1.3),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 44%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 69%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:240px">'
     '<div class="w7" style="font-size:46px;color:#E6E6E6">Todo empresário que eu conheço<br>começou do mesmo jeito:</div>'
     '<div class="w9" style="font-size:62px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">fazendo tudo</span><br><span class="hl">no braço.</span></div></div>'
     '<div class="b" style="right:100px;bottom:80px;width:600px"><div class="note">E um dia<br><span class="r">trava.</span> →</div></div>'),
 2: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Sem estrutura.<br>Sem direção.</div>'
     '<div class="w9" style="font-size:60px;margin-top:40px;line-height:1.4"><span class="hl">Na força do instinto</span><br><span class="hl">e da necessidade.</span></div>')),
 3: ("doc", None, None,
     '<div class="t">Vendendo, resolvendo,<br><span class="n">apagando incêndio.</span></div>'
     '<div class="p">Foi assim que você chegou até aqui. E eu respeito muito isso.</div>'
     '<div class="pk" style="font-size:44px;margin-top:34px"><span class="hl">Você fez acontecer</span><br><span class="hl">na raça.</span></div>'),
 4: ("doc", None, None,
     '<div class="t">Só que a força<br><span class="n">vira limite.</span></div>'
     '<div class="p">O que te trouxe até aqui não é o que vai te levar pro próximo nível.</div>'
     '<div class="pk" style="font-size:44px;margin-top:34px">Mais braço não resolve.<br><span class="hl">O seu braço já está no máximo.</span></div>'),
 5: ("doc", None, None,
     '<div class="t">Quem continua só fazendo<br><span class="n">gira em círculo.</span></div>'
     + li("mais cliente, mais problema") + li("mais funcionário, mais incêndio") + li("mais faturamento, o mesmo aperto") +
     '<div class="ft">Roda, roda, roda<br><span class="hl">e não sai do operacional.</span></div>'),
 6: ("photo", ("MBV-TATSUOAC-335", .55, .47, 1.4),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 42%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 70%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:170px">'
     '<div class="w7" style="font-size:48px;color:#E6E6E6">Pra crescer de verdade,</div>'
     '<div class="w9" style="font-size:62px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">você precisa parar</span><br><span class="hl">de só fazer.</span></div></div>'),
 7: ("doc", None, None,
     '<div class="t">E começar<br><span class="n">a enxergar o jogo.</span></div>'
     + li("enxergar: os números da empresa") + li("decidir: com critério, não no impulso") + li("priorizar: o que mexe no resultado primeiro") +
     '<div class="ft">Menos instinto.<br><span class="hl">Mais leitura.</span></div>'),
 8: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Sem enxergar<br>o próximo passo,</div>'
     '<div class="w9" style="font-size:60px;margin-top:40px;line-height:1.4"><span class="hl">você vai girar</span><br><span class="hl">no operacional</span><br><span class="hl">a vida toda.</span></div>')),
 9: ("photo", ("mbv-ultimo-recebido-2026-11-03_03", .575, .47, 1.1),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 36%", "rgba(11,11,11,.85) 50%", "rgba(11,11,11,1) 58%"),
     '<div class="b" style="left:110px;right:110px;bottom:150px;text-align:center">'
     '<div class="w7" style="font-size:40px">Quer crescer de um jeito<br>mais estratégico e mais leve?</div>'
     '<div class="w5" style="font-size:30px;margin-top:24px">No MBV eu ensino o dono a sair do braço<br>e passar a comandar pelo número.</div>'
     '<div style="margin-top:46px;font-weight:700;font-size:46px">Comenta <span class="hla" style="font-size:64px;line-height:1.25;vertical-align:middle">LEVE</span></div>'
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
