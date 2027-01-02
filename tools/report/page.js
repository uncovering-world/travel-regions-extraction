{
const D = JSON.parse(document.getElementById('d').textContent), L = JSON.parse(document.getElementById('l').textContent)
const $ = id => document.getElementById(id), by = new Map(D.t.map(t => [t.id, t]))
const keep = { get(k) { try { return localStorage.getItem(k) } catch { return null } }, set(k, v) { try { localStorage.setItem(k, v) } catch {} }, works() { try { localStorage.setItem('try', '1'); return localStorage.getItem('try') === '1' } catch { return false } } }
let lang = keep.get('lang') || D.lang || (navigator.language.startsWith('ru') ? 'ru' : 'en'), eyes = '', chosen = '', regions
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';')
const num = n => Number(n).toLocaleString(lang)
const T = (k, v = {}) => D.texts[k][lang === 'ru' ? 0 : 1].replace(/\{(\w+)\}/g, (_, x) => v[x])
const lines = k => T(k, { u: unchecked }).split('\n').map(x => `<li>${esc(x)}</li>`).join('')
const unchecked = D.special.filter(s => s.why.startsWith('not checked')).length
const ISO_ALSO = { EH: ['Западная Сахара', 'Western Sahara'], XK: ['Косово', 'Kosovo'] }
const name = id => {
  if (!id) return T('no_single')
  const t = by.get(id)
  if (t && id.length > 2) return lang === 'ru' ? t.ru : t.en
  if (ISO_ALSO[id]) return ISO_ALSO[id][lang === 'ru' ? 0 : 1]
  if (id.length === 2) try { return regions.of(id) } catch {}
  return t ? t.en : id.replace('area/', '')
}
// who runs a land; for an entry of ISO the state it belongs to, which is the party that answers with the entry itself
const runner = t => t.id.length === 2 ? t.views?.find(v => v[1] === t.id && v[2] === 'party')?.[0] || t.id : t.run
const size = n => n < 10 ? num(n) : num(Math.round(n))
const link = (i, text) => /^https?:/.test(D.links[i] || '') ? `<a href="${esc(D.links[i])}" target="_blank" rel="noopener">${esc(text)}</a>` : ''
const same = (a, b) => a.replace('area/', '').toLowerCase() === b.replace('area/', '').toLowerCase() || (a + b).includes('XK') && (a + b).includes('area/kosovo')
const open = D.t.filter(t => t.views), byName = (a, b) => name(a.id).localeCompare(name(b.id), lang)
const kind = t => !t.views ? 'ordinary' : t.rule === 'R052' || t.rule === 'R058' ? 'zone' : 'disputed'
const LAST = +D.edition.cutoff.slice(0, 4)

// What a state says: for the holder, for a claimant, or not known.
const sideOf = (t, c) => t.id.length === 2 && c === t.id ? 'holder' : t.run && same(c, t.run) ? 'holder' : 'claimant'
const answers = t => {
  const out = new Map()
  for (const v of t.views) { const k = v[1]; out.has(k) || out.set(k, []); out.get(k).push(v) }
  return [...out].sort((a, b) => (sideOf(t, b[0]) === 'holder') - (sideOf(t, a[0]) === 'holder') || b[1].length - a[1].length)
}
const owner = (t, c) => name(sideOf(t, c) === 'holder' ? runner(t) : c)
const STATES = [...new Set(open.flatMap(t => t.views.map(v => v[0])))]
const bar = t => {
  const a = answers(t), known = a.reduce((n, x) => n + x[1].length, 0)
  const part = (n, c, s) => n ? `<i style="flex:${n};--c:var(--${c})" title="${esc(s)}"></i>` : ''
  return `<div class="share">${a.map(([c, v]) => part(v.length, sideOf(t, c) === 'holder' ? 'holder' : 'dispute', `${owner(t, c)}: ${v.length}`)).join('')}${part(Math.max(0, STATES.length - known), 'unknown', T('say_unknown', { n: STATES.length - known }))}</div>`
}

