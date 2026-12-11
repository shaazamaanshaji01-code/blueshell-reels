// Owner's private dashboard (owner, 11 Dec: no Discord). Installable PWA at /dash?k=<key>, Web Push notifications.
// Every alert the engine used to send to Discord goes to the dashboard feed (KV "dash_feed") and, when marked urgent
// (ping), a push notification. Python jobs keep posting Discord-style JSON {"content": "..."}: their DISCORD_WEBHOOK
// secret is set to <worker>/dash/ingest?k=<ingest key>, so no job code changes.
// Keys: HMAC of ADMIN_KEY with "dash:<version>" / "ingest"; version in KV "dash_ver" (the Rotate button bumps it).

const enc = new TextEncoder();
const b64u = buf => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const fromB64u = s => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/") + "===".slice((s.length + 3) % 4)), c => c.charCodeAt(0));
async function hmac(env, msg) {
  const k = await crypto.subtle.importKey("raw", enc.encode(String(env.ADMIN_KEY || env.VERIFY_TOKEN || "bs")), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return [...new Uint8Array(await crypto.subtle.sign("HMAC", k, enc.encode(msg)))].slice(0, 16).map(b => b.toString(16).padStart(2, "0")).join("");
}
const getJ = async (env, k, d) => { const v = await env.STATE.get(k); return v ? JSON.parse(v) : d; };
export async function dashKey(env) { return hmac(env, "dash:" + ((await env.STATE.get("dash_ver")) || "1")); }
export async function ingestKey(env) { return hmac(env, "ingest"); }

// ---- feed + push ----
export async function dashAlert(env, content, ping = false) {
  const feed = await getJ(env, "dash_feed", []);
  feed.unshift({ t: Date.now(), ping: !!ping, text: String(content).slice(0, 6000) });
  await env.STATE.put("dash_feed", JSON.stringify(feed.slice(0, 300)));
  if (ping || /lead|phone|missed|❌|⚠️|failed|error/i.test(String(content).slice(0, 120))) await pushAll(env);
}
async function vapid(env) {
  let v = await getJ(env, "vapid", null);
  if (v) return v;
  const kp = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]);
  v = { priv: await crypto.subtle.exportKey("jwk", kp.privateKey), pub: b64u(await crypto.subtle.exportKey("raw", kp.publicKey)) };
  await env.STATE.put("vapid", JSON.stringify(v)); return v;
}
async function vapidJwt(env, aud) {
  const v = await vapid(env);
  const key = await crypto.subtle.importKey("jwk", v.priv, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  const h = b64u(enc.encode(JSON.stringify({ typ: "JWT", alg: "ES256" })));
  const p = b64u(enc.encode(JSON.stringify({ aud, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub: "mailto:shaazamaan@blueshellcruise.com" })));
  const sig = await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, key, enc.encode(h + "." + p));
  return { jwt: `${h}.${p}.${b64u(sig)}`, pub: v.pub };
}
async function pushAll(env) {   // payload-less push: the service worker fetches the newest feed item and shows it
  const subs = await getJ(env, "push_subs", []); if (!subs.length) return;
  const keep = [];
  for (const s of subs) {
    try {
      const { jwt, pub } = await vapidJwt(env, new URL(s.endpoint).origin);
      const r = await fetch(s.endpoint, { method: "POST", headers: { TTL: "86400", Urgency: "high", Authorization: `vapid t=${jwt}, k=${pub}` } });
      if (r.status !== 404 && r.status !== 410) keep.push(s);
    } catch { keep.push(s); }
  }
  if (keep.length !== subs.length) await env.STATE.put("push_subs", JSON.stringify(keep));
}

// ---- pages ----
const CSS = `body{font-family:system-ui,sans-serif;margin:0;background:#0b1d2a;color:#e8f1f6}header{position:sticky;top:0;background:#0f2a3c;padding:12px 16px;display:flex;justify-content:space-between;align-items:center}h1{font-size:18px;margin:0}main{padding:12px 16px;max-width:760px;margin:auto}.card{background:#13344a;border-radius:12px;padding:12px 14px;margin:10px 0;white-space:pre-wrap;line-height:1.45}.ping{border-left:4px solid #ffb347}.t{color:#8fb3c8;font-size:12px;margin-bottom:4px}a{color:#7fd3ff}button{background:#1f8ac0;color:#fff;border:0;border-radius:10px;padding:10px 14px;font-size:15px;margin:4px 6px 4px 0}nav a{margin-right:14px}`;
function page(title, body, k) {
  return new Response(`<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>${title}</title><link rel=manifest href="/dash/manifest.json?k=${k}"><meta name=theme-color content="#0f2a3c"><style>${CSS}</style></head><body>${body}</body></html>`, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
}
const esc = v => String(v || "").replace(/[<>&"]/g, c => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;" }[c]));
const linkify = t => esc(t).replace(/https?:\/\/[^\s<]+/g, m => `<a href="${m}">${m.length > 60 ? m.slice(0, 57) + "…" : m}</a>`);

