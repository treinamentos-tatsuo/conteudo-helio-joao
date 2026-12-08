#!/usr/bin/env python3
"""J474: layout no estilo do modelo (foto no alto, faixa preta embaixo, texto sans grande, trecho sublinhado em vermelho)."""
import pathlib
SCR=pathlib.Path(__file__).parent; OUT=SCR.parent/"instagram"; OUT.mkdir(exist_ok=True)
HEAD="""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,500;0,800;1,700&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;background:#0B0B0B;font-family:'Inter',sans-serif;color:#fff}
.ph{position:absolute;top:0;left:0;width:100%;height:%PH%px;object-fit:cover;object-position:%POS%;%FILT%}
.fade{position:absolute;left:0;width:100%;top:%FT%px;height:260px;background:linear-gradient(to bottom,rgba(11,11,11,0),#0B0B0B 85%)}
.txt{position:absolute;left:80px;right:80px;bottom:%BOT%px}
.h{font-weight:800;font-size:%FS%px;line-height:1.16;letter-spacing:-1px}
.u{text-decoration:underline;text-decoration-color:#A91C20;text-decoration-thickness:7px;text-underline-offset:10px}
.p{font-weight:500;font-size:%PS%px;line-height:1.3;margin-top:26px;color:#EDEDED}
.p i{font-weight:700;font-style:italic;color:#fff}
.pass{font-weight:700;font-style:italic;font-size:40px;margin-top:30px}
.tag{position:absolute;bottom:34px;width:100%;text-align:center;font-size:22px;color:#9a9a9a}
.cta{position:absolute;left:90px;right:90px;top:430px}
.cta .big{font-weight:800;font-size:120px;line-height:1.05;letter-spacing:-2px}
</style></head><body>"""
def slide(n,h,p="",fs=64,ps=38,ph=820,bot=110,pos="center 22%",passa=False):
    css=HEAD.replace('%PH%',str(ph)).replace('%POS%',pos).replace('%FT%',str(ph-260)).replace('%BOT%',str(bot)).replace('%FS%',str(fs)).replace('%PS%',str(ps)).replace('%FILT%','' if n==1 else 'filter:grayscale(1) contrast(1.08)')
    body=f'<div class="slide"><img class="ph" src="../imagens/img-{n:02d}.png"><div class="fade"></div><div class="txt"><div class="h">{h}</div>'
    if p: body+=f'<div class="p">{p}</div>'
    if passa: body+='<div class="pass">Passa pro lado →</div>'
    body+='</div><div class="tag">@helio.tatsuo</div></div></body></html>'
    (OUT/f"slide-{n:02d}.html").write_text(css+body,encoding='utf-8'); print(f"slide-{n:02d}.html")
U=lambda s:f'<span class="u">{s}</span>'
slide(1,f'Estudei até os 15 anos. O meu maior prejuízo não foi crise nenhuma. {U("Foi demorar pra aprender gestão.")}',fs=66,ph=760,bot=100,passa=True)
slide(2,f'Eu saí da feira, {U("limpando peixe de madrugada.")}','Foi vendendo que eu <i>virei empresário.</i>',pos='center 10%',ph=900)
slide(3,f'Em 1997 eu abri o meu escritório em Rio Preto. {U("600 reais de aluguel.")}','Quem vendia era eu. <i>A Regina, minha esposa, atendia o telefone e cuidava do resto.</i>',fs=60)
slide(4,f'Eu era um vendedor excepcional. {U("A empresa faturava muito. E perdia muito.")}','E eu não entendia <i>por quê.</i>')
slide(5,f'Porque eu era um {U("analfabeto empresarial.")}','Todo problema de gestão eu resolvia do mesmo jeito: <i>vendendo mais.</i>')
slide(6,f'Gastar tempo e dinheiro {U("aprendendo gestão?")}','Pra mim, o que resolvia era vender. <i>Tomava dois gols, saía pra fazer dois.</i>')
slide(7,f'Até que eu fui aprender.','O moleque que estudou até os 15 <i>foi fazer MBA na FGV.</i>')
slide(8,f'Foi ali que eu entendi: {U("vendedor e empresário são profissões diferentes.")}','O vendedor resolve tudo vendendo. <i>O empresário cuida do lucro, do crescimento e da cultura.</i>',fs=60)
slide(9,f'Se eu soubesse lá atrás o que eu ensino hoje, {U("eu teria acumulado 10, talvez 100 vezes mais.")}','Esse foi o preço de achar que <i>aprender era gasto.</i>',fs=58)
slide(10,f'Dono gasta com carro novo. E economiza justo em {U("aprender a ser empresário.")}','Tudo o que eu levei 29 anos pra aprender está no MBV, <i>o meu treinamento de gestão pra donos de PME.</i>',fs=60,ph=760)
(OUT/"slide-11.html").write_text(HEAD.replace('%PH%','0').replace('%POS%','center').replace('%FT%','0').replace('%BOT%','0').replace('%FS%','60').replace('%PS%','42')+
 f'<div class="slide"><div class="cta"><div class="big">Comenta<br>{U("EMPRESARIO")}</div><div class="p" style="margin-top:40px">que eu te mostro como deixar de resolver tudo vendendo <i>e começar a pensar como dono.</i></div></div><div class="tag">@helio.tatsuo</div></div></body></html>',encoding='utf-8')