// The card of a land
const quoteBox = s => `<blockquote><p><b>${esc(s[1])}</b> ${esc(s[2])}${s[6] ? '' : ` (${T('not_counted')})`}</p><p>${esc(s[3])}</p>${s[4] ? `<q>${esc(s[4])}</q>` : ''}<p>${link(s[5], T('source'))}</p></blockquote>`
function card(id) {
  const t = by.get(id), box = $('card')
  if (!t) return
  let h = `<h2>${esc(name(id))}</h2>`
  if (!t.views) h += `<p>${T('ordinary')}</p><p>${T('own_entry')}</p><p class="small">${size(t.km2)} ${T('km2')}</p>`
  else {
    const why = t.rule === 'R045' ? 'own_entry' : t.rule === 'R052' ? 'why_zone' : t.rule === 'R058' ? 'why_free' : 'why_claim'
    h += `<dl><dt>${T('run_by')}</dt><dd>${esc(name(runner(t)))}</dd><dt>${T('claimed_by')}</dt><dd>${esc(t.claims.map(name).join(', ') || T('none_claims'))}</dd></dl>`
    h += `<p>${T(why)}</p><p class="small">${size(t.km2)} ${T('km2')}</p>`
    if (t.claims.length) {
      h += `<h3>${T('when')}</h3>`
      if (t.steps.length) {
        const ys = Array.from({ length: 10 }, (_, i) => LAST - 9 + i)
        h += `<div class="years"><span></span>${ys.map(y => `<span>${String(y).slice(2)}</span>`).join('')}`
        for (const c of t.claims) {
          const mine = t.steps.filter(s => same(s[0], c))
          if (mine.length) h += `<b>${esc(name(c))}</b>` + ys.map(y => mine.some(s => s[6] && +s[1].slice(0, 4) === y) ? `<button type="button" data-c="${esc(c)}" data-y="${y}" aria-pressed="false" aria-label="${esc(name(c))}, ${y}"></button>` : '<u></u>').join('')
        }
        h += `</div><p class="small">${T('when_note')}</p><div id="said"></div><details><summary>${T('all_steps', { n: t.steps.length })}</summary>${t.steps.map(s => quoteBox([s[0], `${name(s[0])}, ${s[1]}`, ...s.slice(2)])).join('')}</details>`
      } else h += `<p class="small">${T('no_steps')}</p>`
    }
    if (t.views.length) {
      const a = answers(t), known = new Set(t.views.map(v => v[0])), none = STATES.filter(s => !known.has(s))
      h += `<h3>${T('states_say')}</h3>${bar(t)}`
      for (const [c, v] of a) h += `<details><summary><i class="dot" style="--c:var(--${sideOf(t, c) === 'holder' ? 'holder' : 'dispute'})"></i>${esc(T('say_for', { n: v.length, who: owner(t, c) }))}</summary><ul class="who">${v.slice().sort((x, y) => name(x[0]).localeCompare(name(y[0]), lang)).map(x => `<li>${esc(name(x[0]))}<br><small>${esc(T('b_' + x[2]))} ${link(x[3], T('source'))}</small></li>`).join('')}</ul></details>`
      if (none.length) h += `<details><summary><i class="dot" style="--c:var(--unknown)"></i>${T('say_unknown', { n: none.length })}</summary><p class="small">${none.map(name).sort((x, y) => x.localeCompare(y, lang)).map(esc).join(', ')}</p></details>`
    }
    if (t.facts.length) h += `<h3>${T('sources')}</h3><p class="small">${T('sources_note')}</p>` + t.facts.map(f => `<details><summary>${T('f_' + f[0])}</summary><p>${esc(f[1])}</p>${f[2] ? `<blockquote><q>${esc(f[2])}</q></blockquote>` : ''}<p>${link(f[3], T('source'))}</p></details>`).join('')
    const g = t.again
    h += `<p class="small">${!g ? T('again_none') : g.differ ? T('again_bad', { n: num(g.differ), m: num(g.differ + (g.equal || 0)) }) : T('again_ok', { n: num(g.equal) })}</p>`
  }
  box.innerHTML = h
  box.scrollTop = 0
  box.querySelectorAll('.years button').forEach(b => b.onclick = () => {
    const was = b.ariaPressed === 'true'
    box.querySelectorAll('.years button').forEach(x => x.ariaPressed = 'false')
    b.ariaPressed = String(!was)
    $('said').innerHTML = was ? '' : t.steps.filter(s => same(s[0], b.dataset.c) && s[1].startsWith(b.dataset.y)).map(quoteBox).join('')
  })
}
function choose(id, go) {
  if (!by.has(id)) return
  chosen = id; card(id); go ? fly(id) : paint()
  history.replaceState(null, '', '#' + id.replace('/', '-'))
}

