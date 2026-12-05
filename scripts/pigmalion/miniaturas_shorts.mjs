// Miniaturas diseñadas de los 3 shorts del video 7 (1080×1920, JPG) → entregas/07-el-efecto-pigmalion/video/short_0N_miniatura.jpg
// Uso: node scripts/dedicas/miniaturas_shorts.mjs [carpeta] [estilo]   (estilo: collage, el de ahora; anterior, el de antes)
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition, openBrowser} from '@remotion/renderer';
import path from 'node:path';
const out = process.argv[2] ?? 'entregas/07-el-efecto-pigmalion/video';
const pre = (process.argv[3] ?? 'collage') === 'collage' ? 'ElEfectoPigmalionCollageMiniaturaShort' : 'ElEfectoPigmalionCollageMiniaturaShort';
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
const browser = await openBrowser('chrome', {browserExecutable: '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'});
for (const n of [1, 2, 3]) {
  const composition = await selectComposition({serveUrl, id: `${pre}${n}`, puppeteerInstance: browser});
  await renderStill({composition, serveUrl, output: `${out}/short_0${n}_miniatura.jpg`, frame: 0, imageFormat: 'jpeg', jpegQuality: 92, puppeteerInstance: browser, overwrite: true});
  console.log(n);
}
await browser.close({silent: true});
