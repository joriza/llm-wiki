(async () => {
  // fusionar-playlists.js v2.0 — UNA pegada, todo con diálogos.
  // 1) Abrí en YouTube la playlist ORIGEN (la que se vacía).
  // 2) F12 -> Console -> pegá TODO este archivo -> Enter.
  // 3) Seguí los diálogos. No editás nada, no re-ejecutás nada.
  //    La playlist origen NUNCA se borra sola: al final la borrás vos a mano.

  const sleep = (ms) => new Promise(r => setTimeout(r, ms));
  const rand  = (a, b) => a + Math.floor(Math.random() * (b - a));

  const ytcfg = window.ytcfg;
  if (!ytcfg) { alert('Corré esto dentro de youtube.com con sesión iniciada.'); return; }
  const ctx = ytcfg.get('INNERTUBE_CONTEXT');
  const clientName = String(ytcfg.get('INNERTUBE_CONTEXT_CLIENT_NAME'));
  const clientVersion = ytcfg.get('INNERTUBE_CLIENT_VERSION');
  const apiKey = ytcfg.get('INNERTUBE_API_KEY');
  const sapisid = (document.cookie.match(/(?:^|\s|;)SAPISID=([^;]+)/) || [])[1]
               || (document.cookie.match(/__Secure-3PAPISID=([^;]+)/) || [])[1];
  if (!sapisid) { alert('No estás logueado en YouTube.'); return; }

  async function auth() {
    const t = Math.floor(Date.now() / 1000);
    const buf = await crypto.subtle.digest('SHA-1',
      new TextEncoder().encode(t + ' ' + sapisid + ' ' + location.origin));
    const hex = [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
    return 'SAPISIDHASH ' + t + '_' + hex;
  }
  const headers = async () => ({
    'Content-Type': 'application/json',
    'X-Youtube-Client-Name': clientName,
    'X-Youtube-Client-Version': clientVersion,
    'Authorization': await auth(),
    'X-Origin': 'https://www.youtube.com', 'Origin': 'https://www.youtube.com',
    'X-Goog-AuthUser': '0'
  });

  const srcId = new URLSearchParams(location.search).get('list');
  if (!srcId) { alert('Abrí primero la playlist que se va a vaciar (la URL tiene que ser la de esa lista).'); return; }

  // ---- diálogos: todo el flujo con prompt/confirm ----
  let destId = prompt('Pegá acá el ID (o la URL completa) de la playlist DESTINO (donde van a ir los videos):');
  if (!destId) return;
  const m = String(destId).match(/list=([\w-]+)/);
  destId = m ? m[1] : String(destId).trim();
  if (destId === srcId) { alert('Origen y destino son la misma lista.'); return; }

  async function api(path, body) {
    const res = await fetch('/youtubei/v1/' + path + '?key=' + apiKey, {
      method: 'POST', credentials: 'include', headers: await headers(),
      body: JSON.stringify({ context: ctx, ...body })
    });
    if (!res.ok) { console.log('ℹ HTTP', res.status, 'en', path); return null; }
    return res.json();
  }

  async function listSource() {
    const out = [];
    let body = { browseId: 'VL' + srcId.replace(/^VL/, '') };
    for (let page = 0; page < 100; page++) {
      const j = await api('browse', body);
      if (!j) return null;
      const raw = JSON.stringify(j);
      for (const match of raw.matchAll(/"videoId":"([\w-]{11})"/g)) out.push(match[1]);
      const cm = raw.match(/"token":"([^"]{100,})"/);
      if (!cm) break;
      body = { continuation: cm[1] };
      await sleep(rand(400, 800));
    }
    return [...new Set(out)];
  }

  console.log('▶ contando los videos de la playlist origen…');
  const vids = await listSource();
  if (!vids) { alert('No pude leer la playlist origen.'); return; }
  if (!vids.length) { alert('La playlist origen está vacía — nada que hacer.'); return; }

  if (!confirm(`Voy a mover ${vids.length} videos.\n\nORIGEN (esta lista): ${srcId}\nDESTINO: ${destId}\n\n¿Correcto? (Aceptar = mover / Cancelar = nada)`)) return;

  let done = 0, fails = 0, attestation = false;
  for (let i = 0; i < vids.length; i += 25) {
    const j = await api('browse/edit_playlist', {
      playlistId: destId,
      actions: vids.slice(i, i + 25).map(v => ({ action: 'ACTION_ADD_VIDEO', videoId: v }))
    });
    if (!j) { if (++fails >= 3) { alert('3 lotes fallaron seguidos — se movieron ' + done + '. Probá de nuevo: los repetidos no se duplican.'); return; } }
    else {
      fails = 0;
      const applied = (j.playlistEditResults || []).length || (j.actions || []).filter(a => a.playlistItemId || a.setVideoId).length;
      if (j.runAttestationCommand && !applied) {
        attestation = true;
        console.log('⚠ YouTube respondió con un desafío de verificación (attestation) y NO aplicó el lote. Detalle:', JSON.stringify(j.actions || []).slice(0, 300));
      } else {
        console.log('ℹ lote aplicado: resultados =', applied || '(sin detalle en respuesta)');
      }
    }
    done = Math.min(i + 25, vids.length);
    console.log(`✔ ${done}/${vids.length}`);
    await sleep(rand(500, 1100));
  }
  if (attestation) {
    alert('YouTube bloqueó la edición con un desafío de verificación anti-bot (attestation). Nada se movió.\n\nSolución: cerrá otras pestañas de YouTube, recargá youtube.com, esperá 5 minutos y volvé a intentar; si persiste, hacelo a mano (Guardar en…).');
    return;
  }
  // verificación REAL: recontar el destino
  await sleep(1500);
  const destBody = { browseId: 'VL' + destId.replace(/^VL/, '') };
  const dj = await api('browse', destBody);
  const destCount = dj ? [...new Set([...JSON.stringify(dj).matchAll(/"videoId":"([\w-]{11})"/g)].map(m => m[1]))].length : -1;
  console.log('ℹ items detectados en el destino ahora:', destCount);
  alert(`Fin: ${done} lotes procesados.${destCount >= 0 ? '\n\nEl destino ahora muestra ' + destCount + ' items visibles por la API (los 5 primeros de la lista; verificá en la UI).' : ''}\n\nAhora borrá A MANO la playlist origen (${srcId}) si el destino quedó bien.`);
})();
