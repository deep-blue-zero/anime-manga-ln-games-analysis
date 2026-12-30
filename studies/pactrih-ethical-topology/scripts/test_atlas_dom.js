/* Offline DOM/event test of the actual generated atlas script. No browser APIs,
 * navigation, layout mocks, application edits, or application-state hooks. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const { JSDOM, VirtualConsole } = require('jsdom');
const study = path.resolve(__dirname, '..');
const atlasPath = path.join(study, 'interactive/atlas.html');
const csvPath = path.join(study, 'data/pactrih_scores.csv');
const successorPath = path.join(study, 'data/inherited_successors.json');
const html = fs.readFileSync(atlasPath, 'utf8');
const csvText = fs.readFileSync(csvPath, 'utf8');
const successorText = fs.readFileSync(successorPath, 'utf8');
const projection = JSON.parse(fs.readFileSync(path.join(study, 'audits/projection_metadata.json'), 'utf8'));
// Halves average to quarters, which one decimal place would round.
const mean = v => Number.isInteger(v * 2) ? v.toFixed(1) : v.toFixed(2);
const variance = projection.pca.explained_variance_ratios.map(value => (100 * value).toFixed(1));
const manifest = JSON.parse(fs.readFileSync(path.join(study, 'audits/release_manifest.json'), 'utf8'));
const sha = s => crypto.createHash('sha256').update(s).digest('hex');
const started = new Date().toISOString();
const initialHashes = { atlas: sha(html), csv: sha(csvText), successors: sha(successorText) };
const AX = ['P', 'A', 'C', 'T', 'R', 'I', 'H'];
const newNames = [
  'Ernst Zimmerman (LN through V14)',
  'Endeavor (postwar accountability)',
  'Erwin Smith (Survey Corps command)',
  'Hange Zoë (command arc)',
  'Hawks (war and postwar)',
  'Lady Nagant (post-defection)',
  'Roswaal L. Mathers (Re:Zero LN V15)',
  'Regulus Corneas (Re:Zero LN V19)',
  'Ruijerd Superdia (Mushoku Tensei LN V10)',
  'Azami Nakiri (Central era)',
  'Levi Ackerman (main manga command arc)',
  'Chisaki Kai / Overhaul (Hassaikai project)',
  'Natsuki Subaru (Re:Zero LN V25)',
  'Rudeus Greyrat (Mushoku Tensei LN V15)',
  'Sensei (Blue Archive; authored MAIN)',
  'Kogane Mochiko (manga V08–V10)',
  'Fujita Kotone (Dear through 037)',
];

function readCSV(text) {
  const rows = []; let row = [], field = '', quoted = false;
  for (let i = 0; i < text.length; ++i) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; ++i; }
      else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ',') { row.push(field); field = ''; }
    else if (c === '\n') { row.push(field.replace(/\r$/, '')); rows.push(row); row = []; field = ''; }
    else field += c;
  }
  if (quoted) throw new Error('Unclosed CSV quote');
  if (field || row.length) { row.push(field.replace(/\r$/, '')); rows.push(row); }
  const headers = rows.shift();
  return rows.filter(r => r.some(Boolean)).map(r => {
    assert.equal(r.length, headers.length, 'CSV column count');
    const out = Object.fromEntries(headers.map((h, i) => [h, r[i]]));
    for (const key of [...AX, 'Humane Regard', 'Moral Structure']) out[key] = Number(out[key]);
    return out;
  });
}
const csv = readCSV(csvText);
// Derive expectations independently from the accepted inputs, never from the HTML.
const byName = new Map(csv.map(d => [d.Character, { ...d }]));
const history = new Map();
for (const { csv_character: name, assessment_id: id, scores, description } of JSON.parse(successorText).successors) {
  const d = byName.get(name);
  if (!history.has(name)) history.set(name, [{ id: 'v12', scores: AX.map(k => d[k]), description: d.Type }]);
  history.get(name).push({ id, scores: AX.map(k => scores[k]), description });
  Object.assign(d, scores, { Type: description });
  d['Humane Regard'] = (d.P + d.A) / 2;
  d['Moral Structure'] = (d.C + d.T) / 2;
}
const current = [...byName.values()];
const rawMatch = html.match(/const raw=(\[[\s\S]*?\]);\s*const data=raw\.map/);
assert.ok(rawMatch, 'Extractable JSON payload');
const raw = JSON.parse(rawMatch[1]);
const payload = new Map(raw.map(r => [r[0], r]));
const unitCounts = Object.fromEntries(['All', 'Character', 'Faction', 'Historical Agent'].map(u => [u, csv.filter(d => u === 'All' || d.Unit === u).length]));
const logs = [], runtimeErrors = [], jsdomErrors = [], results = [], wrapDetails = [];
let checks = 0;
const check = (actual, expected, message) => { ++checks; assert.deepEqual(actual, expected, message); };
const ok = (value, message) => { ++checks; assert.ok(value, message); };
const near = (actual, expected, message) => ok(Math.abs(actual - expected) < 1e-8, `${message}: ${actual} versus ${expected}`);
const vc = new VirtualConsole();
for (const level of ['error', 'warn', 'log', 'info', 'debug']) vc.on(level, (...args) => logs.push({ level, text: args.map(String).join(' ') }));
vc.on('jsdomError', e => jsdomErrors.push({ type: e.type, message: e.message, stack: e.stack }));
const dom = new JSDOM(html, {
  runScripts: 'dangerously',
  virtualConsole: vc,
  // No resources option: jsdom does not load subresources. The source also has
  // no external scripts/styles/images. Inline application JS is unchanged.
  beforeParse(window) {
    window.addEventListener('error', e => runtimeErrors.push({ message: e.message, stack: e.error?.stack }));
    window.addEventListener('unhandledrejection', e => runtimeErrors.push({ message: String(e.reason), kind: 'unhandledrejection' }));
  },
});
const win = dom.window, doc = win.document;
const $ = id => doc.getElementById(id);
const all = selector => Array.from(doc.querySelectorAll(selector));
const markers = () => all('#scatter > circle, #scatter > polygon');
const labels = () => all('#scatter .plabel').map(e => e.textContent);
const selected = () => all('#chips .chip').map(e => e.textContent.replace(/^● /, ''));
const primary = () => $('primaryName').querySelector('b')?.textContent || null;
function change(id, value) { $(id).value = value; $(id).dispatchEvent(new win.Event('change', { bubbles: true })); }
function click(el) { el.dispatchEvent(new win.MouseEvent('click', { bubbles: true })); }
function search(name, enter = false) {
  $('searchInput').value = name;
  if (enter) $('searchInput').dispatchEvent(new win.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
  else click($('selectSearch'));
}
function hover(el) {
  el.dispatchEvent(new win.MouseEvent('mouseenter', { clientX: 70, clientY: 80 }));
  return $('tooltip').querySelector('b')?.textContent;
}
function findMarker(name) { return markers().find(el => hover(el) === name); }
// The plot drops a trailing scope from a label unless two subjects would then share it.
const cut = name => name.replace(/ \([^()]*\)$/, '');
const short = name => csv.filter(d => cut(d.Character) === cut(name)).length > 1 ? name : cut(name);
function showUnits(unit) {
  all('[data-unit]').forEach(b => {
    if ((b.getAttribute('aria-pressed') === 'true') !== (unit === 'All' || b.dataset.unit === unit)) click(b);
  });
}
function reset() {
  click($('resetMap'));
  change('projection', 'ethics'); change('colorBy', 'R'); change('clusterK', '10');
  showUnits('All'); change('labelsMode', 'selected');
}
function test(name, fn) {
  const before = checks;
  try { fn(); results.push({ name, status: 'PASS', checks: checks - before }); }
  catch (e) { results.push({ name, status: 'FAIL', checks: checks - before, error: e.stack }); }
}
function expectRadar(names) {
  const polys = all('#radar > polygon[fill-opacity]');
  const titles = all('#radar .radar-title');
  check(polys.length, names.length, 'One radar profile polygon per selection');
  check(all('#radar > circle').length, names.length * 7, 'Seven radar vertices per selection');
  check(titles.length, names.length, 'One radar legend per selection');
  check(all('#radar > polygon[fill="none"]').length, 5, 'Five radar scale rings');
  titles.forEach((title, i) => {
    const lines = Array.from(title.querySelectorAll('tspan'));
    check(lines.map(e => e.textContent).join(' '), names[i], 'Full scoped name preserved across wrap spans');
    check(Number(title.getAttribute('y')), 48 + i * 95, 'Legend baseline spacing');
    lines.forEach((line, j) => {
      ok(line.textContent.length > 0, 'No empty wrap span');
      ok(line.textContent.length <= 26 || !line.textContent.includes(' '), 'Wrap line limit except indivisible word');
      check(line.getAttribute('x'), '528', 'Aligned wrap spans');
      check(Number(line.getAttribute('dy')), j ? 15 : 0, 'Wrap line offsets');
      if (j) {
        const previous = lines[j - 1].textContent;
        const firstWord = line.textContent.split(' ')[0];
        ok((previous + ' ' + firstWord).length > 26, 'Break occurs only when next word exceeds line limit');
      }
    });
    const points = polys[i].getAttribute('points').split(' ').map(p => p.split(',').map(Number));
    check(points.length, 7, 'Seven polygon vertices');
    const d = byName.get(names[i]);
    points.forEach(([x, y], j) => near(Math.hypot(x - 285, y - 252), 182 * d[AX[j]] / 10, `Radar radial score ${AX[j]}`));
  });
  check($('mSelected').textContent, `${names.length} / 4`, 'Selection count');
  check(selected(), names, 'Selection order');
}

test('Offline unmodified source initialization and canonical payload parity', () => {
  check(doc.title, 'PACTRIH Interactive Ethical Atlas v5', 'Version title');
  check(all('script').length, 1, 'Single inline script');
  check(all('script[src], link[rel="stylesheet"], img[src], iframe[src]').length, 0, 'No external document subresources');
  check(csv.length, manifest.subject_count, 'Canonical row count'); check(raw.length, csv.length, 'Payload row count');
  check(unitCounts, { All: manifest.subject_count, ...manifest.unit_counts }, 'Unit inventory');
  check(raw.map(r => r[0]), csv.map(d => d.Character), 'Payload order and full names match CSV');
  raw.forEach((r, i) => {
    const d = current[i];
    check(r.slice(1, 8), AX.map(k => d[k]), `Canonical vector: ${d.Character}`);
    check(r[8], d.Type, `Canonical type: ${d.Character}`);
    check(['Character', 'Faction', 'Historical Agent'][r[14]], d.Unit, 'Canonical analysis unit');
    near(csv[i]['Humane Regard'], (csv[i].P + csv[i].A) / 2, 'CSV humane mean');
    near(csv[i]['Moral Structure'], (csv[i].C + csv[i].T) / 2, 'CSV structure mean');
    ok([r[9], r[10]].every(Number.isFinite), 'Finite embedded PCA scores');
  });
  check($('mCount').textContent, `${unitCounts['Historical Agent']} / ${csv.length}`, 'Opening count');
  check(all('#subjectList option').map(e => e.value), csv.map(d => d.Character), 'Full searchable inventory');
  const figures = csv.filter(d => d.Unit === 'Historical Agent').map(d => d.Character);
  check(markers().map(hover), figures, 'The map opens with the historical figures only');
  check(primary(), null, 'No initial primary'); check(labels(), figures.map(short), 'Opening figures are labeled');
  check(new Set(markers().map(el => el.getAttribute('points'))).size, figures.length, 'No figure hides another');
  expectRadar([]);
  check($('mProjection').textContent, 'Ethics map', 'Default projection');
  check($('mCluster').textContent, 'k = 10', 'Default cluster count');
});

for (const projection of ['ethics', 'pca']) {
  for (const k of ['8', '10', '12']) {
    for (const unit of ['All', 'Character', 'Faction', 'Historical Agent']) {
      test(`Control matrix: ${projection}, k=${k}, unit=${unit}`, () => {
        reset(); change('projection', projection); change('colorBy', 'cluster'); change('clusterK', k); showUnits(unit);
        const shown = current.filter(d => unit === 'All' || d.Unit === unit);
        const points = markers(), clusterFills = new Map();
        check(points.length, unitCounts[unit], 'Filtered marker count');
        check($('mCount').textContent, `${unitCounts[unit]} / ${csv.length}`, 'Map and dataset counters');
        check($('mProjection').textContent, projection === 'ethics' ? 'Ethics map' : 'PCA', 'Projection metric');
        check($('mCluster').textContent, `k = ${k}`, 'Cluster metric');
        ok($('plotLegend').textContent.includes(`(${k}-cluster solution)`), 'Active cluster legend');
        check(all('#scatter .quad').length, projection === 'ethics' ? 4 : 0, 'Quadrants only on ethics map');
        check(all('#scatter .midline').length, projection === 'ethics' ? 2 : 0, 'Midlines only on ethics map');
        const text = $('scatter').textContent;
        ok(text.includes(projection === 'ethics' ? 'Humane regard = (P + A) / 2' : `PC1 (${variance[0]}% variance)`), 'X-axis description');
        ok(text.includes(projection === 'ethics' ? 'Moral structure = (C + T) / 2' : `PC2 (${variance[1]}% variance)`), 'Y-axis description');
        points.forEach((el, i) => {
          const d = shown[i], r = payload.get(d.Character);
          check(hover(el), d.Character, 'Actual hover identifies marker');
          const expectedCluster = r[({8: 11, 10: 12, 12: 13})[k]];
          ok($('tooltip').textContent.endsWith(` · C${expectedCluster}`), 'Tooltip uses active cluster solution');
          const fill = el.getAttribute('fill');
          if (clusterFills.has(expectedCluster)) check(fill, clusterFills.get(expectedCluster), 'Same cluster shares fill');
          else clusterFills.set(expectedCluster, fill);
          if (d.Unit === 'Character') {
            check(el.tagName, 'circle', 'Character shape');
            near(Number(el.getAttribute('r')), 5 + .76 * d.H, 'H-based character radius');
            ok(['cx','cy','r'].every(a => Number.isFinite(Number(el.getAttribute(a)))), 'Finite character coordinates');
            if (projection === 'ethics') {
              near(Number(el.getAttribute('cx')), 70 + d['Humane Regard'] / 10 * 726, 'Ethics X coordinate');
              near(Number(el.getAttribute('cy')), 524 - d['Moral Structure'] / 10 * 484, 'Ethics Y coordinate');
            }
          } else {
            check(el.tagName, 'polygon', 'Non-character polygon');
            const vertices = el.getAttribute('points').split(' ').map(p => p.split(',').map(Number));
            check(vertices.length, d.Unit === 'Faction' ? 4 : 3, 'Faction diamond / historical triangle');
            ok(vertices.flat().every(Number.isFinite), 'Finite polygon coordinates');
          }
        });
        check(new Set(clusterFills.values()).size, clusterFills.size, 'Distinct present clusters have distinct color tokens');
        if (unit === 'All') check(clusterFills.size, Number(k), 'All k clusters represented');
        const ref = shown.find(d => d.Unit === 'Character');
        if (ref && projection === 'pca') {
          const el = points[shown.indexOf(ref)];
          ok(Math.abs(Number(el.getAttribute('cx')) - (70 + ref['Humane Regard'] / 10 * 726)) > 1e-6 || Math.abs(Number(el.getAttribute('cy')) - (524 - ref['Moral Structure'] / 10 * 484)) > 1e-6, 'PCA changes sample point position');
        }
      });
    }
  }
}

test('Reflexivity color handler and tooltip event lifecycle', () => {
  reset(); change('colorBy', 'cluster'); change('colorBy', 'R');
  ok($('plotLegend').textContent.startsWith('Color = moral reflexivity (R)'), 'Reflexivity legend restored');
  const colorByBand = new Map();
  markers().forEach((el, i) => {
    const d = current[i], band = d.R <= 2 ? 0 : d.R <= 4 ? 1 : d.R <= 6 ? 2 : d.R <= 8 ? 3 : 4;
    const fill = el.getAttribute('fill');
    if (colorByBand.has(band)) check(fill, colorByBand.get(band), 'R threshold band shares fill');
    else colorByBand.set(band, fill);
  });
  check(new Set(colorByBand.values()).size, 5, 'Five distinct R color bands');
  const el = findMarker(newNames[0]), d = byName.get(newNames[0]);
  check(hover(el), d.Character, 'Tooltip full scoped name');
  check($('tooltip').style.display, 'block', 'Mouseenter shows tooltip');
  ok($('tooltip').textContent.includes(d.Type), 'Tooltip type');
  ok($('tooltip').textContent.includes(AX.map(k => k + d[k]).join(' ')), 'Tooltip vector');
  el.dispatchEvent(new win.MouseEvent('mousemove', { clientX: 95, clientY: 103 }));
  ok($('tooltip').style.top.endsWith('px'), 'Mousemove handler executed; placement not assessed');
  el.dispatchEvent(new win.MouseEvent('mouseleave'));
  check($('tooltip').style.display, 'none', 'Mouseleave hides tooltip');
});

test('All label modes and unit-filter interaction', () => {
  reset();
  for (const unit of ['All','Character','Faction','Historical Agent']) {
    showUnits(unit);
    const names = csv.filter(d => unit === 'All' || d.Unit === unit).map(d => d.Character);
    change('labelsMode', 'all'); check(labels(), names.map(short), 'All labels for current unit');
    change('labelsMode', 'priority'); check(labels(), names.filter(n => !!payload.get(n)[15]).map(short), 'Priority labels for current unit');
    change('labelsMode', 'none'); check(labels(), [], 'No labels');
    change('labelsMode', 'selected'); check(labels(), [], 'No selected labels before selection');
  }
  showUnits('All');
  const character = newNames[0], faction = csv.find(d => d.Unit === 'Faction').Character;
  search(character); search(faction);
  check(labels(), csv.filter(d => [character, faction].includes(d.Character)).map(d => short(d.Character)), 'Selected labels preserve source order');
  showUnits('Character'); check(labels(), [short(character)], 'Taking a group off the map drops its selections');
  expectRadar([character]); check(primary(), character, 'Primary falls back to a remaining selection');
  showUnits('Historical Agent'); expectRadar([]); check(primary(), null, 'No selection left on the map');
});

test('Search normalization, Enter, unknown/empty queries and non-Enter key', () => {
  reset(); search(`  ${newNames[0].toUpperCase()}  `);
  check(primary(), newNames[0], 'Trimmed case-insensitive exact search');
  check($('searchInput').value, newNames[0], 'Input normalizes to full scoped name');
  search('fujita kotone', true); check(primary(), newNames[16], 'Case-insensitive substring via Enter');
  expectRadar([newNames[0], newNames[16]]);
  const before = selected();
  search('unmatched subject 8e43ad'); check(selected(), before, 'Unknown search leaves selection');
  search('   ', true); check(selected(), before, 'Empty search leaves selection');
  $('searchInput').value = newNames[2];
  $('searchInput').dispatchEvent(new win.KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
  check(selected(), before, 'Non-Enter key does not select');
});

test('Actual marker toggles, four-profile cap, eviction, chip primary and deselection', () => {
  reset(); const names = newNames.slice(0, 5);
  for (let i = 0; i < 4; ++i) { click(findMarker(names[i])); expectRadar(names.slice(0, i + 1)); check(primary(), names[i], 'Clicked marker becomes primary'); }
  click(findMarker(names[4])); expectRadar(names.slice(1)); check(primary(), names[4], 'Fifth click evicts oldest and selects newest');
  click(all('#chips .chip')[0]); check(primary(), names[1], 'Chip changes primary'); expectRadar(names.slice(1));
  search(names[3]); check(primary(), names[3], 'Search existing selection changes primary'); expectRadar(names.slice(1));
  click(findMarker(names[3])); expectRadar([names[1], names[2], names[4]]); check(primary(), names[4], 'Removing primary falls back to last selection');
  click(findMarker(names[1])); expectRadar([names[2], names[4]]); check(primary(), names[4], 'Removing other selection retains primary');
  click(findMarker(names[2])); click(findMarker(names[4])); expectRadar([]); check(primary(), null, 'Last toggle clears primary');
});

test('Every score and mean is shown exactly', () => {
  reset();
  markers().forEach((el, i) => {
    const d = current[i], means = `Humane ${mean(d['Humane Regard'])} · Structure ${mean(d['Moral Structure'])} · `;
    check(hover(el), d.Character, 'Tooltip subject');
    ok($('tooltip').textContent.includes(AX.map(k => k + d[k]).join(' ') + means), `Tooltip scores and means: ${d.Character}`);
    el.dispatchEvent(new win.MouseEvent('mouseleave'));
  });
  for (const d of current.filter(d => AX.some(k => !Number.isInteger(d[k])))) {
    reset(); search(d.Character);
    check(all('#primaryScores .score b').map(e => e.textContent), AX.map(k => String(d[k])), `Panel scores: ${d.Character}`);
    ok($('primaryMeta').textContent.startsWith(`Humane ${mean(d['Humane Regard'])} · Structure ${mean(d['Moral Structure'])} · `), `Panel means: ${d.Character}`);
  }
});

for (const [i, name] of newNames.entries()) {
  test(`Scoped profile and semantic wrap: ${name}`, () => {
    reset(); search(name, i % 2 === 1);
    const d = byName.get(name);
    ok(!!d, 'New subject exists in canonical CSV'); check(d.Unit, 'Character', 'New row unit');
    check(primary(), name, 'Full scoped primary name'); check($('primaryType').textContent, d.Type, 'Full type');
    check(all('#primaryScores .score span').map(e => e.textContent), AX, 'Axis order');
    check(all('#primaryScores .score b').map(e => Number(e.textContent)), AX.map(k => d[k]), 'Sidebar canonical seven scores');
    check(labels(), [short(name)], 'Scatter label'); expectRadar([name]);
    const r = payload.get(name);
    check($('primaryMeta').textContent, `Humane ${mean(d['Humane Regard'])} · Structure ${mean(d['Moral Structure'])} · k8 C${r[11]} · k10 C${r[12]} · k12 C${r[13]}`, 'Primary means and all cluster memberships');
    const lines = all('#radar .radar-title tspan').map(e => e.textContent);
    wrapDetails.push({ name, lines });
  });
}

for (const [name, versions] of history) {
  test(`Current and prior assessments for ${name}`, () => {
    reset(); search(name, true); expectRadar([name]);
    const latest = versions.at(-1);
    check($('primaryReview').hidden, false, 'Current review visible');
    check($('primaryReview').textContent, 'Current review · ' + latest.id, 'Latest assessment ID');
    check($('primaryType').textContent, latest.description, 'Current description');
    check(all('#primaryScores b').map(e => Number(e.textContent)), latest.scores, 'Current scores');
    const sections = all('#primaryHistory section');
    check(sections.length, versions.length - 1, 'Each prior assessment shown once');
    sections.forEach((section, i) => {
      const previous = versions.at(-2 - i);
      check(section.querySelector('h3').textContent, previous.id === 'v12' ? 'Original v12 scores' : 'Earlier review · ' + previous.id, 'History label');
      ok(section.textContent.includes(previous.description), 'Earlier description preserved as text');
      check(Array.from(section.querySelectorAll('.score b'), e => Number(e.textContent)), previous.scores, 'Earlier scores');
    });
    search(newNames[0]);
    check($('primaryReview').hidden, true, 'No review label on unchanged subjects');
    check($('primaryHistory').textContent, '', 'No stale history on unchanged subjects');
    search(name); click($('clearSelection'));
    check($('primaryHistory').textContent, '', 'No stale history after clear');
  });
}

test('Four longest new labels retain scopes in simultaneous radar legends', () => {
  reset(); const names = [...newNames].sort((a,b) => b.length - a.length).slice(0,4);
  names.forEach(n => search(n)); expectRadar(names);
  const ranges = all('#radar .radar-title').map(e => [Number(e.getAttribute('y')), Number(e.getAttribute('y')) + (e.querySelectorAll('tspan').length - 1) * 15]);
  ranges.slice(1).forEach(([start], i) => ok(start > ranges[i][1], 'No overlap in configured legend baseline ranges'));
});

test('Seven-axis nearest-neighbor values and buttons across scoped and reassessed subjects', () => {
  reset(); showUnits('Historical Agent');
  const onMap = new Set(csv.filter(d => d.Unit === 'Historical Agent').map(d => d.Character));
  for (const name of [...newNames, ...history.keys()]) {
    search(name); const d = byName.get(name);
    const expected = current.filter(n => n.Character !== name).map(n => ({name:n.Character, squared:AX.map(k => (n[k] - d[k]) ** 2).reduce((a,b) => a+b, 0)})).sort((a,b) => a.squared - b.squared).slice(0,5).map(n => ({...n,distance:Math.sqrt(n.squared)}));
    const buttons = all('#neighbors .neighbor');
    check(buttons.length, 5, 'Five neighbors');
    check(buttons.map(b => b.querySelector('b').textContent), expected.map(n => n.name), 'Independent seven-axis distances and source-order ties');
    check(buttons.map(b => b.querySelector('span').textContent), expected.map(n => `· distance ${n.distance.toFixed(2)}`), 'Displayed distance rounding');
    click(buttons[0]); check(primary(), expected[0].name, 'Neighbor button selects exact subject');
    ok(selected().includes(expected[0].name), 'Neighbor added to comparison');
    ok(selected().length <= 4, 'Nearest-neighbor selection respects comparison cap');
    expectRadar(selected());
    onMap.add(name).add(expected[0].name);
    check(markers().length, onMap.size, 'Neighbors come from the full dataset; only chosen subjects join the map');
  }
});

test('Series menu, removable additions and map reset', () => {
  click($('resetMap')); const figures = unitCounts['Historical Agent'];
  const options = all('#seriesAdd option').filter(o => o.value);
  check(options.reduce((sum, o) => sum + Number(o.textContent.match(/\((\d+)\)$/)[1]), 0), csv.length - figures, 'Every other subject belongs to one series');
  change('seriesAdd', 'NANA');
  check(markers().map(hover).filter(n => byName.get(n).Unit !== 'Historical Agent').sort(), ['Komatsu Nana / Hachi', 'Nobuo Terashima', 'Osaki Nana', 'Reira Serizawa', 'Ren Honjo', 'Shinichi Okazaki', 'Takumi Ichinose', 'Yasushi Takagi / Yasu'], 'NANA joins the figures');
  search('Osaki Nana'); check(all('#mapChips .chip').length, 1, 'A subject already on the map is not added twice');
  search(newNames[0]); check(markers().length, figures + 9, 'Search adds one subject');
  click(all('#mapChips .chip')[0]); check(markers().length, figures + 1, 'Removing a series'); expectRadar([newNames[0]]);
  click($('resetMap')); check(markers().length, figures, 'Reset map'); expectRadar([]); check(all('#mapChips .chip').length, 0, 'No additions left');
});

test('Clear button resets primary, neighbors, labels and radar selection', () => {
  reset(); newNames.slice(0,4).forEach(n => search(n)); click($('clearSelection'));
  expectRadar([]); check(primary(), null, 'No primary after clear'); check(labels(), [], 'Selected labels cleared');
  check($('primaryName').textContent, 'Select a point to inspect it.', 'Primary prompt restored');
  check($('primaryType').textContent, '', 'Type cleared'); check($('primaryMeta').textContent, '', 'Metadata cleared');
  check(all('#primaryScores .score').length, 0, 'Scores cleared'); check(all('#neighbors .neighbor').length, 0, 'Neighbor buttons cleared');
  check($('neighbors').textContent, 'Select a subject to compute seven-dimensional Euclidean neighbors.', 'Neighbors prompt restored');
  ok($('radar').textContent.includes('Select up to four subjects'), 'Empty radar prompt');
  check(all('#subjectList option').length, csv.length, 'Search inventory retained'); check(markers().length, csv.length, 'Markers retained');
});

async function finish() {
  await new Promise(resolve => setImmediate(resolve));
  test('No application runtime or console errors; input files unchanged', () => {
    check(runtimeErrors, [], 'Window runtime/unhandled rejection errors');
    check(jsdomErrors, [], 'jsdom execution errors');
    check(logs.filter(x => x.level === 'error'), [], 'Console errors');
    check(logs.filter(x => x.level === 'warn'), [], 'Console warnings');
    check(sha(fs.readFileSync(atlasPath, 'utf8')), initialHashes.atlas, 'Atlas not modified');
    check(sha(fs.readFileSync(csvPath, 'utf8')), initialHashes.csv, 'CSV not modified');
    check(sha(fs.readFileSync(successorPath, 'utf8')), initialHashes.successors, 'Inherited successors not modified');
  });
  const passed = results.filter(r => r.status === 'PASS').length;
  const failed = results.filter(r => r.status === 'FAIL');
  const report = {
    started, finished:new Date().toISOString(), environment:{node:process.version, jsdom:require('jsdom/package.json').version},
    mode:'Offline jsdom execution of unchanged inline application JavaScript; not browser/rendering verification',
    inputs:{atlas:'interactive/atlas.html',csv:'data/pactrih_scores.csv',successors:'data/inherited_successors.json',sha256:initialHashes}, unitCounts,
    summary:{cases:results.length,passed,failed:failed.length,checks,newScopedLabels:wrapDetails.length},
    results,wrapDetails,runtimeErrors,jsdomErrors,console:logs,
    limitations:[
      'jsdom has no rendering/layout engine. No claims about actual appearance, pixel bounds, tooltip placement, clipping, text collisions, browser font metrics, responsive layout, dark mode, CSS color-mix paint, accessibility interaction, or browser-native datalist behavior.',
      'PCA and cluster controls were exercised against the generated payload. This is not an independent recomputation or statistical validation of PCA/Ward.',
      'The test dispatches DOM events directly. It does not perform physical pointer hit testing, keyboard focus navigation, or real-browser automation.',
      'Real-browser smoke verification remains pending. No browser navigation, browser download, remote-browser access, or workaround was attempted.'
    ]
  };
  dom.window.close();
  console.log(JSON.stringify(report, null, 2));
  process.exitCode = failed.length ? 1 : 0;
}
finish().catch(e => { console.error(e); process.exitCode = 1; });
