// Paradigm motion relay (v9.12, #259): receives a motion the Animator learned from a video (only the movement:
// 33 body points a frame, no picture, no file name) and files it in a GitHub repository as one JSON file.
// It runs as a Cloudflare Worker, so the GitHub token stays on the server and never reaches the web page.
//
// Settings (Worker > Settings > Variables):
//   GITHUB_TOKEN  secret: a fine-grained token with "Contents: read and write" on the motions repository only
//   REPO          e.g. polarisXLVI/Paradigm-Motions
//   ORIGIN        the site allowed to send, e.g. https://polarisxlvi.github.io
const MAX_BYTES = 600_000, MAX_FRAMES = 601;
const cors = origin => ({ 'Access-Control-Allow-Origin': origin, 'Access-Control-Allow-Methods': 'POST',
  'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Max-Age': '86400', 'Vary': 'Origin' });
const json = (status, body, origin) => new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', ...cors(origin) } });
const num = x => typeof x === 'number' && Number.isFinite(x) && Math.abs(x) < 100;
function check(m) {
  if (!m || m.v !== 1 || typeof m.id !== 'string' || !/^m[a-z0-9]{6,24}$/.test(m.id)) return 'bad id or version';
  if (!(m.fps >= 5 && m.fps <= 60) || !Number.isInteger(m.n) || m.n < 2 || m.n > MAX_FRAMES) return 'bad length';
  if (!Array.isArray(m.P) || m.P.length !== m.n || !m.P.every(f => Array.isArray(f) && f.length === 99 && f.every(num))) return 'bad points';
  if (!Array.isArray(m.AIR) || m.AIR.length !== m.n || !m.AIR.every(num)) return 'bad air';
  return '';
}
export default {
  async fetch(req, env) {
    const origin = env.ORIGIN || 'https://polarisxlvi.github.io';
    // the browser's check before sending: an empty answer (a 204 can't carry a body)
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(origin) });
    if (req.method !== 'POST') return json(405, { error: 'POST only' }, origin);
    if (req.headers.get('Origin') !== origin) return json(403, { error: 'origin not allowed' }, origin);
    const text = await req.text();
    if (text.length > MAX_BYTES) return json(413, { error: 'too large' }, origin);
    let m; try { m = JSON.parse(text) } catch (e) { return json(400, { error: 'not JSON' }, origin) }
    const bad = check(m); if (bad) return json(400, { error: bad }, origin);
    // keep only the fields Paradigm sends, so nothing else can be filed
    const rec = { v: 1, id: m.id, fps: m.fps, n: m.n, P: m.P, AIR: m.AIR, app: String(m.app || '').slice(0, 40), received: new Date().toISOString() };
    const path = `motions/${rec.received.slice(0, 7)}/${m.id}.json`;
    const r = await fetch(`https://api.github.com/repos/${env.REPO}/contents/${path}`, { method: 'PUT', headers: {
      'Authorization': `Bearer ${env.GITHUB_TOKEN}`, 'Accept': 'application/vnd.github+json', 'User-Agent': 'paradigm-motion-relay' },
      body: JSON.stringify({ message: `motion ${m.id}`, content: btoa(JSON.stringify(rec)) }) });
    // 422: already filed (the same motion sent twice) counts as done
    return r.ok || r.status === 422 ? json(200, { ok: true }, origin) : json(502, { error: 'could not file it' }, origin);
  }
};
