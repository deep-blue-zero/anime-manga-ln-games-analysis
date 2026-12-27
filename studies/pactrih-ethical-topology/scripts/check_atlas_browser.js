/* Real-browser check of the generated atlas: opens the file offline in headless
 * Chrome or Chromium and drives it with real pointer and keyboard input.
 *
 *   node check_atlas_browser.js OUTPUT_DIR   (browser path in CHROME_PATH)
 *
 * Needs Node 22+ and no packages. Screenshots go to OUTPUT_DIR, which belongs
 * outside the checkout; someone must look at them. */
'use strict';
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawn } = require('node:child_process');
const { pathToFileURL } = require('node:url');

const study = path.resolve(__dirname, '..');
const atlas = path.join(study, 'interactive/atlas.html');
const manifest = JSON.parse(fs.readFileSync(path.join(study, 'audits/release_manifest.json'), 'utf8'));
const { successors } = JSON.parse(fs.readFileSync(path.join(study, 'data/inherited_successors.json'), 'utf8'));
const output = process.argv[2];
const browser = [process.env.CHROME_PATH, '/opt/pw-browsers/chromium', '/usr/bin/chromium', '/usr/bin/google-chrome'].find(file => file && fs.existsSync(file));
const pause = ms => new Promise(resolve => setTimeout(resolve, ms));

async function waitFor(read, what) {
  for (let i = 0; i < 100; ++i) { const value = read(); if (value) return value; await pause(100); }
  throw new Error(`Timed out waiting for ${what}`);
}

