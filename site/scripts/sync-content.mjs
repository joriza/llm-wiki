#!/usr/bin/env node
// Sincroniza wiki/ -> site/content/ para Quartz 4.
// - Copia *.md preservando la estructura de dominios.
// - Excluye raw/, log.md, .atl/, odd/ (anti-fuga).
// - Añade frontmatter mínimo (title desde el primer H1).
// - Genera la portada index.md a partir de wiki/dominios.md.
// Uso:
//   node scripts/sync-content.mjs            # sincroniza
//   node scripts/sync-content.mjs audit DIR  # auditoría anti-fuga sobre DIR (p.ej. ../public)

import fs from "node:fs"
import path from "node:path"
import { execFileSync } from "node:child_process"
import { fileURLToPath } from "node:url"

const scriptDir = path.dirname(fileURLToPath(import.meta.url))
const siteDir = path.resolve(scriptDir, "..")
const WIKI = path.resolve(siteDir, "..", "wiki")
const CONTENT = path.join(siteDir, "content")

// Regla dura anti-fuga: segmentos raw/, .atl/, odd/ y archivo log.md, tanto en
// rutas/referencias (href, src, URLs) como en texto suelto.
const FORBIDDEN_REFERENCE_SOURCE = String.raw`(?<![a-z0-9_.-])(?:raw|odd)(?=[\\/])|(?<![a-z0-9_-])\.atl(?=[\\/])|(?<![a-z0-9_-])log\.md(?![a-z0-9_-])`
const FORBIDDEN_TEST_RE = new RegExp(FORBIDDEN_REFERENCE_SOURCE, "i")
const FORBIDDEN_GLOBAL_RE = new RegExp(FORBIDDEN_REFERENCE_SOURCE, "gi")

export function isForbiddenReference(value) {
  return FORBIDDEN_TEST_RE.test(String(value ?? ""))
}

function findForbiddenReferences(text) {
  return String(text ?? "").match(FORBIDDEN_GLOBAL_RE) ?? []
}

export function sanitizeForbiddenReferences(md) {
  // Los resúmenes citan raws como enlaces Markdown a ../../raw/...; en el sitio
  // la cita queda como texto plano (S6: sin enlace al archivo original).
  const withoutLinks = md.replace(/\[([^\]\n]+)\]\(([^)\n]+)\)/g, (m, label, url) => {
    if (isForbiddenReference(url)) return label
    return m
  })
  // Neutraliza también menciones de rutas internas en texto suelto.
  return withoutLinks.replace(FORBIDDEN_GLOBAL_RE, "[ruta interna]")
}

// Alias histórico.
export function sanitizeRawLinks(md) {
  return sanitizeForbiddenReferences(md)
}

function isForbidden(relPath) {
  return isForbiddenReference(relPath) || isForbiddenReference(`${relPath}/`)
}

function walkMd(dir, base = dir) {
  const out = []
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    const rel = path.relative(base, full)
    if (isForbidden(rel)) continue
    if (entry.isDirectory()) out.push(...walkMd(full, base))
    else if (entry.isFile() && entry.name.toLowerCase().endsWith(".md")) out.push(full)
  }
  return out
}

// Descripciones desde index.md (fuente de verdad): fila
// `| [Título](wiki/ruta/resumen.md) | descripción | dominio |` → ruta relativa a wiki/ → descripción.
export function parseIndexDescriptions(indexPath = path.resolve(siteDir, "..", "index.md")) {
  const map = new Map()
  let md
  try {
    md = fs.readFileSync(indexPath, "utf8")
  } catch {
    throw new Error(`sync-content: no se pudo leer index.md en ${indexPath}`)
  }
  if (!md.trim()) {
    throw new Error(`sync-content: index.md está vacío (${indexPath})`)
  }
  for (const line of md.split(/\r?\n/)) {
    const m = line.match(/^\|\s*\[.*?\]\(([^)]+)\)\s*\|(.+)\|\s*[^|]+\|\s*$/)
    if (!m) continue
    const rel = m[1]
      .replace(/\\/g, "/")
      .replace(/^wiki\//, "")
      .trim()
    const desc = m[2].trim()
    if (rel && desc) map.set(rel, desc)
  }
  if (map.size === 0) {
    throw new Error(
      `sync-content: index.md no contiene descripciones ni filas de catálogo (${indexPath})`,
    )
  }
  return map
}

