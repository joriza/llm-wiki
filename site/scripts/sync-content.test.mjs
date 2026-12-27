import test from "node:test"
import assert from "node:assert/strict"
import fs from "node:fs"
import os from "node:os"
import path from "node:path"
import { spawnSync } from "node:child_process"
import { fileURLToPath } from "node:url"

import {
  isForbiddenReference,
  sanitizeForbiddenReferences,
  parseIndexDescriptions,
  loadDominios,
  withFrontmatter,
} from "./sync-content.mjs"

const SCRIPT = fileURLToPath(new URL("./sync-content.mjs", import.meta.url))

function tempDir() {
  return fs.mkdtempSync(path.join(os.tmpdir(), "sync-content-test-"))
}

function runAudit(dir) {
  return spawnSync(process.execPath, [SCRIPT, "audit", dir], {
    encoding: "utf8",
  })
}

test("isForbiddenReference detecta raw/, .atl/, odd/ y log.md en referencias y texto", () => {
  const forbidden = [
    "raw/informatica/resumen-x.md",
    "../../raw/informatica/resumen-x.md",
    ".atl/fetch_yt.py",
    "../../.atl/descarga_playlist.py",
    "odd/tasks/diseno.md",
    "../odd/tasks/diseno.md",
    "log.md",
    "wiki/log.md",
  ]
  for (const ref of forbidden) {
    assert.equal(isForbiddenReference(ref), true, `referencia: ${ref}`)
    assert.equal(isForbiddenReference(`ver ${ref} para detalle`), true, `texto: ${ref}`)
  }
})

test("isForbiddenReference no marca rutas ni palabras inocentes", () => {
  for (const ok of [
    "wiki/ciencia/resumen-rawdata.md",
    "https://example.com/pagina",
    "draw/algo.md",
    "log.mdx",
    "node_modules/pagefind/pagefind.js",
  ]) {
    assert.equal(isForbiddenReference(ok), false, ok)
  }
})

test("sanitizeForbiddenReferences neutraliza enlaces y texto de las cuatro reglas", () => {
  const cases = [
    ["raw/informatica/x.md", "raw/"],
    [".atl/fetch_yt.py", ".atl/"],
    ["odd/tasks/x.md", "odd/"],
    ["log.md", "log.md"],
  ]
  for (const [target, token] of cases) {
    const mdLink = `[etiqueta](${target})`
    const sanitizedLink = sanitizeForbiddenReferences(mdLink)
    assert.equal(isForbiddenReference(sanitizedLink), false, `enlace ${token}`)
    assert.ok(sanitizedLink.includes("etiqueta"), `conserva etiqueta ${token}`)

    const mdText = `detalle en ${target} fin`
    const sanitizedText = sanitizeForbiddenReferences(mdText)
    assert.equal(isForbiddenReference(sanitizedText), false, `texto ${token}`)
  }
})

test("isForbiddenReference detecta referencias codificadas, mayúsculas y backslashes", () => {
  const forbidden = [
    "raw%2Finformatica/x.md",
    "RAW%2Finformatica/x.md",
    "RAW/informatica/x.md",
    "LOG.MD",
    "raw\\sub\\x.md",
    "RAW\\SUB\\X.MD",
    "&#114;aw/informatica/x.md",
    "&#x72;aw/informatica/x.md",
    "raw&sol;informatica/x.md",
    "odd%2Ftasks%2Fx.md",
    ".atl%2Ffetch_yt.py",
  ]
  for (const ref of forbidden) {
    assert.equal(isForbiddenReference(ref), true, `referencia: ${ref}`)
    assert.equal(isForbiddenReference(`ver ${ref} para detalle`), true, `texto: ${ref}`)
  }
})

test("sanitizeForbiddenReferences neutraliza referencias codificadas y mayúsculas", () => {
  const cases = [
    ["raw%2Finformatica/x.md", "raw%2F"],
    ["RAW/informatica/x.md", "RAW/"],
    ["&#114;aw/informatica/x.md", "&#114;aw"],
    ["raw&sol;informatica/x.md", "raw&sol;"],
    ["log.md", "log.md"],
    ["LOG.MD", "LOG.MD"],
    ["raw\\sub\\x.md", "raw\\sub"],
  ]
  for (const [target, token] of cases) {
    const mdLink = `[etiqueta](${target})`
    const sanitizedLink = sanitizeForbiddenReferences(mdLink)
    assert.equal(isForbiddenReference(sanitizedLink), false, `enlace ${token}`)
    assert.equal(sanitizedLink, "etiqueta", `quita enlace ${token}`)

    const mdText = `detalle en ${target} fin`
    const sanitizedText = sanitizeForbiddenReferences(mdText)
    assert.equal(isForbiddenReference(sanitizedText), false, `texto ${token}`)
    assert.ok(!sanitizedText.includes(target), `neutraliza texto ${token}`)
    assert.ok(sanitizedText.includes("[ruta interna]"), `marca texto ${token}`)
  }
})