export async function dashRoute(req, env, u, extra = {}) {
  const k = u.searchParams.get("k") || "";
  if (u.pathname === "/dash/ingest") {   // Discord-compatible: {"content": "..."}
    if (k !== await ingestKey(env)) return new Response("no", { status: 403 });
    let c = ""; try { const b = await req.json(); c = b.content || b.text || ""; } catch {}
    if (c) await dashAlert(env, c, /@everyone/.test(c)); return new Response(null, { status: 204 });
  }
  if (u.pathname === "/dash/claim") {   // one-time: the first open (the owner, right after the first deploy) gets the private link
    if (await env.STATE.get("dash_claimed")) return new Response("Already claimed. Use your saved dashboard link, or the New private link button inside it.", { status: 403 });
    await env.STATE.put("dash_claimed", String(Date.now()));
    return Response.redirect(`${u.origin}/dash?k=${await dashKey(env)}`, 302);
  }
  if (u.pathname === "/dash/sw.js") return new Response(SW, { headers: { "content-type": "text/javascript", "cache-control": "no-store" } });
  const ok = k && k === await dashKey(env);
  if (u.pathname === "/dash/manifest.json") return new Response(JSON.stringify({ name: "BlueShell Dashboard", short_name: "BlueShell", start_url: `/dash?k=${k}`, display: "standalone", background_color: "#0b1d2a", theme_color: "#0f2a3c", icons: [{ src: "/dash/icon.svg", sizes: "any", type: "image/svg+xml" }] }), { headers: { "content-type": "application/manifest+json" } });
  if (u.pathname === "/dash/icon.svg") return new Response(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><rect width="96" height="96" rx="20" fill="#0f2a3c"/><path d="M14 58h68l-10 14H24z" fill="#7fd3ff"/><rect x="28" y="40" width="40" height="16" rx="3" fill="#e8f1f6"/><path d="M10 78q9-6 19 0t19 0 19 0 19 0" stroke="#1f8ac0" stroke-width="4" fill="none"/></svg>`, { headers: { "content-type": "image/svg+xml" } });
  if (!ok) return new Response("Link not valid.", { status: 403 });
  if (u.pathname === "/dash/feed") return new Response(JSON.stringify((await getJ(env, "dash_feed", [])).slice(0, 50)), { headers: { "content-type": "application/json", "cache-control": "no-store" } });
  if (u.pathname === "/dash/vapid") return new Response((await vapid(env)).pub);
  if (u.pathname === "/dash/sub" && req.method === "POST") {
    const s = await req.json(); const subs = (await getJ(env, "push_subs", [])).filter(x => x.endpoint !== s.endpoint);
    subs.push({ endpoint: s.endpoint, t: Date.now() }); await env.STATE.put("push_subs", JSON.stringify(subs.slice(-10)));
    await dashAlert(env, "🔔 Notifications switched on for this device.", true); return new Response("ok");
  }
  if (u.pathname === "/dash/rotate" && req.method === "POST") {
    const v = String(+((await env.STATE.get("dash_ver")) || "1") + 1); await env.STATE.put("dash_ver", v); await env.STATE.put("push_subs", "[]");
    const nk = await dashKey(env); return Response.redirect(`${u.origin}/dash?k=${nk}`, 303);
  }
  // main page
  const feed = await getJ(env, "dash_feed", []);
  const boardLink = extra.boardLink ? await extra.boardLink() : "";
  const items = feed.slice(0, 80).map(f => `<div class="card ${f.ping ? "ping" : ""}"><div class="t">${new Date(f.t + 5.5 * 3600e3).toISOString().slice(0, 16).replace("T", " ")} IST</div>${linkify(f.text)}</div>`).join("") || `<div class="card">Nothing yet. Leads, daily reports and alerts appear here.</div>`;
  return page("BlueShell Dashboard", `<header><h1>🛥 BlueShell</h1><nav>${boardLink ? `<a href="${boardLink}">Leads board</a>` : ""}</nav></header><main>
<button id=nb>🔔 Turn on notifications</button><form method=post action="/dash/rotate?k=${k}" style="display:inline" onsubmit="return confirm('Make a new private link? The old link stops working.')"><button>🔑 New private link</button></form>
<p style="color:#8fb3c8;font-size:13px">Tip: open this page on your phone and use "Add to Home Screen" to install it as an app.</p>
${items}</main>
<script>
const K=${JSON.stringify(k)};
if('serviceWorker' in navigator) navigator.serviceWorker.register('/dash/sw.js');
document.getElementById('nb').onclick=async()=>{try{
 const p=await Notification.requestPermission(); if(p!=='granted'){alert('Notifications were not allowed.');return;}
 const reg=await navigator.serviceWorker.ready; const pub=await (await fetch('/dash/vapid?k='+K)).text();
 const raw=Uint8Array.from(atob(pub.replace(/-/g,'+').replace(/_/g,'/')+'==='.slice((pub.length+3)%4)),c=>c.charCodeAt(0));
 const s=await reg.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:raw});
 await fetch('/dash/sub?k='+K,{method:'POST',body:JSON.stringify(s)}); localStorage.setItem('bsk',K); alert('Notifications on ✅');
}catch(e){alert('Could not turn on notifications: '+e.message)}};
try{localStorage.setItem('bsk',K)}catch(e){}
if('serviceWorker' in navigator) navigator.serviceWorker.ready.then(r=>r.active&&r.active.postMessage({k:K}));
</script>`, k);
}

const SW = `self.addEventListener('install',e=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
async function key(){const c=await clients.matchAll({includeUncontrolled:true});for(const w of c){const m=new URL(w.url).searchParams.get('k');if(m)return m}return (await caches.open('bs').then(c=>c.match('k')).then(r=>r&&r.text()))||''}
self.addEventListener('message',e=>{if(e.data&&e.data.k)caches.open('bs').then(c=>c.put('k',new Response(e.data.k)))});
self.addEventListener('push',e=>e.waitUntil((async()=>{let body='New update on your dashboard';try{const k=await key();const f=await (await fetch('/dash/feed?k='+k)).json();if(f[0])body=f[0].text.slice(0,180)}catch(x){}
await self.registration.showNotification('BlueShell',{body,icon:'/dash/icon.svg',badge:'/dash/icon.svg',tag:'bs',renotify:true,data:{}})})()));
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil((async()=>{const k=await key();const c=await clients.matchAll({type:'window'});if(c[0])return c[0].focus();return clients.openWindow('/dash?k='+k)})())});`;
