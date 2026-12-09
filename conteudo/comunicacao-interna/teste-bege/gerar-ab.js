// Gera placa do banheiro e de porta com o fundo A e B (troca só o #F4F2EE). Uso: node gerar-ab.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'); const { pathToFileURL } = require('url');
const SRC = path.join(__dirname, '..', 'estilo-parede');
const OPC = { A: '#FFF7E8', B: '#FFF2DE' };
const PECAS = [['placa-banheiro-feminino', 210, 297], ['placas-porta/porta-banheiro-feminino', 200, 80], ['placas-porta/porta-sala-de-reuniao', 200, 80]];
(async () => {
  const b = await chromium.launch();
  for (const [op, cor] of Object.entries(OPC)) for (const [n, w, h] of PECAS) {
    const html = fs.readFileSync(path.join(SRC, n + '.html'), 'utf8').replace(/#F4F2EE/gi, cor);
    const out = path.join(__dirname, 'ab', `${op}-${path.basename(n)}`);
    fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out + '.html', html);
    const p = await b.newPage({ viewport: { width: Math.round(w * 96 / 25.4), height: Math.round(h * 96 / 25.4) } });
    await p.goto(pathToFileURL(out + '.html').href); await p.waitForSelector('body[data-ok]', { state: 'attached' });
    await p.pdf({ path: out + '.pdf', width: w + 'mm', height: h + 'mm', printBackground: true }); await p.close();
  }
  await b.close(); console.log('ok');
})();
