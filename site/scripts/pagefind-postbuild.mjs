// Post-build de Pagefind para Quartz:
// 1. Inyecta data-pagefind-filter="Dominio:<seg>" en el <body> de cada página
//    construida (dominio = primer segmento de la ruta; raíz para sueltos).
// 2. Ejecuta Pagefind sobre public/.
// 3. Genera public/busqueda.html con PagefindUI (español + filtros abiertos).
// Uso: node scripts/pagefind-postbuild.mjs  (después de `quartz build`)
import { execSync } from "node:child_process"
import { readdirSync, readFileSync, writeFileSync, statSync } from "node:fs"
import { join, dirname, relative } from "node:path"
import { fileURLToPath } from "node:url"

const ROOT = dirname(dirname(fileURLToPath(import.meta.url))) // site/
const PUBLIC = join(ROOT, "public")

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
  const dominio = segments.length > 0 ? segments[0] : "raiz"
  if (!html.includes("data-pagefind-filter=")) {
    html = html.replace(/<body(\s|>)/, `<body data-pagefind-filter="Dominio: ${dominio}"$1`)
    writeFileSync(file, html)
  }
  tagged++
}
console.log(`pagefind-postbuild: filtro Dominio inyectado en ${tagged} páginas`)

console.log("pagefind-postbuild: indexando con Pagefind…")
execSync(`npx --yes pagefind --site public`, { cwd: ROOT, stdio: "inherit" })

const busqueda = `<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Búsqueda — wiki</title>
<link rel="stylesheet" href="/pagefind/pagefind-ui.css">
<style>body{font-family:var(--bodyFont,system-ui,sans-serif);max-width:860px;margin:2rem auto;padding:0 1rem}
#busqueda{--pagefind-ui-scale:1}</style></head>
<body>
<h1>Búsqueda en la wiki</h1>
<p>Texto completo multimorfológico sobre todo el sitio. Usá el filtro <strong>Dominio</strong> para acotar resultados a un área temática.</p>
<div id="busqueda"></div>
<script src="/pagefind/pagefind-ui.js"></script>
<script>
new PagefindUI({ element: "#busqueda", showSubResults: true, showImages: false,
  openFilters: ["Dominio"],
  translations: {
    placeholder: "Buscar en la wiki…", clear_search: "Limpiar", load_more: "Más resultados",
    search_label: "Buscar", zero_results: "Sin resultados para «[SEARCH_TERM]»",
    many_results: "[COUNT] resultados para «[SEARCH_TERM]»", one_result: "[COUNT] resultado para «[SEARCH_TERM]»",
    filters_heading: "Filtros" }});
</script></body></html>
`
writeFileSync(join(PUBLIC, "busqueda.html"), busqueda)
console.log("pagefind-postbuild: public/busqueda.html generado")
