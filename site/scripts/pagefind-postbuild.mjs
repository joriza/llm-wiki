// Post-build de Pagefind para Quartz:
// 1. Inyecta data-pagefind-filter="Dominio:<seg>" en el <body> de cada página
//    construida (dominio = primer segmento de la ruta; raiz para sueltos).
// 2. Ejecuta Pagefind sobre public/.
// 3. Genera public/busqueda.html con la API JS de Pagefind:
//    modo oscuro por preferencia del sistema y solo filtros con conteo > 0.
// Uso: node scripts/pagefind-postbuild.mjs  (después de `quartz build`)
import { execSync } from "node:child_process"
import { readdirSync, readFileSync, writeFileSync, statSync } from "node:fs"
import { join, dirname, relative } from "node:path"
import { fileURLToPath } from "node:url"

const ROOT = dirname(dirname(fileURLToPath(import.meta.url))) // site/
const PUBLIC = join(ROOT, "public")
const REPO = dirname(ROOT)
// dominios reales = carpetas de primer nivel de wiki/ (excluye entidades, hubs, mapas y sueltos)
const DOMINIOS = new Set(
  readdirSync(join(REPO, "wiki"), { withFileTypes: true })
    .filter(e => e.isDirectory() && !new Set(["entidades", "hubs", "mapas"]).has(e.name))
    .map(e => e.name)
)

function walkHtml(dir, acc = []) {
  for (const entry of readdirSync(dir)) {
    const p = join(dir, entry)
    if (statSync(p).isDirectory()) walkHtml(p, acc)
    else if (entry.endsWith(".html")) acc.push(p)
  }
  return acc
}

const files = walkHtml(PUBLIC)
let tagged = 0
for (const file of files) {
  let html = readFileSync(file, "utf8")
  const rel = relative(PUBLIC, file).replaceAll("\\", "/")
  const segments = rel.split("/").slice(0, -1)
  const dominio = segments.length > 0 && DOMINIOS.has(segments[0]) ? segments[0] : "otros"
  const nuevo = /<body(\s[^>]*?)? data-pagefind-filter="[^"]*"/.test(html)
    ? html.replace(/(<body[^>]*?) data-pagefind-filter="[^"]*"/, `$1 data-pagefind-filter="Dominio: ${dominio}"`)
    : html.replace(/<body(\s|>)/, `<body data-pagefind-filter="Dominio: ${dominio}"$1`)
  if (nuevo !== html) writeFileSync(file, nuevo)
  tagged++
}
console.log(`pagefind-postbuild: filtro Dominio inyectado en ${tagged} páginas`)

console.log("pagefind-postbuild: indexando con Pagefind…")
execSync(`npx --yes pagefind --site public`, { cwd: ROOT, stdio: "inherit" })

