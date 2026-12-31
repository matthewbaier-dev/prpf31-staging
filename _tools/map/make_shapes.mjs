/* Makes shapes.json: the country and US state outlines and the country list used by the community map and the
   sign-up form. Only needed if the shapes or the list change. Run in a folder that has the packages:
     npm i world-atlas@2.0.2 us-atlas@3.0.1 topojson-client@3.1.0 d3-geo@3.1.1 i18n-iso-countries@7.14.0
     node make_shapes.mjs <folder with node_modules>
   Outlines: Natural Earth and US Census Bureau, both public domain. Names: Unicode CLDR, shortened for some.
   Natural Earth draws Crimea with Russia. It is moved to Ukraine here, following UN General Assembly resolution 68/262. */
import { readFileSync, writeFileSync } from 'fs';
import { createRequire } from 'module';
import { dirname } from 'path';
import { fileURLToPath, pathToFileURL } from 'url';
const root = process.argv[2] + '/node_modules/';
const require = createRequire(pathToFileURL(process.argv[2] + '/x.js'));
const iso = require('i18n-iso-countries');
const topo = await import(pathToFileURL(root + 'topojson-client/src/index.js'));
const { geoEqualEarth, geoPath, geoCentroid, geoContains } = await import(pathToFileURL(root + 'd3-geo/src/index.js'));
const read = (p) => JSON.parse(readFileSync(root + p));
const w1 = read('world-atlas/countries-110m.json'), w5 = read('world-atlas/countries-50m.json'), us = read('us-atlas/states-albers-10m.json');
const land = topo.feature(w1, w1.objects.countries).features, land5 = topo.feature(w5, w5.objects.countries).features;
const code = (f) => f.id ? iso.numericToAlpha2(f.id) : (f.properties.name === 'Kosovo' ? 'XK' : null);

const ru = land.find((f) => code(f) === 'RU'), ua = land.find((f) => code(f) === 'UA');
const crimea = ru.geometry.coordinates.findIndex((c) => geoContains({ type: 'Polygon', coordinates: c }, [34.1, 45.2]));
if (crimea < 0) throw new Error('Crimea not found');
const piece = ru.geometry.coordinates.splice(crimea, 1)[0];
const asMulti = (g) => g.type === 'Polygon' ? [g.coordinates] : g.coordinates;
ua.geometry = { type: 'MultiPolygon', coordinates: [...asMulti(ua.geometry), piece] };

/* The French outline includes French Guiana, which is its own entry in the list. */
const fr = land.find((f) => code(f) === 'FR');
const guiana = fr.geometry.coordinates.findIndex((c) => geoContains({ type: 'Polygon', coordinates: c }, [-53, 4]));
if (guiana < 0) throw new Error('French Guiana not found');
land.push({ type: 'Feature', id: '254', properties: {}, geometry: { type: 'Polygon', coordinates: fr.geometry.coordinates.splice(guiana, 1)[0] } });

const SKIP = new Set(['AQ', 'BV', 'HM', 'UM', 'TF', 'GS', 'IO']);
const NAME = { HK: 'Hong Kong', MO: 'Macao', PS: 'Palestine', MM: 'Myanmar', CD: 'Congo (Kinshasa)', CG: 'Congo (Brazzaville)', TR: 'Turkey (Türkiye)' };
const EXTRA = { GI: [-5.35, 36.14], GP: [-61.5, 16.2], MQ: [-61, 14.65], YT: [45.15, -12.8], RE: [55.5, -21.1], SJ: [16, 78.5],
  BQ: [-68.3, 12.2], CX: [105.7, -10.5], CC: [96.8, -12.2], TK: [-171.8, -9.2], TV: [179.2, -8.5] };
const shown = land.filter((f) => code(f) !== 'AQ');
const proj = geoEqualEarth().fitExtent([[4, 4], [996, 470]], { type: 'FeatureCollection', features: shown });
const path = geoPath(proj).digits(1);
const world = {}, plain = [];
for (const f of shown) { const c = code(f); if (c) world[c] = path(f); else plain.push(path(f)); }
const dots = {};
for (const c of [...Object.keys(iso.getAlpha2Codes())]) {
  if (world[c] || SKIP.has(c)) continue;
  const f = land5.find((x) => code(x) === c), at = f ? geoCentroid(f) : EXTRA[c];
  if (!at) { console.log('no place for', c); continue; }
  dots[c] = proj(at).map((n) => +n.toFixed(1));
}
const dn = new Intl.DisplayNames(['en'], { type: 'region' });
const names = {};
for (const c of new Set([...Object.keys(iso.getAlpha2Codes()), 'XK'])) if (!SKIP.has(c)) names[c] = (NAME[c] || dn.of(c)).replace('’', "'").replace(' & ', ' and ');
const FIPS = { '01':'AL','02':'AK','04':'AZ','05':'AR','06':'CA','08':'CO','09':'CT','10':'DE','11':'DC','12':'FL','13':'GA','15':'HI','16':'ID','17':'IL','18':'IN','19':'IA','20':'KS','21':'KY','22':'LA','23':'ME','24':'MD','25':'MA','26':'MI','27':'MN','28':'MS','29':'MO','30':'MT','31':'NE','32':'NV','33':'NH','34':'NJ','35':'NM','36':'NY','37':'NC','38':'ND','39':'OH','40':'OK','41':'OR','42':'PA','44':'RI','45':'SC','46':'SD','47':'TN','48':'TX','49':'UT','50':'VT','51':'VA','53':'WA','54':'WV','55':'WI','56':'WY' };
const spath = geoPath().digits(0), states = {}, stateNames = {};
for (const f of topo.feature(us, us.objects.states).features) { const c = FIPS[f.id]; if (!c) continue; states[c] = spath(f); stateNames[c] = f.properties.name; }
const sortObj = (o) => Object.fromEntries(Object.entries(o).sort((a, b) => a[1].localeCompare(b[1], 'en')));
writeFileSync(dirname(fileURLToPath(import.meta.url)) + '/shapes.json', JSON.stringify({ world, plain, dots, names: sortObj(names), states, stateNames: sortObj(stateNames) }));
console.log(Object.keys(world).length, 'outlines', Object.keys(dots).length, 'dots', Object.keys(names).length, 'names', Object.keys(states).length, 'states');
