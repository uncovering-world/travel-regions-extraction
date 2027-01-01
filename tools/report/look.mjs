// Open a built report in Chrome, use it as a reader does, and say what is wrong.
//   node tools/report/look.mjs [report.html] [folder for pictures]
// Checks: no script error; every land opens with a card that has no "undefined"; the map shows the land that was asked for; nothing
// is wider than the window at 1400, 720 and 360 px; both languages and themes. Pictures are for the eye: open them.
import { spawn } from 'node:child_process'
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
const here = dirname(fileURLToPath(import.meta.url))
const file = resolve(process.argv[2] || join(here, 'out/report.html')), shots = resolve(process.argv[3] || join(here, 'out/pictures'))
mkdirSync(shots, { recursive: true })
const home = mkdtempSync(join(tmpdir(), 'look-'))
const chrome = spawn(process.env.CHROME || 'google-chrome', ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${home}`, '--no-first-run', '--hide-scrollbars', 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] })
const wrong = []
try {
  const address = await new Promise((ok, no) => { let s = ''; chrome.stderr.on('data', d => { s += d; const m = s.match(/ws:\/\/\S+/); if (m) ok(m[0]) }); chrome.on('error', no); setTimeout(() => no(new Error('Chrome did not start')), 15000) })
  const ws = new WebSocket(address), wait = new Map(); let n = 0, session
  await new Promise(ok => ws.onopen = ok)
  const send = (method, params = {}) => new Promise((ok, no) => { wait.set(++n, [ok, no]); ws.send(JSON.stringify({ id: n, method, params, sessionId: session })) })
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { const [ok, no] = wait.get(m.id); m.error ? no(new Error(m.error.message)) : ok(m.result) } else if (m.method === 'Runtime.exceptionThrown') wrong.push('script error: ' + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text)) }
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' })
  session = (await send('Target.attachToTarget', { targetId, flatten: true })).sessionId
  await send('Runtime.enable'); await send('Page.enable')
  const run = async code => {
    const r = await send('Runtime.evaluate', { expression: code, returnByValue: true, awaitPromise: true })
    if (r.exceptionDetails) throw new Error(`${r.exceptionDetails.exception?.description || r.exceptionDetails.text} in ${code.slice(0, 80)}`)
    return r.result.value
  }
  const size = (width, height) => send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: width < 800 })
  const theme = value => send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value }] })
  const picture = async (name, all) => writeFileSync(join(shots, name + '.png'), Buffer.from((await send('Page.captureScreenshot', { captureBeyondViewport: !!all })).data, 'base64'))
  const still = () => run('new Promise(r => setTimeout(r, 350))')
  await size(1400, 900); await theme('light')
  await send('Page.navigate', { url: pathToFileURL(file).href }); await still()
  for (let i = 0; i < 40 && !await run('document.readyState === "complete" && !!document.title'); i++) await still()
  if (await run('document.getElementById("report").hidden')) {
    await picture('reader')
    const empty = await run(`document.getElementById('done').click(); document.getElementById('report').hidden`)
    if (!empty) wrong.push('the answers open before the reader has answered')
    await run(`document.querySelectorAll('#reader input, #reader textarea').forEach(e => { e.value = 'test'; e.dispatchEvent(new Event('input', { bubbles: true })) }); document.getElementById('done').click()`)
    await still(); await picture('reader-answers')
    if (await run('document.getElementById("report").hidden')) wrong.push('the map stays closed after the last answer')
  }
  for (const lang of ['en', 'ru']) {
    await run(`document.getElementById('lang-${lang}').click()`)
    const bad = await run(`[...document.querySelectorAll('#list [data-id]')].filter(b => { b.click(); const t = document.getElementById('card').innerText; document.querySelectorAll('#card .years button').forEach(y => y.click()); return !t.trim() || /undefined|NaN|\\{\\w+\\}/.test(document.getElementById('card').innerHTML) }).map(b => b.dataset.id)`)
    if (bad.length) wrong.push(`${lang}: cards with a hole: ${bad}`)
    const hole = await run(`/undefined|NaN|\\{\\w+\\}/.exec(document.getElementById('report').innerText)?.[0]`)
    if (hole) wrong.push(`${lang}: the page shows ${hole}`)
    for (const width of [1400, 720, 360]) {
      await size(width, 800); await still()
      const over = await run(`[document.documentElement.scrollWidth, [...document.querySelectorAll('main *, header *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1 && !e.closest('.scroll')).slice(0, 3).map(e => e.tagName + '.' + e.className)]`)
      if (over[0] > width || over[1].length) wrong.push(`${lang}, ${width} px: wider than the window: ${over}`)
    }
    await size(1400, 900)
  }
  for (const [land, mode, eyes] of [['area-crimea', 'light', ''], ['area-golan-heights', 'dark', ''], ['area-kosovo', 'light', 'RS']]) {
    await theme(mode); await run(`location.hash = '${land}'; { const e = document.getElementById('eyes'); e.value = '${eyes}'; e.dispatchEvent(new Event('change')) }`)
    await still()
    const title = await run(`document.getElementById('map').scrollIntoView({ behavior: 'instant' }); document.querySelector('#card h2').textContent`), asked = await run(`[...document.querySelectorAll('#list [data-id]')].find(b => b.dataset.id.replace('/', '-') === '${land}')?.textContent`)
    if (title !== asked) wrong.push(`asked for ${land}, the card shows ${title}`)
    await still(); await picture(land)
  }
  await run(`document.getElementById('home').click(); document.getElementById('check').scrollIntoView({ behavior: 'instant' })`); await theme('light'); await still(); await picture('check')
  await size(360, 800); await run(`document.getElementById('card').scrollIntoView({ behavior: 'instant' })`); await still(); await picture('phone')
  ws.close()
} finally { chrome.kill(); await new Promise(r => chrome.exitCode === null ? chrome.once('exit', r) : r()); rmSync(home, { recursive: true, force: true, maxRetries: 5 }) }
wrong.forEach(w => console.log(w))
console.log(wrong.length ? `${wrong.length} faults` : 'no faults', '- pictures in', shots)
process.exit(wrong.length ? 1 : 0)