// La plantilla emite HTML literal: los ${} que pertenecen al script embebido van escapados (\${}).
const busqueda = `<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Búsqueda — wiki</title>
<style>
  :root{--bg:#faf8f1;--fg:#2e2e2e;--muted:#6b6b6b;--accent:#284b63;--chip:#ecebe4;--chip-on:#284b63;--chip-on-fg:#fff;--border:#dcd9cf}
  @media (prefers-color-scheme: dark){:root{--bg:#1e1e21;--fg:#d6d5cd;--muted:#96948c;--accent:#7aa2c4;--chip:#2c2c31;--chip-on:#7aa2c4;--chip-on-fg:#1e1e21;--border:#3a3a40}}
  body{font-family:system-ui,sans-serif;background:var(--bg);color:var(--fg);max-width:900px;margin:2rem auto;padding:0 1rem}
  #q{width:100%;padding:.7rem 1rem;font-size:1.1rem;background:var(--chip);color:var(--fg);border:1px solid var(--border);border-radius:.5rem;box-sizing:border-box}
  #filtros{margin:1rem 0;display:flex;flex-wrap:wrap;gap:.4rem}
  .chip{padding:.25rem .7rem;border-radius:1rem;border:1px solid var(--border);background:var(--chip);color:var(--fg);cursor:pointer;font-size:.85rem}
  .chip.on{background:var(--chip-on);color:var(--chip-on-fg);border-color:var(--chip-on)}
  .chip .n{opacity:.6;margin-left:.35rem}
  #res{margin-top:1.5rem}
  .res{margin-bottom:1.2rem}
  .res a{color:var(--accent);text-decoration:none;font-weight:600;font-size:1.05rem}
  .res .meta{color:var(--muted);font-size:.8rem;margin-left:.5rem}
  .res .ex{margin:.25rem 0 0;color:var(--muted);font-size:.9rem}
  .res .ex mark{background:transparent;color:var(--accent);font-weight:700}
  #estado{color:var(--muted)}
</style></head>
<body>
<h1>Búsqueda en la wiki</h1>
<input id="q" type="search" placeholder="Buscar en la wiki…" autocomplete="off">
<div id="filtros"></div>
<p id="estado">Escribí para buscar…</p>
<div id="res"></div>
<script type="module">
const pf = await import("/pagefind/pagefind.js");
await pf.options({ bundlePath: "/pagefind/" });
const activos = new Set();
const q = document.getElementById("q");
const filtrosBox = document.getElementById("filtros");
const res = document.getElementById("res");
const estado = document.getElementById("estado");
let timer = null;

async function renderFiltros(otrosFiltros) {
  const filtros = await pf.filters(otrosFiltros);
  const dominio = (filtros && filtros.Dominio) ? filtros.Dominio : {};
  filtrosBox.textContent = "";
  const pares = Object.entries(dominio).filter(function (par) { return par[1] > 0; });
  pares.sort(function (a, b) { return b[1] - a[1]; });
  for (const par of pares) {
    const v = par[0];
    const boton = document.createElement("button");
    boton.className = "chip" + (activos.has(v) ? " on" : "");
    boton.appendChild(document.createTextNode(v));
    const contador = document.createElement("span");
    contador.className = "n";
    contador.textContent = String(par[1]);
    boton.appendChild(contador);
    boton.onclick = function () {
      if (activos.has(v)) { activos.delete(v); } else { activos.add(v); }
      correr();
    };
    filtrosBox.appendChild(boton);
  }
}

async function correr() {
  const filtros = { Dominio: Array.from(activos) };
  const t = q.value.trim();
  if (!t && activos.size === 0) {
    estado.textContent = "Escribí para buscar…";
    res.textContent = "";
    filtrosBox.textContent = "";
    return;
  }
  const busqueda = await pf.search(t, { filters: filtros });
  estado.textContent = busqueda.results.length + " resultado(s)";
  const otros = {};
  for (const clave of Object.keys(filtros)) {
    if (filtros[clave].length > 0) otros[clave] = filtros[clave];
  }
  await renderFiltros(otros);
  res.textContent = "";
  const top = busqueda.results.slice(0, 20);
  const datos = await Promise.all(top.map(function (r) { return r.data(); }));
  for (const d of datos) {
    const div = document.createElement("div");
    div.className = "res";
    const enlace = document.createElement("a");
    enlace.href = d.url;
    enlace.textContent = (d.meta && d.meta.title) ? d.meta.title : d.url;
    div.appendChild(enlace);
    const partes = d.url.split("/").filter(Boolean);
    const meta = document.createElement("span");
    meta.className = "meta";
    meta.textContent = partes.length > 1 ? partes[0] : "raiz";
    div.appendChild(meta);
    if (d.excerpt) {
      const doc = new DOMParser().parseFromString('<div id="x">' + d.excerpt + "</div>", "text/html");
      const ex = doc.getElementById("x");
      ex.className = "ex";
      div.appendChild(ex);
    }
    res.appendChild(div);
  }
}

q.addEventListener("input", function () {
  clearTimeout(timer);
  timer = setTimeout(correr, 200);
});
await renderFiltros({});
</script></body></html>
`
writeFileSync(join(PUBLIC, "busqueda.html"), busqueda)
console.log("pagefind-postbuild: public/busqueda.html generado")
