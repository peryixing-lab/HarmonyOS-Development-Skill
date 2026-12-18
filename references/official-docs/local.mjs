import { spawnSync } from 'node:child_process'
import { existsSync, readFileSync, readdirSync } from 'node:fs'
import { basename, join, relative, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

function sdkRoots(override) {
  const home = override || process.env.DEVECO_SDK_HOME || process.env.HOS_SDK_HOME
    || process.env.OHOS_SDK_HOME || process.env.OHOS_SDK
    || (process.platform === 'darwin' && '/Applications/DevEco-Studio.app/Contents/sdk')
  if (!home) return []
  const candidates = []
  for (const base of [resolve(home), resolve(home, 'default')]) {
    for (const dir of ['openharmony/ets', 'hms/ets', 'ets', '']) {
      const root = join(base, dir)
      if (basename(root) === 'ets' && existsSync(join(root, 'api'))) candidates.push(root)
    }
    if (candidates.length) break
  }
  return candidates
}

function version(root) {
  for (const name of ['oh-uni-package.json', 'uni-package.json']) {
    try {
      const info = JSON.parse(readFileSync(join(root, name), 'utf8'))
      return info.version ?? info.platformVersion ?? null
    } catch { /* SDK distributions use different manifests. */ }
  }
  return null
}

function* declarations(directory) {
  if (!existsSync(directory)) return
  for (const entry of readdirSync(directory, { withFileTypes: true })) {
    const path = join(directory, entry.name)
    if (entry.isDirectory()) yield* declarations(path)
    if (entry.isFile() && /\.d\.e?ts$/.test(entry.name)) yield path
  }
}

function tags(lines, index) {
  const found = []
  for (let n = index - 1; n >= 0 && n >= index - 80; n--) {
    const line = lines[n].trim()
    if (!line.startsWith('*') && !line.startsWith('/**')) break
    if (/^\*\s+@(since|deprecated|useinstead|syscap|permission|atomicservice|form|stagemodelonly)\b/.test(line)) {
      found.unshift(line.slice(1).trim().slice(0, 220))
    }
    if (line.startsWith('/**')) break
  }
  return found
}

export function sdkSearch(query, limit, override) {
  const roots = sdkRoots(override).map(path => ({ path, version: version(path) }))
  if (!roots.length) return { status: 'unavailable', results: [] }
  const kit = query.match(/@kit\.\w+/i)?.[0]
  const symbols = query.replace(/@kit\.\w+/gi, '').match(/[A-Za-z_]\w*/g) ?? []
  const words = [...new Set(symbols.filter(word => word.length > 1 && !/^(api|sdk|harmonyos|arkui|arkts|ohos|kit)$/i.test(word)))].slice(0, 6)
  if (!words.length && !kit) return { status: 'no-symbol', roots, results: [] }
  const member = query.match(/\.([A-Za-z_]\w*)(?:\s|$|\()/)?.[1]
  const matches = []
  const symbol = new RegExp('\\b(' + words.join('|') + ')\\b', 'i')
  for (const { path, version } of roots) {
    for (const group of ['api', 'component', 'kits']) {
      for (const file of declarations(join(path, group))) {
        const fileName = basename(file).toLowerCase().replace(/\.d\.e?ts$/, '')
        if (kit?.toLowerCase() === fileName) {
          matches.push({ score: 14, path, version, file: relative(path, file), module: kit })
        }
        if (!words.length) continue
        const text = readFileSync(file, 'utf8')
        if (!symbol.test(text)) continue
        const lines = text.split(/\r?\n/)
        const fileMatch = words.some(word => fileName.split('.').includes(word.toLowerCase()))
        for (let i = 0; i < lines.length; i++) {
          const line = lines[i].trim()
          if (!line || /^[*/]/.test(line)) continue
          const match = symbol.exec(line)
          if (!match) continue
          const prefix = line.slice(0, match.index)
          const definition = /(?:^|\b(?:namespace|class|var|const|type|interface|function|enum|static|readonly|get|set) )$/.test(prefix)
          const score = 16 * definition + 8 * words.includes(match[0]) + 4 * (match[0] === member)
            + 2 * fileMatch + Number(group !== 'kits')
          matches.push({ score, path, version, file: relative(path, file), line: i + 1,
            declaration: line.slice(0, 300), tags: tags(lines, i) })
        }
      }
    }
  }
  matches.sort((a, b) => b.score - a.score)
  return { status: matches.length ? 'ok' : 'empty', roots,
    results: matches.slice(0, limit).map(({ score, ...item }) => item) }
}

function bundled(script, args) {
  const file = fileURLToPath(new URL(script, import.meta.url))
  const run = spawnSync(process.execPath, [file, ...args], { encoding: 'utf8', timeout: 8000 })
  if (run.status !== 0) throw new Error('无法读取包内文档索引。')
  return JSON.parse(run.stdout)
}

export function localDocs(query, limit, invoke = spawnSync) {
  const search = invoke('devecocli', ['docs', 'search', query, '--format', 'json', '--limit', String(limit)],
    { encoding: 'utf8', timeout: 8000, windowsHide: true })
  let deveco = { status: search.error?.code === 'ENOENT' ? 'unavailable' : 'failed' }
  if (search.status === 0) {
    try {
      deveco = { status: 'ok', results: JSON.parse(search.stdout) }
    } catch {
      // DevEco CLI truncates some JSON responses. Do not follow arbitrary file paths in its output.
      deveco = { status: 'preview', preview: search.stdout.slice(-5000) }
    }
  }
  const practices = bundled('../design-to-arkui/references/capabilities/hmos-d2a-arkui-component-best-practices/scripts/search-practices.mjs',
    [query, '--json', '--limit=' + limit])
  const card = 'references/arkts-arkui-coding/references/quick-apis/18-error-code.md'
  const diagnostics = []
  const lines = readFileSync(new URL('../../' + card, import.meta.url), 'utf8').split(/\r?\n/)
  const keywords = query.toLowerCase().split(/\s+/)
  for (const [index, line] of lines.entries()) {
    const row = line.match(/^\| \*\*(.+?)\*\* \| (.+?) \|/)
    if (row && keywords.includes(row[1].toLowerCase())) {
      diagnostics.push({ id: row[1], hint: row[2], file: card, line: index + 1 })
    }
  }
  return { deveco, diagnostics,
    practices: practices.results.map(({ title, url, scenario }) => ({ title, sourceUrl: url, scenario })) }
}

export function openHarmony(query, limit) {
  const docs = bundled('../../scripts/knowledge.mjs', ['search', ...query.split(/\s+/)])
  return { source: docs.source, sourceSha: docs.sourceSha, license: docs.license,
    results: docs.results.slice(0, limit).map(({ id, title, sourceUrl, excerpted }) => ({ id, title, sourceUrl, excerpted })) }
}
