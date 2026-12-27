(async () => {
  // Vaciar "Ver mas tarde" — v6.1: extraccion multi-markup + API interna.
  // Freno: escribí __WL_STOP = true en la consola.
  const MAX_REMOVE = 4500;
  const BATCH = 50;
  window.__WL_STOP = false;
  const sleep = (ms) => new Promise(r => setTimeout(r, ms));
  const rand = (a, b) => a + Math.floor(Math.random() * (b - a));

  const ytcfg = window.ytcfg;
  const ctx = ytcfg.get('INNERTUBE_CONTEXT');
  const clientName = String(ytcfg.get('INNERTUBE_CONTEXT_CLIENT_NAME'));
  const clientVersion = ytcfg.get('INNERTUBE_CONTEXT_CLIENT_VERSION');
  const sapisid = (document.cookie.match(/(?:^|\s|;)SAPISID=([^;]+)/) || [])[1]
               || (document.cookie.match(/__Secure-3PAPISID=([^;]+)/) || [])[1];
  if (!sapisid) { console.log('✋ sin SAPISID'); return; }

  async function auth() {
    const t = Math.floor(Date.now() / 1000);
    const buf = await crypto.subtle.digest('SHA-1',
      new TextEncoder().encode(t + ' ' + sapisid + ' ' + location.origin));
    const hex = [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
    return 'SAPISIDHASH ' + t + '_' + hex;
  }

  // seen vive SOLO dentro de cada collect(): dedupe entre fuentes, no entre tandas
  function makePush() {
    const seen = new Set();
    return (out, svid, vid, title, node) => {
      if (!svid || seen.has(svid)) return;
      seen.add(svid);
      out.push({ svid, vid, title: (title||'').slice(0,60), node });
    };
  }

  // 1) markup viejo: renderer con .data
  function fromRenderers(push) {
    const out = [];
    document.querySelectorAll('ytd-playlist-video-renderer').forEach(el => {
      const d = el.data || el.__data || {};
      const svid = d.setVideoId || d.playlistSetVideoId || (d.playlistItemData && d.playlistItemData.playlistSetVideoId);
      if (svid) push(out, svid, d.videoId,
        ((el.querySelector('#video-title')||{}).textContent||''), el);
    });
    return out;
  }

  // 2) markup nuevo: lockups con setVideoId embebido en su HTML
  function fromLockups(push) {
    const out = [];
    document.querySelectorAll('yt-lockup-view-model, ytd-playlist-video-list-renderer [class*="lockup"]').forEach(el => {
      const html = el.outerHTML || '';
      const mS = html.match(/"setVideoId":"([^"]+)"/) || html.match(/set-video-id="([^"]+)"/);
      const mV = html.match(/watch\?v=([\w-]{11})/);
      if (mS) push(out, mS[1], mV ? mV[1] : null,
        ((el.querySelector('h3, a[title], yt-formatted-string[title]')||{}).textContent||''), el);
    });
    return out;
  }

  // 3) ytInitialData: snapshot embebido de la pagina
  function fromInitialData(push) {
    const out = [];
    try {
      const raw = JSON.stringify(window.ytInitialData || {});
      // el campo hoy se llama setVideoId; aceptamos ambos y ambos ordenes
      for (const re of [
        /"setVideoId":"([^"]+)"[^}]*?"videoId":"([\w-]{11})"/g,
        /"videoId":"([\w-]{11})"[^}]*?"setVideoId":"([^"]+)"/g,
        /"playlistSetVideoId":"([^"]+)"[^}]*?"videoId":"([\w-]{11})"/g
      ]) {
        let m;
        while ((m = re.exec(raw)) !== null) {
          const svid = m[1].length >= 16 ? m[1] : m[2];
          const vid = m[1].length >= 16 ? m[2] : m[1];
          push(out, svid, vid, '');
        }
      }
    } catch (e) {}
    return out;
  }

  function collect() {
    const push = makePush();
    const out = fromRenderers(push);
    fromLockups(push).forEach(i => push(out, i.svid, i.vid, i.title, i.node));
    if (!out.length) fromInitialData(push).forEach(i => push(out, i.svid, i.vid, i.title, null));
    return out;
  }

  async function removeBatch(items) {
    const res = await fetch('/youtubei/v1/browse/edit_playlist?key=' + ytcfg.get('INNERTUBE_API_KEY'), {
      method: 'POST', credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        'X-Youtube-Client-Name': clientName,
        'X-Youtube-Client-Version': clientVersion,
        'Authorization': await auth(),
        'X-Origin': 'https://www.youtube.com',
        'Origin': 'https://www.youtube.com',
        'X-Goog-AuthUser': '0'
      },
      body: JSON.stringify({ context: ctx, playlistId: 'WL',
        actions: items.map(i => ({ action: 'ACTION_REMOVE_VIDEO', setVideoId: i.svid })) })
    });
    if (!res.ok) return null; // el llamador decide (bisect)
    const j = await res.json();
    if (j.errors) console.log('ℹ errores API:', JSON.stringify(j.errors).slice(0,200));
    return items; // lista de ítems realmente removidos
  }

  // reintenta un lote partiendo en mitades hasta aislar los elementos malos
  // devuelve la lista de ítems realmente removidos; null = HTTP persistente (frenar)
  async function removeResilient(items) {
    if (items.length === 1) {
      console.log('ℹ entrada problematica salteada:', items[0].title || items[0].svid);
      return []; // salteado: no removido, no se cuenta
    }
    const mid = Math.ceil(items.length / 2);
    const a = await removeResilient(items.slice(0, mid));
    const b = a === null ? null : await removeResilient(items.slice(mid));
    if (a === null || b === null) return null; // propagar HTTP persistente
    await sleep(500);
    return [...a, ...b];
  }

  let removed = 0, noDom = 0;
  console.log('▶ Vacíado WL v6.5 (initialData setVideoId + scroll interno) — freno: __WL_STOP = true.');
  while (!window.__WL_STOP && removed < MAX_REMOVE) {
    let items = collect();
    if (!items.length) {
      // scroll en el contenedor interno de la playlist y en la ventana
      const scroller = document.querySelector('ytd-app[scrolling] #contentContainer, ytd-playlist-video-list-renderer #contents')
        || document.querySelector('ytd-app');
      if (scroller && scroller.scrollBy) scroller.scrollBy(0, 5000);
      window.scrollTo(0, document.body.scrollHeight);
      window.dispatchEvent(new Event('scroll'));
      await sleep(2500);
      items = collect();
      if (!items.length) {
        console.log('■ sin setVideoIds. DOM:', {
          renderers: document.querySelectorAll('ytd-playlist-video-renderer').length,
          lockups: document.querySelectorAll('yt-lockup-view-model').length,
          initialData: !!(window.ytInitialData)
        });
        break;
      }
    }
    let batch = items.slice(0, BATCH);
    let done = await removeBatch(batch);
    if (done === null) done = await removeResilient(batch); // 400 -> bisect
    if (done === null) { console.log('✋ HTTP persistente; F5 y repetir.'); break; }
    done.forEach(i => { if (i.node && i.node.remove) i.node.remove(); else noDom++; });
    removed += done.length;
    console.log(`✔ ${removed} removidos… (último: ${done.length ? done[done.length-1].title || '(sin titulo)' : '(ninguno)'})`);
    await sleep(rand(900, 1600));
    if (batch.every(i => !i.node)) await sleep(1200); // fuente sin DOM: dejar respirar
  }
  console.log(`■ Fin: ${removed} removidos (${noDom} de snapshot). F5 para ver el estado final.`);
})();