export function loadDominios(dominiosPath = path.join(WIKI, "dominios.md")) {
  try {
    return fs.readFileSync(dominiosPath, "utf8")
  } catch {
    throw new Error(`sync-content: no se pudo leer wiki/dominios.md en ${dominiosPath}`)
  }
}

function extractTitle(md) {
  for (const line of md.split(/\r?\n/)) {
    const m = line.match(/^\s*#\s+(.+?)\s*$/)
    if (m) return m[1].replace(/\[\[|\]\]/g, "").trim()
  }
  return null
}

function withFrontmatter(md, relPath, description) {
  md = sanitizeForbiddenReferences(md)
  if (md.startsWith("---")) {
    // Ya tiene frontmatter: inyectar description si hay fila en index.md y aún no la tiene.
    if (!description) return md
    const end = md.indexOf("\n---")
    if (end === -1) return md
    const block = md.slice(0, end)
    if (/^description:/m.test(block)) return md
    return `${block}\ndescription: ${JSON.stringify(description)}${md.slice(end)}`
  }
  const title = extractTitle(md) ?? path.basename(relPath, ".md")
  const descLine = description ? `\ndescription: ${JSON.stringify(description)}` : ""
  return `---\ntitle: ${JSON.stringify(title)}${descLine}\n---\n\n${md}`
}

function clearContent() {
  fs.rmSync(CONTENT, { recursive: true, force: true })
  fs.mkdirSync(CONTENT, { recursive: true })
}

function buildIndex(dominiosMd) {
  const rows = dominiosMd
    .split(/\r?\n/)
    .filter((l) => /^\| `[^`]+\/`\s*\|/.test(l))
    .map((l) => {
      const [nameCell, scopeCell] = l
        .split("|")
        .slice(1, 3)
        .map((s) => s.trim())
      const folder = nameCell.match(/`([^`]+)\/`/)[1]
      return { folder, scope: scopeCell }
    })

  const counts = {}
  const files = walkMd(WIKI)
  for (const f of files) {
    const rel = path.relative(WIKI, f)
    const dir = path.dirname(rel)
    if (dir !== ".") {
      const top = dir.split(/[\\/]/)[0]
      counts[top] = (counts[top] ?? 0) + 1
    }
  }

  const lines = [
    "---",
    `title: "Wiki de conocimiento personal"`,
    "---",
    "",
    "# Wiki de conocimiento personal",
    "",
    "Wiki personal en español: resúmenes de fuentes organizados por dominios temáticos,",
    "mantenida a partir de notas y transcripciones originales.",
    "",
    "- Visión general: [[overview]]",
    "- Síntesis acumulativa: [[sintesis]]",
    "",
    "## Hubs de primer nivel",
    "",
    "Vista de presentación; los dominios siguen siendo carpetas.",
    "",
    "- **Investigación principal: [[educacion-ia-hub]]** (Educación e IA, con su [[sintesis-educacion-ia|síntesis viva]])",
    "- [[hubs-ia]] — IA",
    "- [[hubs-electronica-y-energia]] — Electrónica y energía",
    "- [[argentina]] — Argentina",
    "- [[hubs-hogar-y-vida-practica]] — Hogar y vida práctica",
    "- [[hubs-tecnologia-y-sociedad]] — Tecnología y sociedad",
    "- [[hubs-historia-y-archivo]] — Historia y archivo",
    "",
    "## Dominios",
    "",
  ]
  for (const d of rows) {
    const n = counts[d.folder] ?? 0
    const scope = d.scope.replace(/\[\[|\]\]/g, "")
    lines.push(`- **[${d.folder}](./${d.folder})** (${n} página${n === 1 ? "" : "s"}) — ${scope}`)
  }
  lines.push("")
  fs.writeFileSync(path.join(CONTENT, "index.md"), lines.join("\n"), "utf8")
  return { domains: rows.length, files: files.length }
}

// Meta de build para el footer: conteo de fuentes (resumen-*.md en wiki/ ANTES de copiar)
// y último commit (fecha ISO corta %as + hash corto %h) ejecutado desde la raíz del repo.
function collectBuildMeta(files) {
  const fuentes = files.filter((f) => path.basename(f).toLowerCase().startsWith("resumen-")).length
  let commitDate = null
  let commitHash = null
  const repoRoot = path.resolve(siteDir, "..")
  try {
    const out = execFileSync("git", ["log", "-1", "--format=%as|%h"], {
      cwd: repoRoot,
      encoding: "utf8",
      stdio: ["ignore", "pipe", "ignore"],
    }).trim()
    const [d, h] = out.split("|")
    if (d) commitDate = d
    if (h) commitHash = h
  } catch {
    // git no disponible o repo sin commits: el footer degrada a la fecha de build
  }
  return { commitDate, commitHash, fuentesProcesadas: fuentes }
}