// The map: Web Mercator, every land one path
const shapes = D.t.map(t => {
  const rings = [], box = [1, 1, 0, 0]
  let big = [0, 0, 0]
  for (const poly of L[t.id]) poly.forEach((text, hole) => {
    const b = atob(text), xy = []
    let n = 0, s = 0, v = []
    for (let i = 0; i < b.length; i++) { const c = b.charCodeAt(i); n += (c & 127) * 2 ** s; s += 7; if (c < 128) { v.push(n % 2 ? -(n + 1) / 2 : n / 2); n = s = 0 } }
    let lon = 0, lat = 0, area = 0
    for (let i = 0; i < v.length; i += 2) {
      lon += v[i]; lat += v[i + 1]
      const r = Math.max(-84, Math.min(84, lat / 1e5)) * Math.PI / 180
      xy.push(lon / 36e6 + .5, .5 - Math.asinh(Math.tan(r)) / 2 / Math.PI)
    }
    const own = [1, 1, 0, 0]
    for (let i = 0, j = xy.length - 2; i < xy.length; j = i, i += 2) {
      area += xy[j] * xy[i + 1] - xy[i] * xy[j + 1]
      own[0] = Math.min(own[0], xy[i]); own[1] = Math.min(own[1], xy[i + 1]); own[2] = Math.max(own[2], xy[i]); own[3] = Math.max(own[3], xy[i + 1])
    }
    for (const k of [0, 1]) { box[k] = Math.min(box[k], own[k]); box[k + 2] = Math.max(box[k + 2], own[k + 2]) }
    if (!hole && Math.abs(area) > big[2]) big = [(own[0] + own[2]) / 2, (own[1] + own[3]) / 2, Math.abs(area), own]
    rings.push(xy)
  })
  const path = (least) => {
    const p = new Path2D()
    for (const r of rings) {
      let x = r[0], y = r[1], n = 1
      p.moveTo(x, y)
      for (let i = 2; i < r.length; i += 2) if (!least || Math.abs(r[i] - x) + Math.abs(r[i + 1] - y) > least) { x = r[i]; y = r[i + 1]; p.lineTo(x, y); n++ }
      p.closePath()
    }
    return p
  }
  return { t, box, big, size: big[2], fine: path(0), rough: path(3e-4) }
}).sort((a, b) => (a.t.views ? 1 : 0) - (b.t.views ? 1 : 0) || b.size - a.size)
const canvas = $('world'), c2 = canvas.getContext('2d')
let W = 0, H = 0, K = 1, X = 0, Y = 0, due = 0, active = false
const colour = {}
const readColours = () => { for (const k of ['land', 'edge', 'sea', 'dispute', 'zone', 'holder', 'unknown', 'ink', 'bg']) { const i = document.createElement('i'); i.style.color = `var(--${k})`; document.body.append(i); colour[k] = getComputedStyle(i).color; i.remove() } }
function fillOf(t) {
  if (!t.views) return colour.land
  if (!eyes) return kind(t) === 'zone' ? colour.zone : colour.dispute
  const v = t.views.find(v => v[0] === eyes)
  return !v ? colour.unknown : sideOf(t, v[1]) === 'holder' ? colour.holder : colour.dispute
}
const mark = s => s.t.views && Math.max(s.big[3][2] - s.big[3][0], s.big[3][3] - s.big[3][1]) * K < 11
function draw() {
  due = 0
  const r = devicePixelRatio || 1
  c2.setTransform(r, 0, 0, r, 0, 0); c2.fillStyle = colour.sea; c2.fillRect(0, 0, W, H)
  c2.setTransform(K * r, 0, 0, K * r, X * r, Y * r)
  c2.lineJoin = 'round'
  const seen = shapes.filter(s => s.box[2] * K + X > 0 && s.box[0] * K + X < W && s.box[3] * K + Y > 0 && s.box[1] * K + Y < H)
  for (const s of seen) {
    const p = K < 2500 ? s.rough : s.fine
    c2.fillStyle = fillOf(s.t); c2.fill(p, 'evenodd')
    c2.strokeStyle = colour.edge; c2.lineWidth = .7 / K; c2.stroke(p)
  }
  const s = shapes.find(s => s.t.id === chosen)
  if (s) { c2.strokeStyle = colour.ink; c2.lineWidth = 2 / K; c2.stroke(K < 2500 ? s.rough : s.fine) }
  c2.setTransform(r, 0, 0, r, 0, 0)
  for (const s of seen) if (mark(s)) {
    c2.beginPath(); c2.arc(s.big[0] * K + X, s.big[1] * K + Y, s.t.id === chosen ? 7 : 4.5, 0, 7)
    c2.fillStyle = fillOf(s.t); c2.fill(); c2.strokeStyle = s.t.id === chosen ? colour.ink : colour.bg; c2.lineWidth = 2; c2.stroke()
  }
}
const paint = () => { due ||= requestAnimationFrame(draw) }
const limit = () => { K = Math.max(Math.min(W, H * 1.15), Math.min(K, 4e6)); X = Math.min(W * .6, Math.max(W * .4 - K, X)); Y = Math.min(H * .6, Math.max(H * .4 - K, Y)) }
const zoom = (f, x = W / 2, y = H / 2) => { const k = K; K *= f; limit(); X = x - (x - X) * K / k; Y = y - (y - Y) * K / k; limit(); paint() }
const world = () => { K = Math.max(W, H * 1.3); X = (W - K) / 2; Y = H * .55 - K * .42; limit(); paint() }
function fly(id) {
  const s = shapes.find(s => s.t.id === id), b = s.big[3]
  K = Math.min(4e6, .45 * Math.min(W / Math.max(b[2] - b[0], 2e-6), H / Math.max(b[3] - b[1], 2e-6)), s.t.views ? 60000 : 30000)
  limit(); X = W / 2 - s.big[0] * K; Y = H / 2 - s.big[1] * K; paint()
}
function at(x, y) {
  let best = [14, null]
  for (const s of shapes) if (mark(s)) { const d = Math.hypot(s.big[0] * K + X - x, s.big[1] * K + Y - y); if (d < best[0]) best = [d, s.t.id] }
  if (best[1]) return best[1]
  const u = (x - X) / K, v = (y - Y) / K
  c2.setTransform(1, 0, 0, 1, 0, 0)
  for (let i = shapes.length - 1; i >= 0; i--) { const s = shapes[i]; if (u >= s.box[0] && u <= s.box[2] && v >= s.box[1] && v <= s.box[3] && c2.isPointInPath(s.fine, u, v, 'evenodd')) return s.t.id }
}
const fingers = new Map(); let moved = 0
const spot = e => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top] }
canvas.onpointerdown = e => { canvas.setPointerCapture(e.pointerId); fingers.set(e.pointerId, spot(e)); moved = 0; active = true }
canvas.onpointermove = e => {
  const [x, y] = spot(e), was = fingers.get(e.pointerId), tip = $('tip')
  if (!was) { const id = e.pointerType === 'mouse' && at(x, y); tip.hidden = !id; if (id) { tip.textContent = name(id); tip.style.left = Math.min(x + 14, W - 180) + 'px'; tip.style.top = y + 14 + 'px' } return }
  tip.hidden = true
  if (fingers.size === 2) { const o = [...fingers].find(f => f[0] !== e.pointerId)[1]; zoom(Math.hypot(x - o[0], y - o[1]) / Math.max(20, Math.hypot(was[0] - o[0], was[1] - o[1])), (x + o[0]) / 2, (y + o[1]) / 2); moved = 9 }
  else { X += x - was[0]; Y += y - was[1]; moved += Math.abs(x - was[0]) + Math.abs(y - was[1]); limit(); paint() }
  fingers.set(e.pointerId, [x, y])
}
canvas.onpointerup = e => { const s = spot(e); fingers.delete(e.pointerId); if (moved < 6) { const id = at(...s); if (id) choose(id) } }
canvas.onpointercancel = e => fingers.delete(e.pointerId)
canvas.onpointerleave = () => { $('tip').hidden = true; active = false }
canvas.addEventListener('wheel', e => { if (!active && !e.ctrlKey) return; e.preventDefault(); zoom(2 ** (-e.deltaY / (e.deltaMode ? 8 : 300)), ...spot(e)) }, { passive: false })
canvas.onkeydown = e => { const m = { ArrowLeft: [60, 0], ArrowRight: [-60, 0], ArrowUp: [0, 60], ArrowDown: [0, -60] }[e.key]; if (m) { X += m[0]; Y += m[1]; limit(); paint(); e.preventDefault() } else if (e.key === '+' || e.key === '=') zoom(1.6); else if (e.key === '-') zoom(1 / 1.6) }
$('in').onclick = () => zoom(1.8); $('out').onclick = () => zoom(1 / 1.8); $('home').onclick = world
let first = true, located = false
const sized = new ResizeObserver(() => { const r = canvas.getBoundingClientRect(); if (!r.width) return; const old = [W, H]; W = r.width; H = r.height; canvas.width = W * (devicePixelRatio || 1); canvas.height = H * (devicePixelRatio || 1); if (first) { first = false; world(); if (located) fly(chosen) } else { X += (W - old[0]) / 2; Y += (H - old[1]) / 2; limit(); draw() } })
sized.observe(canvas)
const themed = () => { readColours(); paint() }
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', themed)
const theme = new MutationObserver(themed); theme.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] })

