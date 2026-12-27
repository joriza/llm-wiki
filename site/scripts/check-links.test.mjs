import assert from "node:assert/strict"
import { spawnSync } from "node:child_process"
import fs from "node:fs"
import os from "node:os"
import path from "node:path"
import { afterEach, test } from "node:test"
import { fileURLToPath } from "node:url"

const script = path.join(path.dirname(fileURLToPath(import.meta.url)), "check-links.mjs")

const tempDirs = []
function makeTempDir() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "check-links-"))
  tempDirs.push(dir)
  return dir
}

afterEach(() => {
  for (const dir of tempDirs.splice(0)) {
    fs.rmSync(dir, { recursive: true, force: true })
  }
})

function writePage(root, rel, html) {
  const target = path.join(root, rel)
  fs.mkdirSync(path.dirname(target), { recursive: true })
  fs.writeFileSync(target, html)
}

function runCheck(dir) {
  const cwd = makeTempDir()
  return spawnSync(process.execPath, [script, dir], { cwd, encoding: "utf8" })
}

test("devuelve exit 0 cuando no hay enlaces internos rotos", () => {
  const dir = makeTempDir()
  writePage(
    dir,
    "index.html",
    '<a href="/ok" class="internal">ok</a><a href="/sub/" class="internal">sub</a><a href="/about.html" class="internal">about</a>',
  )
  writePage(dir, "ok.html", "<p>ok</p>")
  writePage(dir, "sub/index.html", "<p>sub</p>")
  writePage(dir, "about.html", "<p>about</p>")

  const result = runCheck(dir)

  assert.equal(result.status, 0, result.stderr)
  assert.match(result.stdout, /links internos verificados: 3/)
  assert.match(result.stdout, /rotos: 0/)
})

test("devuelve exit 1 cuando hay un enlace roto inyectado", () => {
  const dir = makeTempDir()
  writePage(
    dir,
    "index.html",
    '<a href="/ok" class="internal">ok</a><a href="/no-existe" class="internal">roto</a>',
  )
  writePage(dir, "ok.html", "<p>ok</p>")

  const result = runCheck(dir)

  assert.equal(result.status, 1)
  assert.match(result.stdout, /links internos verificados: 2/)
  assert.match(result.stdout, /rotos: 1/)
  assert.match(result.stdout, /no-existe/)
})

test("detecta enlaces internos cuando class va antes de href", () => {
  const dir = makeTempDir()
  writePage(
    dir,
    "index.html",
    '<a class="internal tag-link" href="/roto">roto</a><a class="internal" href="/ok">ok</a>',
  )
  writePage(dir, "ok.html", "<p>ok</p>")

  const result = runCheck(dir)

  assert.equal(result.status, 1)
  assert.match(result.stdout, /links internos verificados: 2/)
  assert.match(result.stdout, /rotos: 1/)
  assert.match(result.stdout, /roto/)
})

test("detecta enlaces internos con comillas simples y atributos en cualquier orden", () => {
  const dir = makeTempDir()
  writePage(
    dir,
    "index.html",
    "<a class='internal tag-link' href='/roto-simple'>roto</a><a href='/ok-antes' class='internal'>ok</a>",
  )
  writePage(dir, "ok-antes.html", "<p>ok</p>")

  const result = runCheck(dir)

  assert.equal(result.status, 1)
  assert.match(result.stdout, /links internos verificados: 2/)
  assert.match(result.stdout, /rotos: 1/)
  assert.match(result.stdout, /roto-simple/)
})

test("falla con mensaje claro si el directorio no existe", () => {
  const dir = path.join(makeTempDir(), "inexistente")

  const result = runCheck(dir)

  assert.equal(result.status, 1)
  assert.match(result.stderr, /directorio no encontrado/i)
})