function writeBuildMeta(meta) {
  // Módulo .ts generado: importable directamente por FooterCustom.tsx en el build de Quartz.
  const out = `// Generado por site/scripts/sync-content.mjs — NO editar a mano.
export interface BuildMeta {
  commitDate: string | null
  commitHash: string | null
  fuentesProcesadas: number
}

export const buildMeta: BuildMeta = ${JSON.stringify(meta, null, 2)}
`
  fs.writeFileSync(
    path.join(siteDir, "quartz", "components", "buildMeta.generated.ts"),
    out,
    "utf8",
  )
}

function sync() {
  const files = walkMd(WIKI)
  const descriptions = parseIndexDescriptions()
  const dominiosMd = loadDominios()
  writeBuildMeta(collectBuildMeta(files))
  clearContent()
  let copied = 0
  let described = 0
  for (const f of files) {
    const rel = path.relative(WIKI, f).replace(/\\/g, "/")
    const desc = descriptions.get(rel)
    if (desc) described++
    const dest = path.join(CONTENT, rel)
    fs.mkdirSync(path.dirname(dest), { recursive: true })
    fs.writeFileSync(dest, withFrontmatter(fs.readFileSync(f, "utf8"), rel, desc), "utf8")
    copied++
  }
  const stats = buildIndex(dominiosMd)
  console.log(
    `sync-content: ${copied} archivos copiados (${described} con description de index.md), ${stats.domains} dominios, portada generada.`,
  )
}

function audit(dir) {
  if (!fs.existsSync(dir)) {
    console.error(`audit: el directorio no existe: ${dir}`)
    process.exit(2)
  }
  const leaks = []
  function walk(d) {
    for (const entry of fs.readdirSync(d, { withFileTypes: true })) {
      const full = path.join(d, entry.name)
      const rel = path.relative(dir, full)
      if (isForbidden(rel)) leaks.push(rel)
      if (entry.isDirectory()) walk(full)
    }
  }
  walk(dir)
  // además, buscar referencias de ruta prohibida dentro del HTML generado
  const contentLeaks = new Set()
  function scanHtml(d) {
    for (const entry of fs.readdirSync(d, { withFileTypes: true })) {
      const full = path.join(d, entry.name)
      if (entry.isDirectory()) scanHtml(full)
      else if (/\.(html|js|css)$/.test(entry.name)) {
        const rel = path.relative(dir, full)
        const text = fs.readFileSync(full, "utf8")
        // FUGA dura: enlaces (href/src) hacia rutas prohibidas en el output generado
        const hrefRe = /(?:href|src)="([^"]*)"/g
        let hm
        while ((hm = hrefRe.exec(text))) {
          if (isForbiddenReference(hm[1])) {
            contentLeaks.add(`${rel}: ENLACE ${hm[1]}`)
          }
        }
        // FUGA dura: cualquier referencia prohibida en texto (citas incluidas)
        for (const hit of findForbiddenReferences(text)) {
          contentLeaks.add(`${rel}: TEXTO ${hit}`)
        }
      }
    }
  }
  scanHtml(dir)
  if (leaks.length) {
    console.error(`audit: FUGA — ${leaks.length} archivos prohibidos en el output:`)
    for (const l of leaks) console.error(`  ${l}`)
    process.exit(1)
  }
  if (contentLeaks.size) {
    const uniq = [...contentLeaks]
    console.error(
      `audit: FUGA — ${uniq.length} referencias prohibidas (raw/, .atl/, odd/, log.md) en el output:`,
    )
    for (const l of uniq.slice(0, 20)) console.error(`  ${l}`)
    if (uniq.length > 20) console.error(`  ... y ${uniq.length - 20} más`)
    process.exit(1)
  }
  console.log(`audit: OK — 0 archivos prohibidos en ${dir}.`)
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try {
    const mode = process.argv[2]
    if (mode === "audit") audit(path.resolve(process.argv[3] ?? path.join(siteDir, "public")))
    else sync()
  } catch (err) {
    console.error(err instanceof Error ? err.message : String(err))
    process.exitCode = 1
  }
}