// The rest of the page
const table = (head, rows) => `<div class="scroll"><table class="stack"><thead><tr>${head.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => `<td${i ? ` data-l="${esc(head[i])}"` : ''}>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`
const WHY = [['not checked', 'никто пока не искал свежих заявлений претендента'], ['the claim is not pressed', 'претензию не повторяли: меньше двух заявлений за десять лет'], ['nobody but the holder', 'кроме того, кто управляет, никто не претендует'], ['its holder does not claim', 'тот, кто управляет, сам говорит, что земля не его'], ['a territory by whose land', 'ни один источник не даёт её границы'], ['a zone where nobody', 'зона, где не живут люди'], ['run by another state', 'аренда: чья земля, никто не спорит']]
function legend() {
  const rows = eyes ? [['holder', 'k_holder'], ['dispute', 'k_claimant'], ['unknown', 'k_unknown']] : [['dispute', 'k_disputed'], ['zone', 'k_zone'], ['land', 'k_ordinary']]
  $('legend').innerHTML = rows.map(([c, k]) => `<span><i class="dot" style="--c:var(--${c})"></i>${T(k)}</span>`).join('')
}
function sections() {
  const R = D.run, known = (R.answers.equal || 0) + (R.answers.differ || 0), C = D.checks
  $('list').innerHTML = `<h2>${T('list_h')}</h2>` + table([T('c_land'), T('run_by'), T('claimed_by'), T('c_says')], open.slice().sort(byName).map(t => [`<button type="button" data-id="${esc(t.id)}">${esc(name(t.id))}</button>`, esc(name(runner(t))), esc(t.claims.map(name).join(', ') || T('none_claims')), t.views.every(v => v[2] === 'party') ? t.views.length ? T('only_parties') : '' : (a => `${a.filter(x => sideOf(t, x[0]) === 'holder').reduce((n, x) => n + x[1].length, 0)} / ${a.filter(x => sideOf(t, x[0]) !== 'holder').reduce((n, x) => n + x[1].length, 0)}`)(answers(t)) + bar(t)]))
    + `<h3>${T('special_h')}</h3><p>${T('special_note', { n: D.special.length })}</p><details><summary>${T('special_h')}</summary>` + table([T('c_land'), T('c_why'), T('c_with')], D.special.map(s => [esc(s.name), esc(lang === 'ru' ? (WHY.find(w => s.why.startsWith(w[0])) || [0, s.why])[1] : s.why), esc(s.with ? name(s.with) : '')])) + '</details>'
  $('rules').innerHTML = `<h2>${T('rules_h')}</h2><ol>${lines('rules')}</ol>`
  const big = [[`${num(R.equal)} / ${num(R.places)}`, 'n_places'], [`${num(Math.floor(1e3 * R.answers.equal / known) / 10)} %`, 'n_answers']]
  if (C && C.commit === D.edition.commit) { if (C.quotes) big.push([num(C.quotes), 'n_quotes']); if (C.tests) big.push([num(C.tests), 'n_tests']) }
  $('check').innerHTML = `<h2>${T('check_h')}</h2><p>${T('check_p', { n: num(R.places) })}</p><p>${T('check_ours')}</p><div class="num">${big.map(([b, k]) => `<div><b>${b}</b>${T(k)}</div>`).join('')}</div><p>${T('one_sided', { k: num(known), r: num(R.answers.only_run || 0), e: num(R.answers.only_edition || 0) })}</p>${C && C.commit !== D.edition.commit ? `<p class="small">${T('checks_old', { c: esc(C.commit) })}</p>` : ''}<h3>${T('diff_h', { n: R.differ })}</h3>`
    + table([T('c_edition'), T('c_run'), T('c_places'), T('c_whose'), T('c_cause')], R.differences.map(([a, b, n, w, why]) => [esc(name(a)), esc(by.has(R.lands[b] || b) ? name(R.lands[b] || b) : b), n, T('w_' + w), esc(lang === 'ru' ? R.causes_ru[why] || why : why)]))
  $('limits').innerHTML = `<h2>${T('not_h')}</h2><ul class="plain">${lines('not')}</ul>`
  $('list').querySelectorAll('button').forEach(b => b.onclick = () => { choose(b.dataset.id, true); $('map').scrollIntoView() })
}
function language() {
  regions = new Intl.DisplayNames([lang], { type: 'region' })
  document.documentElement.lang = lang; document.title = T('title')
  document.querySelectorAll('[data-t]').forEach(e => e.textContent = T(e.dataset.t))
  for (const l of ['ru', 'en']) $('lang-' + l).ariaPressed = String(l === lang)
  for (const [i, k] of [['in', 'zoom_in'], ['out', 'zoom_out'], ['home', 'home']]) $(i).ariaLabel = $(i).title = T(k)
  const day = new Date(D.edition.cutoff + 'T12:00').toLocaleDateString(lang, { day: 'numeric', month: 'long', year: 'numeric' })
  $('lead').textContent = T('lead', { n: D.t.length, d: open.length })
  $('status').textContent = D.edition.status === 'release' ? T('released', { r: D.edition.release, day }) : T('draft', { day })
  $('names').innerHTML = D.t.slice().sort(byName).map(t => `<option value="${esc(name(t.id))}">`).join('')
  $('eyes').innerHTML = `<option value="">${T('nobody')}</option>` + STATES.map(s => [s, name(s)]).sort((a, b) => a[1].localeCompare(b[1], lang)).map(([s, n]) => `<option value="${esc(s)}">${esc(n)}</option>`).join('')
  $('eyes').value = eyes
  legend(); sections(); if (chosen) card(chosen); if (D.reader) reader()
}
$('find').oninput = e => { const v = e.target.value.trim().toLowerCase(), t = D.t.find(t => name(t.id).toLowerCase() === v); if (t) choose(t.id, true) }
$('find').onchange = e => { const v = e.target.value.trim().toLowerCase(), t = v && (D.t.find(t => name(t.id).toLowerCase() === v) || D.t.find(t => name(t.id).toLowerCase().includes(v))); if (t) choose(t.id, true) }
$('eyes').onchange = e => { eyes = e.target.value; legend(); paint() }
for (const l of ['ru', 'en']) $('lang-' + l).onclick = () => { lang = l; keep.set('lang', l); language() }

// A person from outside answers first; the map opens afterwards
const KEY = 'reader-' + D.edition.cutoff, mine = D.reader ? JSON.parse(keep.get(KEY) || '{}') : {}
function reader() {
  const Q = D.reader, box = $('reader'), F = [['who', 'r_who', 1], ['claims', 'r_claims', 1], ['basis', 'r_basis'], ['sure', 'r_sure']], E = ['r_q1', 'r_q2', 'r_q3']
  const full = () => Q.places.filter((_, i) => mine['who' + i]?.trim() && mine['claims' + i]?.trim()).length
  const text = () => Q.places.map((p, i) => `${i + 1}. ${p.name}\n` + F.map(([f, k]) => `${T(k)}: ${mine[f + i] || ''}`).join('\n')).join('\n\n') + '\n\n' + E.map(k => `${T(k)}\n${mine[k] || ''}`).join('\n\n')
  const copy = () => navigator.clipboard.writeText(text()).then(() => $('copy').textContent = T('r_copied')).catch(() => { $('plain').innerHTML = `<p>${T('r_manual')}</p><textarea rows="12" readonly>${esc(text())}</textarea>`; $('plain').querySelector('textarea').select() })
  box.hidden = false; $('report').hidden = !mine.done; document.querySelector('nav').hidden = !mine.done; $('lead').hidden = !mine.done
  const field = (id, k, long) => `<label>${T(k)}${long ? `<textarea id="${id}">${esc(mine[id])}</textarea>` : `<input id="${id}" value="${esc(mine[id])}">`}</label>`
  if (mine.done) {
    box.innerHTML = `<h2>${T('r_result')}</h2><p>${T('r_send')}</p><div class="act"><button id="copy" class="main" type="button">${T('r_copy')}</button></div><div id="plain"></div>` + table([T('r_place'), T('r_you'), T('r_map')], Q.places.map((p, i) => {
      const t = by.get(p.region), run = name(runner(t)), cl = t.views && t.claims.length ? t.claims.map(name).join(', ') : T('none_claims')
      return [`${esc(p.name)}<br><button type="button" data-id="${esc(p.region)}">${T('r_open')}</button>`, `${T('run_by')}: ${esc(mine['who' + i])}<br>${T('claimed_by')}: ${esc(mine['claims' + i])}`, `${T('run_by')}: ${esc(run)}<br>${T('claimed_by')}: ${esc(cl)}${p.note ? `<br><span class="small">${esc(p.note)}</span>` : ''}`]
    }))
    box.querySelectorAll('[data-id]').forEach(b => b.onclick = () => { choose(b.dataset.id, true); $('map').scrollIntoView() })
    $('copy').onclick = copy
    return
  }
  box.innerHTML = `<h2>${T('r_title')}</h2>${Q.intro.split('\n\n').map(p => p.startsWith('- ') ? `<ul class="plain">${p.split('\n').map(x => `<li>${esc(x.slice(2))}</li>`).join('')}</ul>` : p.startsWith('# ') ? `<h3>${esc(p.slice(2))}</h3>` : `<p>${esc(p)}</p>`).join('')}`
    + (keep.works() ? '' : `<p><b>${T('r_lost', { n: full(), m: Q.places.length })}</b></p>`)
    + Q.places.map((p, i) => `<div class="q"><div><h3>${i + 1}. ${esc(p.name)}</h3><p class="small">${p.lat}, ${p.lon}<br><a target="_blank" rel="noopener" href="https://www.openstreetmap.org/?mlat=${p.lat}&amp;mlon=${p.lon}#map=8/${p.lat}/${p.lon}">OpenStreetMap</a></p></div><div>${F.map(([f, k], j) => field(f + i, k, j === 2)).join('')}</div></div>`).join('')
    + `<h3>${T('r_end')}</h3>${E.map(k => `<div class="q"><div></div><div>${field(k, k, k !== 'r_q3')}</div></div>`).join('')}<div class="act"><button id="done" class="main" type="button">${T('r_done')}</button><button id="copy" type="button">${T('r_draft')}</button><span id="left"></span></div><div id="plain"></div>`
  const left = () => $('left').textContent = T(keep.works() ? 'r_left' : 'r_lost', { n: full(), m: Q.places.length })
  left()
  box.oninput = e => { mine[e.target.id] = e.target.value; keep.set(KEY, JSON.stringify(mine)); left() }
  $('copy').onclick = copy
  $('done').onclick = () => { if (full() < Q.places.length) { $('left').textContent = T('r_need'); return } mine.done = true; keep.set(KEY, JSON.stringify(mine)); reader(); box.scrollIntoView() }
}

readColours(); language()
const fromHash = () => { const h = location.hash.slice(1), id = D.t.find(t => t.id.replace('/', '-') === h)?.id; if (id) { located = true; choose(id, true); return true } }
addEventListener('hashchange', fromHash)
if (!fromHash()) { chosen = 'GI'; card('GI') }
}
