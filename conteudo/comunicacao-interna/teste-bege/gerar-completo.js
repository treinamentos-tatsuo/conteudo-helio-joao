// PDF completo das 14 placas estilo parede com o fundo A e com o fundo B. Uso: node gerar-completo.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'); const { pathToFileURL } = require('url');
const SRC = path.join(__dirname, '..', 'estilo-parede');
const OPC = { A: '#FFF7E8', B: '#FFF2DE' };
const ORDEM = [['placa-banheiro-feminino',210,297],['placa-banheiro-masculino',210,297],['placa-copa',200,300],['placa-sala-reuniao',200,300],
  ['placa-sala-aula',150,200],['placa-luzes-ar',100,150],['placa-buffet-banheiros',1000,250],
  ...['banheiro-masculino','banheiro-feminino','sala-de-aula','sala-de-reuniao','copa','recepcao','restrito'].map(x => [`placas-porta/porta-${x}`,200,80])];
(async () => {
  const b = await chromium.launch();
  for (const [op, cor] of Object.entries(OPC)) for (const [n, w, h] of ORDEM) {
    const html = fs.readFileSync(path.join(SRC, n + '.html'), 'utf8').replace(/#F4F2EE/gi, cor);
    const out = path.join(__dirname, 'completo', op, path.basename(n));
    fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out + '.html', html);
    const p = await b.newPage({ viewport: { width: Math.round(w * 96 / 25.4), height: Math.round(h * 96 / 25.4) } });
    await p.goto(pathToFileURL(out + '.html').href); await p.waitForSelector('body[data-ok]', { state: 'attached' });
    await p.pdf({ path: out + '.pdf', width: w + 'mm', height: h + 'mm', printBackground: true }); await p.close();
  }
  await b.close();
  fs.writeFileSync(path.join(__dirname, 'completo', 'ordem.txt'), ORDEM.map(o => path.basename(o[0])).join('\n'));
  console.log('ok');
})();
