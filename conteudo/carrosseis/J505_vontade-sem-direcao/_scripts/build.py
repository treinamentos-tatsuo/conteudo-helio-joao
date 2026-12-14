#!/usr/bin/env python3
"""J505 v1 (14/12): releitura com outras palavras do carrossel de 25/04/2026 ("A vontade come o talento no café da manhã",
DXkNXoGkbDn, 329 mil views), no formato do J489/J492 (capa com foto + bilhete, preto, bloco de notas, foto no meio, preto, CTA com foto).
Fotos: mbv-recebido-2026-11-06_13 (capa), mbv-recebido-2026-11-06_12 (slide 6, apontando pro gráfico), mbv-ultimo-recebido-2026-11-03_02 (CTA)."""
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
 1: ("photo", ("mbv-recebido-2026-11-06_13", .44, .67, 1.25),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 44%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 69%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:240px">'
     '<div class="w7" style="font-size:46px;color:#E6E6E6">Você conhece gente brilhante<br>parada no mesmo lugar<br>há dez anos.</div>'
     '<div class="w9" style="font-size:62px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">Talento sozinho</span><br><span class="hl">não paga boleto.</span></div></div>'
     '<div class="b" style="right:100px;bottom:80px;width:600px"><div class="note">Falta outra<br><span class="r">coisa.</span> →</div></div>'),
 2: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Talento parado<br>vira vaidade.</div>'
     '<div class="w9" style="font-size:60px;margin-top:40px;line-height:1.4"><span class="hl">Muita ideia,</span><br><span class="hl">muito discurso</span><br><span class="hl">e nenhuma entrega.</span></div>')),
 3: ("doc", None, None,
     '<div class="t">O talentoso espera<br><span class="n">a hora certa.</span></div>'
     '<div class="p">Planeja, ajusta, refaz o plano. Quer o cenário perfeito pra começar.</div>'
     '<div class="pk" style="font-size:44px;margin-top:34px"><span class="hl">E o cenário perfeito</span><br><span class="hl">nunca chega.</span></div>'),
 4: ("doc", None, None,
     '<div class="t">Enquanto isso,<br><span class="n">o constante já foi.</span></div>'
     '<div class="p">Fez o básico hoje. Repetiu amanhã. Repetiu depois de amanhã.</div>'
     '<div class="pk" style="font-size:42px;margin-top:34px">Quando o talentoso resolve começar,<br><span class="hl">o outro está dez passos na frente.</span></div>'),
 5: ("doc", None, None,
     '<div class="t">Dentro da empresa<br><span class="n">é igualzinho.</span></div>'
     + li("o vendedor que fala bonito e não bate meta") + li("o gerente cheio de ideia que não sai do papel") + li("o inteligente que só entrega quando quer") +
     '<div class="ft">Gênio que não aparece todo dia<br><span class="hl">não segura empresa de pé.</span></div>'),
 6: ("photo", ("mbv-recebido-2026-11-06_12", .50, .53, 1.0),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 42%", "rgba(11,11,11,.85) 58%", "rgba(11,11,11,.98) 70%"),
     '<div class="b sh" style="left:100px;right:100px;bottom:170px">'
     '<div class="w7" style="font-size:48px;color:#E6E6E6">Não é sobre ser<br>o mais esperto da sala.</div>'
     '<div class="w9" style="font-size:62px;margin-top:30px;line-height:1.35;text-shadow:none"><span class="hl">É sobre aparecer</span><br><span class="hl">todo santo dia.</span></div></div>'),
 7: ("doc", None, None,
     '<div class="t">Mas só vontade<br><span class="n">também não basta.</span></div>'
     '<div class="p">Tem dono que rala de sol a sol e fecha o ano do mesmo tamanho que abriu.</div>'
     '<div class="pk" style="font-size:44px;margin-top:34px">Vontade é combustível.<br><span class="hl">Não é direção.</span></div>'),
 8: ("doc", None, None,
     '<div class="t">O que faz crescer<br><span class="n">é vontade com método.</span></div>'
     + li("direção: a meta e o número que você persegue") + li("método: a rotina que se repete todo dia") + li("cobrança: alguém conferindo se aconteceu") +
     '<div class="ft">Querência com método<br><span class="hl">passa por cima de</span><br><span class="hl">qualquer talento acomodado.</span></div>'),
 9: ("plain", None, None, PRETO(
     '<div class="w7" style="font-size:52px">Para de esperar<br>ficar perfeito.</div>'
     '<div class="w9" style="font-size:60px;margin-top:40px;line-height:1.4"><span class="hl">Constância ganha</span><br><span class="hl">de genialidade.</span></div>')),
 10: ("photo", ("mbv-ultimo-recebido-2026-11-03_02", .57, .52, 1.1),
     lg("rgba(11,11,11,0) 0%", "rgba(11,11,11,0) 36%", "rgba(11,11,11,.85) 50%", "rgba(11,11,11,1) 58%"),
     '<div class="b" style="left:110px;right:110px;bottom:150px;text-align:center">'
     '<div class="w7" style="font-size:40px">Quer uma empresa que anda<br>no método, e não no talento de um?</div>'
     '<div class="w5" style="font-size:30px;margin-top:24px">No MBV eu ensino o dono a dar direção<br>e montar a rotina que faz o time entregar.</div>'
     '<div style="margin-top:46px;font-weight:700;font-size:46px">Comenta <span class="hla" style="font-size:64px;line-height:1.25;vertical-align:middle">METODO</span></div>'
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
