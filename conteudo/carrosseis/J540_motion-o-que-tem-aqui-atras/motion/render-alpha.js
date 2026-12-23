// Uso (da raiz do repositório):
//   node render-alpha.js <cena.html> previa 0.5,1,2     -> previa/grid.jpg (sobre cinza)
//   node render-alpha.js <cena.html> video <base>       -> <base>.mov (ProRes 4444 com transparência)
//                                                         + <base>.webm (VP9 com transparência)
//                                                         + <base>-previa.mp4 (sobre cinza, só pra ver)
const path = require('path');
const fs = require('fs');
const { spawnSync } = require('child_process');
const { chromium } = require(path.resolve('node_modules/playwright'));

const FF = 'C:/Users/DELL/AppData/Local/Programs/Python/Python312/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe';
const DIR = __dirname;
const FPS = 30;
const run = a => { const r = spawnSync(FF, ['-y', '-loglevel', 'error', ...a], { stdio: 'inherit' }); if (r.status) process.exit(1); };

(async () => {
  const [html, mode, arg] = process.argv.slice(2);
  const URL = 'file:///' + path.join(DIR, html).replace(/\\/g, '/');
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto(URL);
  await page.evaluate(() => document.fonts.ready);
  const stage = await page.$('#stage');
  const frames = path.join(DIR, '_frames');
  fs.rmSync(frames, { recursive: true, force: true });
  fs.mkdirSync(frames, { recursive: true });

  const ts = mode === 'previa' ? arg.split(',').map(Number)
    : [...Array(Math.round((await page.evaluate(() => window.TOTAL)) * FPS)).keys()].map(i => i / FPS);
  for (let i = 0; i < ts.length; i++) {
    await page.evaluate(t => renderAt(t), ts[i]);
    await stage.screenshot({ path: path.join(frames, `f${String(i).padStart(4, '0')}.png`), omitBackground: true });
  }
  await browser.close();
  const src = ['-framerate', String(FPS), '-i', path.join(frames, 'f%04d.png')];
  const gray = ['-f', 'lavfi', '-i', 'color=c=0x7a7a7a:s=1080x1920:r=30'];

  if (mode === 'previa') {
    const out = path.join(DIR, 'previa'); fs.mkdirSync(out, { recursive: true });
    const cols = Math.min(ts.length, 6), rows = Math.ceil(ts.length / cols);
    run([...gray, ...src, '-filter_complex', `[0][1]overlay=shortest=1,scale=300:-1,tile=${cols}x${rows}:padding=6`, '-frames:v', '1', path.join(out, 'grid.jpg')]);
    console.log('ok', path.join(out, 'grid.jpg'));
  } else {
    run([...src, '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', '-alpha_bits', '16', arg + '.mov']);
    run([...src, '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '0', '-crf', '20', '-row-mt', '1', arg + '.webm']);
    run([...gray, ...src, '-filter_complex', '[0][1]overlay=shortest=1', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-movflags', '+faststart', arg + '-previa.mp4']);
    console.log('ok', arg);
  }
  fs.rmSync(frames, { recursive: true, force: true });
})();
