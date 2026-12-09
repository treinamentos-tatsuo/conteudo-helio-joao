// Folha de teste de bege pra impressão digital CMYK. Uso: node gerar-teste.js
const { chromium } = require('playwright');
const path = require('path');
const { pathToFileURL } = require('url');
const fs = require('fs');
// [nome, CMYK pensado pra gráfica, RGB equivalente]
const OPC = [
  ['ATUAL', 'C0 M1 Y2 K4', '#F4F2EE'],
  ['A · leve', 'C0 M3 Y9 K0', '#FFF7E8'],
  ['B · areia', 'C0 M5 Y13 K0', '#FFF2DE'],
  ['C · creme', 'C0 M7 Y17 K1', '#FCEDD6'],
  ['D · papel antigo', 'C0 M9 Y21 K2', '#FAE8CC'],
  ['E · bege quente', 'C0 M11 Y24 K3', '#F7E1C1'],
];
const card = ([n, cmyk, hex]) => `<div class="c" style="background:${hex}">
  <svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="84" fill="none" stroke="#9E9892" stroke-opacity=".3" stroke-width="10"/></svg>
  <div class="t">ATENÇÃO</div><div class="r"></div>
  <div class="l">Não suba no vaso sanitário</div><div class="cur">outras pessoas</div>
  <div class="id"><b>${n}</b><span>${cmyk}</span><span>${hex}</span></div></div>`;
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Great+Vibes&family=Lato:wght@400;700&family=Poppins:wght@600;700&display=swap" rel="stylesheet">
<style>@page{size:210mm 297mm;margin:0} html,body{width:210mm;height:297mm;margin:0;overflow:hidden;background:#fff;font-family:Lato}
h1{font:700 4.2mm Poppins;letter-spacing:.2em;margin:9mm 10mm 2mm;color:#3B3A3A} p{margin:0 10mm 5mm;font-size:3.2mm;color:#555}
.g{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin:0 10mm}
.c{position:relative;height:78mm;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#3B3A3A}
.c svg{position:absolute;width:80mm;height:80mm;left:-10mm;top:6mm}
.t{position:relative;font:400 15mm/1 Anton;letter-spacing:.02em}.r{position:relative;width:12mm;height:.5mm;background:#8E2B2F;margin:3mm 0}
.l{position:relative;font-size:4.2mm}.cur{position:relative;font:9mm Great Vibes;color:#8E2B2F}
.id{position:absolute;bottom:3mm;left:4mm;right:4mm;display:flex;gap:4mm;font:600 2.8mm Poppins;color:#3B3A3A}.id b{font-weight:700}
</style></head><body><h1>TESTE DE BEGE · PLACAS ESTILO PAREDE</h1>
<p>Imprimir esta folha na mesma gráfica e no mesmo papel das placas. Escolher pela folha impressa, não pela tela.</p>
<div class="g">${OPC.map(card).join('')}</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script></body></html>`;
(async () => {
  const f = path.join(__dirname, 'teste-bege.html'); fs.writeFileSync(f, html);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(pathToFileURL(f).href); await p.waitForSelector('body[data-ok]', { state: 'attached' });
  await p.pdf({ path: path.join(__dirname, 'teste-bege.pdf'), width: '210mm', height: '297mm', printBackground: true });
  await b.close(); console.log('ok');
})();
