#!/usr/bin/env python3
"""J506 v1 (14/12): releitura com outras palavras do carrossel de 15/04/2026 ("Se sua empresa é pequena", DXKY7iDERsR, 63 mil views),
no formato do J505 (capa com foto + bilhete, preto, bloco de notas, foto no meio, preto, CTA com foto).
Fotos: DSCF3122 (capa, punho fechado no painel do analfabetismo), mbv-recebido-2026-11-06_08 (slide 6, P&B, mão no peito), mbv-recebido-2026-11-06_09 (CTA)."""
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
 1: ("photo", ("DSCF3122", .575, .40, 1.2),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 44%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 69%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:240px">'
     '<div class="w7" style="font-size:46px;color:#E6E6E6">Fatura menos de<br>30 milhões por ano?<br>A sua empresa ainda é pequena.</div>'
     '<div class="w9" style="font-size:62px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">E pequena não tem</span><br><span class="hl">dinheiro pra se distrair.</span></div></div>'
     '<div class="b" style="right:100px;bottom:80px;width:600px"><div class="note">São só<br><span class="r">4 coisas.</span> →</div></div>'),
 2: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Para de colecionar<br>estratégia bonita.</div>'
     '<div class="w9" style="font-size:60px;margin-top:40px;line-height:1.4"><span class="hl">Isso massageia o ego</span><br><span class="hl">e não enche o caixa.</span></div>')),
 3: ("doc", None, None,
     '<div class="t">Tem dono que<br><span class="n">romantiza a empresa.</span></div>'
     '<div class="p">Curso novo, ferramenta nova, ideia nova toda semana. E o básico continua furado.</div>'
     '<div class="pk" style="font-size:44px;margin-top:34px">Empresa cresce com 4 coisas.<br><span class="hl">E nessa ordem.</span></div>'),
 4: ("doc", None, None,
     '<div class="t">1. Financeiro<br><span class="n">é o seu norte.</span></div>'
     + li("não sabe ler o próprio caixa?") + li("então está brincando de empresário") + li("sem número, toda decisão é chute") +
     '<div class="ft">Primeiro você enxerga.<br><span class="hl">Depois você acelera.</span></div>'),
 5: ("doc", None, None,
     '<div class="t">2. Comercial<br><span class="n">é o que paga a conta.</span></div>'
     + li("não existe empresa sem venda") + li("a venda é a primeira linha da DRE") + li("quem não paga as contas não tem futuro") +
     '<div class="ft"><span class="hl">Simples assim.</span></div>'),
 6: ("photo", ("mbv-recebido-2026-11-06_08", .44, .45, 1.15),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 42%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 70%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:170px">'
     '<div class="w7" style="font-size:48px;color:#E6E6E6">Mas venda sem gente preparada<br>não para em pé.</div>'
     '<div class="w9" style="font-size:62px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">Por isso o terceiro</span><br><span class="hl">é liderança.</span></div></div>'),
 7: ("doc", None, None,
     '<div class="t">3. Liderança<br><span class="n">é formar gente que entrega.</span></div>'
     '<div class="p">A cultura da sua empresa nasce do que você tolera e do que você exige.</div>'
     '<div class="pk" style="font-size:42px;margin-top:34px">Empresa pequena que não forma time<br><span class="hl">fica pequena pra sempre.</span></div>'),
 8: ("doc", None, None,
     '<div class="t">4. Modelo de negócio<br><span class="n">antes de expandir.</span></div>'
     + li("o seu modelo é saudável?") + li("a margem aguenta crescer?") + li("você conhece os seus números?") +
     '<div class="ft">Se a resposta for não,<br><span class="hl">arruma a casa antes de escalar.</span></div>'),
 9: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Quer lucro, crescimento<br>e previsibilidade?</div>'
     '<div class="w9" style="font-size:60px;margin-top:40px;line-height:1.4"><span class="hl">Cuida desses quatro.</span><br><span class="hl">O resto é distração</span><br><span class="hl">vendida como solução.</span></div>')),
 10: ("photo", ("mbv-recebido-2026-11-06_09", .47, .50, 1.2),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 36%", "rgba(11,11,11,.85) 50%", "rgba(11,11,11,1) 58%"),
     '<div class="b" style="left:110px;right:110px;bottom:150px;text-align:center">'
     '<div class="w7" style="font-size:40px">Empresário de verdade tem coragem<br>de encarar o que importa.</div>'
     '<div class="w5" style="font-size:30px;margin-top:24px">No MBV eu ensino o dono a arrumar financeiro,<br>comercial, liderança e modelo. Nessa ordem.</div>'
     '<div style="margin-top:46px;font-weight:700;font-size:46px">Comenta <span class="hla" style="font-size:64px;line-height:1.25;vertical-align:middle">FOCO</span></div>'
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
