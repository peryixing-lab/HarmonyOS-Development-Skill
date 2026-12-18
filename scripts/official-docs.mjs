import { readFileSync, realpathSync } from 'node:fs'
import { parseArgs } from 'node:util'
import { pathToFileURL } from 'node:url'
import { failureReason, readHuawei, searchHuawei } from '../references/official-docs/huawei.mjs'
import { localDocs, openHarmony, sdkSearch } from '../references/official-docs/local.mjs'

const usage = [
  'node scripts/official-docs.mjs search <公开关键词...> [--sdk <SDK 目录>] [--limit 1-10] [--offline]',
  'node scripts/official-docs.mjs error <规则名、错误码或 - 读标准输入> [--limit 1-10] [--offline]',
  'node scripts/official-docs.mjs read <parent> [--find <文内关键词>]',
  'search 默认将关键词发送给华为开发者知识 MCP。避免输入私有信息。error 仅检索提取后的公开诊断。',
  'read 按文档 ID 联网取原文，--find 仅在本地筛选。--offline 禁止在线调用。'
].join('\n')

export function diagnostic(input) {
  // Avoid treating a private module name or a directory in a log as a rule.
  const rule = input.match(/(?:^|[(（\s])((?:arkts-(?:no|limited|implements|strict|unique|as))-[a-z0-9]+(?:-[a-z0-9]+){0,7})(?=$|[)）\s,:：])/i)
  if (rule) return rule[1].toLowerCase()
  const code = input.match(/\bTS\d{4,5}\b/i)
    ?? input.match(/(?:\b(?:error(?: code)?|ArkTS|hvigor)|错误码)\s*[:：]?\s*(\d{6,9})\b/i)
    ?? input.match(/^\s*(\d{6,9})(?=\s*(?:$|[:：]|\b(?:error|arkts)\b))/im)
  if (code) return code[1] || code[0].toUpperCase()
  for (const [pattern, phrase] of [
    [/cannot find module/i, 'Cannot find module'],
    [/cannot find name/i, 'Cannot find name'],
    [/property .+ does not exist on type/i, 'Property does not exist on type'],
    [/no overload matches this call/i, 'No overload matches this call'],
    [/is not assignable to (?:parameter of )?type/i, 'is not assignable to type'],
    [/is not a function/i, 'is not a function'],
    [/cannot be used as a component/i, 'cannot be used as a component']
  ]) if (pattern.test(input)) return phrase
  throw new Error('未识别公开诊断。请用 search 输入不含私有信息的简短关键词。')
}

function attempt(fn) {
  try { return fn() } catch (error) { return { status: 'failed', error: error.code || error.message } }
}

export async function run(args, send = fetch) {
  const { values, positionals: [command, ...terms] } = parseArgs({
    args, allowPositionals: true,
    options: { offline: { type: 'boolean' }, sdk: { type: 'string' }, limit: { type: 'string' },
      find: { type: 'string' }, help: { type: 'boolean', short: 'h' } }
  })
  if (values.help || !command) return usage
  if (command === 'read') {
    if (terms.length !== 1 || values.offline || values.sdk || values.limit || values.find?.trim() === '') {
      throw new Error('read 需要联网，只接受一个 parent 和可选的 --find 关键词。')
    }
    return readHuawei(terms[0], values.find?.trim(), send)
  }
  const limit = Number(values.limit ?? 3)
  if (!['search', 'error'].includes(command) || !terms.length || values.find !== undefined
      || (command === 'error' && values.sdk !== undefined) || values.sdk?.trim() === ''
      || !Number.isInteger(limit) || limit < 1 || limit > 10) throw new Error(usage)
  let query = terms.join(' ').trim()
  if (command === 'error') {
    const identifier = diagnostic(query === '-' ? readFileSync(0, 'utf8') : query)
    query = 'HarmonyOS 编译报错 ' + identifier
  }
  if (!query || query.startsWith('-') || query.length > 256 || /[\x00-\x1f]/.test(query)) {
    throw new Error('请输入单行公开关键词，最多 256 个字符。处理编译日志请使用 error -。')
  }
  if (!values.offline && /\/(?:Users|home|private|var|tmp)\/|[a-z]:\\|[\w.+-]+@[\w.-]+\.\w+|(?:token|password|secret|api[_-]?key)\s*[:=]|bearer\s+\S+/i.test(query)) {
    throw new Error('检索词疑似含本机路径或私有信息，请精简为公开 API、规则名或错误描述。')
  }
  const sdk = command === 'search' ? attempt(() => sdkSearch(query, limit, values.sdk)) : { status: 'skipped' }
  const local = attempt(() => localDocs(query, limit))
  let huawei = { status: 'offline', results: [] }
  if (!values.offline) {
    try {
      huawei = await searchHuawei(query, limit, send)
    } catch (error) {
      huawei = { status: 'failed', error: failureReason(error), results: [] }
    }
  }
  const fallback = huawei.status !== 'ok' ? attempt(() => openHarmony(query, limit)) : undefined
  return { query, sdk, local, huawei, openHarmony: fallback }
}

if (process.argv[1] && import.meta.url === pathToFileURL(realpathSync(process.argv[1])).href) {
  try {
    const result = await run(process.argv.slice(2))
    console.log(typeof result === 'string' ? result : JSON.stringify(result, null, 2))
    if (result.huawei?.status === 'failed') process.exitCode = 2
  } catch (error) {
    console.error(failureReason(error))
    process.exitCode = 1
  }
}