async function main() {
  assert.ok(output, 'Give an output directory for the screenshots');
  assert.ok(browser, 'No browser found; set CHROME_PATH');
  fs.mkdirSync(output, { recursive: true });
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'pactrih-browser-'));
  // Beyond-viewport screenshots temporarily hide scrollbars. Keep layout width
  // stable through capture and real pointer input, including wrapped selections.
  const child = spawn(browser, ['--headless=new', '--no-sandbox', '--no-first-run', '--disable-background-networking',
    '--hide-scrollbars', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--window-size=1280,1600', 'about:blank'], { stdio: 'ignore' });
  try {
    await check(profile);
  } finally {
    const closed = new Promise(resolve => child.once('exit', resolve));
    child.kill();
    await Promise.race([closed, pause(5000)]);
    try { fs.rmSync(profile, { recursive: true, force: true, maxRetries: 10, retryDelay: 200 }); } catch { /* temporary profile */ }
  }
}

async function check(profile) {
  const portFile = path.join(profile, 'DevToolsActivePort');
  const port = await waitFor(() => fs.existsSync(portFile) && fs.readFileSync(portFile, 'utf8').split('\n')[0], 'the browser');
  const page = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(item => item.type === 'page');
  const socket = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => { socket.onopen = resolve; socket.onerror = reject; });
  const pending = new Map(), errors = [], requests = []; let next = 0, loaded = false;
  socket.onmessage = ({ data }) => {
    const message = JSON.parse(data);
    if (message.id) {
      const { resolve, reject } = pending.get(message.id); pending.delete(message.id);
      message.error ? reject(new Error(message.error.message)) : resolve(message.result);
    } else if (message.method === 'Runtime.exceptionThrown') errors.push(message.params.exceptionDetails.text);
    else if (message.method === 'Runtime.consoleAPICalled' && message.params.type === 'error') errors.push('console.error');
    else if (message.method === 'Log.entryAdded' && message.params.entry.level === 'error') errors.push(message.params.entry.text);
    else if (message.method === 'Network.requestWillBeSent') requests.push(message.params.request.url);
    else if (message.method === 'Page.loadEventFired') loaded = true;
  };
  const send = (method, params = {}) => new Promise((resolve, reject) => {
    pending.set(++next, { resolve, reject }); socket.send(JSON.stringify({ id: next, method, params }));
  });
  const run = async (fn, ...args) => {
    const { result, exceptionDetails } = await send('Runtime.evaluate',
      { expression: `(${fn})(...${JSON.stringify(args)})`, returnByValue: true, awaitPromise: true });
    if (exceptionDetails) throw new Error(exceptionDetails.exception?.description || exceptionDetails.text);
    return result.value;
  };
  const shot = async name => fs.writeFileSync(path.join(output, `${name}.png`),
    Buffer.from((await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true })).data, 'base64'));
  const at = selector => run(sel => {
    const element = document.querySelector(sel); element.scrollIntoView({ block: 'center' });
    const box = element.getBoundingClientRect(); return { x: box.x + box.width / 2, y: box.y + box.height / 2 };
  }, selector);
  const mouse = (type, point, extra = {}) => send('Input.dispatchMouseEvent', { type, ...point, ...extra });
  const click = async selector => {
    const point = await at(selector), button = { button: 'left', clickCount: 1 };
    await mouse('mouseMoved', point); await mouse('mousePressed', point, button); await mouse('mouseReleased', point, button);
  };
  const set = (id, value) => run((key, chosen) => {
    const element = document.getElementById(key); element.value = chosen;
    element.dispatchEvent(new Event('change', { bubbles: true }));
  }, id, value);
  const search = async name => {
    await run(() => { document.getElementById('searchInput').value = ''; });
    await click('#searchInput'); await send('Input.insertText', { text: name });
    for (const type of ['keyDown', 'keyUp']) {
      await send('Input.dispatchKeyEvent', { type, key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13, text: type === 'keyDown' ? '\r' : undefined });
    }
  };
  const text = selector => run(sel => document.querySelector(sel).textContent, selector);

  for (const domain of ['Page', 'Runtime', 'Log', 'Network']) await send(`${domain}.enable`);
  const { product } = await send('Browser.getVersion');
  await send('Page.navigate', { url: pathToFileURL(atlas).href });
  await waitFor(() => loaded, 'the page');

  const total = manifest.subject_count, units = { All: total, ...manifest.unit_counts };
  assert.equal(await text('#mCount'), String(total));
  let views = 0;
  for (const projection of ['ethics', 'pca']) for (const k of ['8', '10', '12']) for (const colorBy of ['R', 'cluster'])
    for (const [unit, count] of Object.entries(units)) {
      await set('projection', projection); await set('clusterK', k); await set('colorBy', colorBy); await set('unitFilter', unit);
      const seen = await run(() => {
        const marks = [...document.querySelectorAll('#scatter [style*="cursor"]')];
        const frame = document.getElementById('scatter').getBoundingClientRect();
        return { colors: new Set(marks.map(m => m.getAttribute('fill'))).size,
          inside: marks.every(m => { const b = m.getBoundingClientRect();
            return b.width > 0 && b.left >= frame.left && b.right <= frame.right && b.top >= frame.top && b.bottom <= frame.bottom; }),
          shapes: marks.map(m => m.tagName === 'circle' ? 'Character' : m.getAttribute('points').split(' ').length === 4 ? 'Faction' : 'Historical Agent') };
      });
      const view = `${projection}, k=${k}, ${colorBy}, ${unit}`;
      assert.equal(seen.shapes.length, count, `${view}: marks`);
      assert.ok(seen.inside, `${view}: a mark lies outside the plot`);
      for (const [name, number] of Object.entries(manifest.unit_counts)) {
        assert.equal(seen.shapes.filter(shape => shape === name).length, unit === 'All' || unit === name ? number : 0, `${view}: ${name} shapes`);
      }
      if (colorBy === 'cluster' && unit === 'All') assert.equal(seen.colors, Number(k), `${view}: colors`);
      ++views;
    }
  await set('unitFilter', 'All'); await set('clusterK', '10'); await shot('pca-clusters');
  await set('projection', 'ethics'); await set('colorBy', 'R');

  const names = await run(() => [...document.querySelectorAll('#subjectList option')].map(option => option.value));
  assert.equal(names.length, total);
  const latest = new Map(successors.map(item => [item.csv_character, item]));
  for (const [name, assessment] of latest) {
    await click('#clearSelection'); await search(name);
    assert.equal(await text('#primaryReview'), 'Current review · ' + assessment.assessment_id);
    assert.equal(await text('#primaryType'), assessment.description);
    assert.deepEqual(await run(() => [...document.querySelectorAll('#primaryScores b')].map(e => Number(e.textContent))),
      [...'PACTRIH'].map(axis => assessment.scores[axis]));
    assert.equal(await text('#primaryHistory section:last-child h3'), 'Original v12 scores');
    assert.ok(await run(() => ['primaryReview', 'primaryHistory'].every(id => {
      const e = document.getElementById(id);
      return e.offsetHeight > 0 && e.scrollWidth <= e.clientWidth;
    })), `${name}: current and earlier reviews visible and within the panel`);
  }
  if (latest.size) await shot('inherited-history');
  const added = names.slice(manifest.preserved_prefix.rows); // Every scoped profile, newest last.
  for (const name of added) {
    await click('#clearSelection'); await search(name);
    assert.ok((await text('#primaryName')).startsWith(name), `${name}: search and select`);
    const legend = await run(() => {
      const label = document.querySelector('#radar .radar-title'), box = label.getBoundingClientRect();
      const frame = document.getElementById('radar').getBoundingClientRect();
      return { name: [...label.children].map(span => span.textContent).join(' '), inside: box.right <= frame.right && box.bottom <= frame.bottom };
    });
    assert.deepEqual(legend, { name, inside: true }, `${name}: radar legend`);
  }
  await click('#clearSelection');
  const five = added.slice(-5);
  for (const name of five) await search(name);
  assert.equal(await text('#mSelected'), '4 / 4');
  const chosen = () => run(() => [...document.querySelectorAll('#chips .chip')].map(chip => chip.textContent.replace('● ', '')));
  assert.deepEqual(await chosen(), five.slice(1), 'A fifth selection replaces the oldest');
  assert.equal(await run(() => document.querySelectorAll('#radar polygon[fill-opacity]').length), 4);
  assert.equal(await run(() => document.querySelectorAll('#radar circle').length), 28);
  await shot('ethics-four-selected');

  assert.equal(await run(() => document.querySelectorAll('#neighbors .neighbor').length), 5);
  const neighbor = await text('#neighbors .neighbor b');
  await click('#neighbors .neighbor');
  assert.ok((await text('#primaryName')).startsWith(neighbor), 'Choosing a neighbor selects it');

  const labels = {};
  for (const mode of ['none', 'selected', 'priority', 'all']) {
    await set('labelsMode', mode);
    labels[mode] = await run(() => document.querySelectorAll('#scatter .plabel').length);
  }
  assert.deepEqual([labels.none, labels.selected, labels.all], [0, 4, total]);
  await shot('ethics-all-labels'); await set('labelsMode', 'selected');

  await click('#clearSelection');
  assert.equal(await text('#mSelected'), '0 / 4'); assert.deepEqual(await chosen(), []);
  assert.equal(await run(() => document.querySelectorAll('#radar polygon[fill-opacity]').length), 0);
  const spot = await run(() => {   // A point whose center no other mark covers.
    document.getElementById('scatter').scrollIntoView({ block: 'center' });
    for (const mark of document.querySelectorAll('#scatter circle')) {
      const box = mark.getBoundingClientRect(), point = { x: box.x + box.width / 2, y: box.y + box.height / 2 };
      if (document.elementFromPoint(point.x, point.y) === mark) return point;
    }
    return null;
  });
  await mouse('mouseMoved', spot);
  const tip = await run(() => { const box = document.getElementById('tooltip'); return { shown: getComputedStyle(box).display, text: box.textContent }; });
  assert.equal(tip.shown, 'block'); assert.match(tip.text, /P\d+(\.5)? A\d+(\.5)? C\d+(\.5)? T\d+(\.5)? R\d+(\.5)? I\d+(\.5)? H\d+(\.5)?/);
  await mouse('mousePressed', spot, { button: 'left', clickCount: 1 }); await mouse('mouseReleased', spot, { button: 'left', clickCount: 1 });
  assert.ok(tip.text.startsWith((await text('#primaryName')).split(' · ')[0].trim()), 'A click selects the point under the pointer');

  assert.deepEqual(errors, [], 'Page errors');
  assert.deepEqual(requests.filter(url => url !== pathToFileURL(atlas).href), [], 'Requests beyond the page itself');
  socket.close();
  console.log(JSON.stringify({ result: 'PASS', browser: product, platform: `${os.type()} ${os.release()}`,
    atlas_sha256: crypto.createHash('sha256').update(fs.readFileSync(atlas)).digest('hex'), subjects: total, units: manifest.unit_counts,
    views_checked: views, scoped_names_checked: added.length, inherited_reviews_checked: latest.size,
    labels, errors: 0, external_requests: 0, screenshots: fs.readdirSync(output).sort() }, null, 2));
}

main().then(() => process.exit(0), error => { console.error(`FAIL: ${error.message}`); process.exit(1); });