test("audit falla con referencias codificadas o mayúsculas", () => {
  const cases = [
    "raw%2Finformatica/x.md",
    "RAW/informatica/x.md",
    "&#114;aw/informatica/x.md",
    "LOG.MD",
    "raw\\sub\\x.md",
  ]
  for (const target of cases) {
    for (const [kind, html] of [
      ["enlace", `<html><body><a href="${target}">x</a></body></html>`],
      ["texto", `<html><body><p>detalle en ${target} fin</p></body></html>`],
    ]) {
      const dir = tempDir()
      try {
        fs.writeFileSync(path.join(dir, "index.html"), html)
        const r = runAudit(dir)
        assert.notEqual(r.status, 0, `${kind} ${target} debió fallar`)
        assert.match(r.stderr, /FUGA|audit/i, `${kind} ${target}`)
      } finally {
        fs.rmSync(dir, { recursive: true, force: true })
      }
    }
  }
})

test("sanitizeForbiddenReferences conserva enlaces permitidos", () => {
  const ok = "[página](./general/otra-pagina)"
  assert.equal(sanitizeForbiddenReferences(ok), ok)
})

test("audit devuelve exit 0 en un directorio limpio", () => {
  const dir = tempDir()
  try {
    fs.writeFileSync(path.join(dir, "index.html"), "<html><body>hola</body></html>")
    const r = runAudit(dir)
    assert.equal(r.status, 0, r.stderr)
  } finally {
    fs.rmSync(dir, { recursive: true, force: true })
  }
})

test("audit falla si se cuela raw/, .atl/, odd/ o log.md en enlace o texto", () => {
  const cases = ["raw/informatica/x.md", ".atl/fetch_yt.py", "odd/tasks/x.md", "log.md"]
  for (const target of cases) {
    for (const [kind, html] of [
      ["enlace", `<html><body><a href="${target}">x</a></body></html>`],
      ["texto", `<html><body><p>detalle en ${target} fin</p></body></html>`],
    ]) {
      const dir = tempDir()
      try {
        fs.writeFileSync(path.join(dir, "index.html"), html)
        const r = runAudit(dir)
        assert.notEqual(r.status, 0, `${kind} ${target} debió fallar`)
        assert.match(r.stderr, /FUGA|audit/i, `${kind} ${target}`)
      } finally {
        fs.rmSync(dir, { recursive: true, force: true })
      }
    }
  }
})

test("audit falla si hay un archivo prohibido en el output", () => {
  const dir = tempDir()
  try {
    fs.mkdirSync(path.join(dir, "raw"), { recursive: true })
    fs.writeFileSync(path.join(dir, "raw", "secreto.md"), "no debe publicarse")
    const r = runAudit(dir)
    assert.notEqual(r.status, 0)
    assert.match(r.stderr, /FUGA|audit/i)
  } finally {
    fs.rmSync(dir, { recursive: true, force: true })
  }
})

test("parseIndexDescriptions falla con mensaje claro si index.md falta o está vacío", () => {
  const dir = tempDir()
  try {
    const missing = path.join(dir, "index.md")
    assert.throws(
      () => parseIndexDescriptions(missing),
      (err) => /index\.md/.test(err.message) && /no se pudo leer|falta/i.test(err.message),
    )

    const empty = path.join(dir, "index-vacio.md")
    fs.writeFileSync(empty, "   \n\n")
    assert.throws(
      () => parseIndexDescriptions(empty),
      (err) => /index\.md/.test(err.message) && /vac[ií]o|empty/i.test(err.message),
    )

    const headerOnly = path.join(dir, "index-sin-filas.md")
    fs.writeFileSync(headerOnly, "# Índice\n\nSin filas.\n")
    assert.throws(
      () => parseIndexDescriptions(headerOnly),
      (err) => /index\.md/.test(err.message) && /descripcion|filas|cat[aá]logo/i.test(err.message),
    )
  } finally {
    fs.rmSync(dir, { recursive: true, force: true })
  }
})

test("parseIndexDescriptions sigue leyendo filas válidas", () => {
  const dir = tempDir()
  try {
    const indexPath = path.join(dir, "index.md")
    fs.writeFileSync(
      indexPath,
      "| [Título](wiki/general/resumen-x.md) | Descripción de prueba | general |\n",
    )
    const map = parseIndexDescriptions(indexPath)
    assert.equal(map.get("general/resumen-x.md"), "Descripción de prueba")
  } finally {
    fs.rmSync(dir, { recursive: true, force: true })
  }
})

test("loadDominios falla con error legible si wiki/dominios.md falta", () => {
  const dir = tempDir()
  try {
    const missing = path.join(dir, "dominios.md")
    assert.throws(
      () => loadDominios(missing),
      (err) => /dominios\.md/.test(err.message) && /no se pudo leer|falta/i.test(err.message),
    )
  } finally {
    fs.rmSync(dir, { recursive: true, force: true })
  }
})

test("withFrontmatter sanea la description inyectada desde index.md", () => {
  const out = withFrontmatter(
    "# Titulo\n\nCuerpo",
    "dominio/resumen.md",
    "Resumen que menciona raw/informatica/x.md y odd/tareas/y.md",
  )
  assert.ok(!/raw\//.test(out))
  assert.ok(!/odd\//.test(out))
  assert.ok(out.includes("[ruta interna]"))
  assert.ok(out.includes("description:"))
})
