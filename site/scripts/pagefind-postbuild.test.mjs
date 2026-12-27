import test from "node:test"
import assert from "node:assert/strict"
import fs from "node:fs"
import path from "node:path"
import { fileURLToPath } from "node:url"

import { resolveBaseUrl, resolvePagefindBinary } from "./pagefind-postbuild.mjs"

const HERE = path.dirname(fileURLToPath(import.meta.url))
const SITE = path.resolve(HERE, "..")

test("resolveBaseUrl extrae baseUrl del config", () => {
  const config = `const config = { baseUrl: "joriza.github.io/llm-wiki" }`
  assert.equal(resolveBaseUrl(config), "https://joriza.github.io/llm-wiki/")
})

test("resolveBaseUrl falla con mensaje explícito si no encuentra baseUrl", () => {
  assert.throws(
    () => resolveBaseUrl(`const config = { pageTitle: "x" }`),
    (err) => /baseUrl/.test(err.message),
  )
  assert.throws(
    () => resolveBaseUrl(`const config = { baseUrl: "" }`),
    (err) => /baseUrl/.test(err.message),
  )
})

test("resolvePagefindBinary apunta a node_modules/.bin", () => {
  const binPosix = resolvePagefindBinary("/repo/site", "linux")
  assert.equal(binPosix, path.join("/repo/site", "node_modules", ".bin", "pagefind"))
  const binWin = resolvePagefindBinary("C:\\repo\\site", "win32")
  assert.equal(binWin, path.join("C:\\repo\\site", "node_modules", ".bin", "pagefind.cmd"))
  assert.ok(fs.existsSync(resolvePagefindBinary(SITE, process.platform)))
})

test("pagefind está fijado con versión exacta en devDependencies", () => {
  const pkg = JSON.parse(fs.readFileSync(path.join(SITE, "package.json"), "utf8"))
  const version = pkg.devDependencies?.pagefind
  assert.match(version ?? "", /^\d+\.\d+\.\d+$/)
})

test("pagefind-postbuild no invoca npx --yes pagefind", () => {
  const source = fs.readFileSync(path.join(HERE, "pagefind-postbuild.mjs"), "utf8")
  assert.equal(source.includes("npx --yes pagefind"), false)
})
