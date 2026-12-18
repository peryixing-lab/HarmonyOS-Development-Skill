// Huawei HarmonyOS Developer Knowledge MCP. No credentials or persistent client config.
const endpoint = 'https://connect-api.cloud.huawei.com/api/developerknowledge/mcp'
const protocolVersion = '2025-03-26'

function officialUrl(value) {
  if (!URL.canParse(value)) return null
  const url = new URL(value)
  return url.origin === 'https://developer.huawei.com' && !url.username && !url.password
    && url.pathname.startsWith('/consumer/') ? url.href : null
}

function documentId(value) {
  return typeof value === 'string' && /^alliance\/document\/[a-z]{2}\/[\w./-]{1,400}$/i.test(value)
    && !value.includes('..')
}

async function connect(send) {
  const headers = { 'Content-Type': 'application/json', Accept: 'application/json, text/event-stream' }
  let sequence = 0

  async function rpc(method, params, notify = false) {
    const id = notify ? undefined : ++sequence
    const response = await send(endpoint, {
      method: 'POST', redirect: 'error', headers: { ...headers }, signal: AbortSignal.timeout(20000),
      body: JSON.stringify({ jsonrpc: '2.0', id, method, params })
    })
    if (!response.ok) throw new Error('Huawei MCP HTTP ' + response.status)
    if (method === 'initialize') {
      const session = response.headers.get('mcp-session-id')
      if (session) headers['Mcp-Session-Id'] = session
    }
    if (notify) {
      await response.body?.cancel()
      return
    }
    const message = await response.json()
    if (message.id !== id || message.error || message.result?.isError || !message.result) {
      throw new Error('Huawei MCP failed: ' + method)
    }
    return message.result
  }

  const server = await rpc('initialize', {
    protocolVersion, capabilities: {}, clientInfo: { name: 'harmonyos-development-skill', version: '1.0.0' }
  })
  if (server.protocolVersion !== protocolVersion) throw new Error('Unsupported MCP protocol version')
  await rpc('notifications/initialized', {}, true)

  return async (name, args) => {
    const data = await rpc('tools/call', { name, arguments: args })
    const payload = data.structuredContent ?? JSON.parse(data.content.find(item => item.type === 'text').text)
    if (payload.code !== 0 || !Array.isArray(payload.resultList)) {
      throw new Error('Huawei MCP invalid result: ' + name)
    }
    return payload.resultList
  }
}

async function documents(call, names) {
  const items = await call('getDocumentsById', { GetDocumentsByIdRequest: { names } })
  return new Map(items.filter(item => names.includes(item.name)).map(item => [
    item.name, { title: item.title, sourceUrl: officialUrl(item.uri), content: item.content }
  ]))
}

export async function searchHuawei(query, limit, send = fetch) {
  const call = await connect(send)
  const hits = await call('searchDocuments', { SearchDocumentsReq: { query, topK: Math.min(limit * 2, 10) } })
  const found = new Map()
  for (const { parent, content } of hits) {
    if (!documentId(parent) || !content || found.has(parent)) continue
    found.set(parent, { parent, snippet: content.slice(0, 600) })
    if (found.size === limit) break
  }
  if (hits.length && !found.size) throw new Error('Huawei MCP returned no usable document IDs')
  const results = [...found.values()]
  if (!results.length) return { status: 'empty', results }
  // Search chunks contain only a parent ID and text. Resolve real links by ID, never guess a URL.
  try {
    const full = await documents(call, [...found.keys()])
    for (const result of results) {
      const doc = full.get(result.parent)
      if (doc) Object.assign(result, { title: doc.title, sourceUrl: doc.sourceUrl })
    }
  } catch (error) {
    return { status: 'partial', results, error: failureReason(error) }
  }
  return { status: results.every(item => item.sourceUrl) ? 'ok' : 'partial', results }
}

export async function readHuawei(parent, find, send = fetch) {
  if (!documentId(parent)) throw new Error('请使用搜索结果中的 parent 文档标识。')
  const call = await connect(send)
  const doc = (await documents(call, [parent])).get(parent)
  if (!doc?.content || !doc.sourceUrl) throw new Error('未取得可核实来源的华为文档。')
  if (!find) return { parent, ...doc }
  const sections = []
  const lines = doc.content.split(/\r?\n/)
  const needle = find.toLowerCase()
  let end = 0
  for (let i = 0; i < lines.length && sections.length < 5; i++) {
    if (i < end || !lines[i].toLowerCase().includes(needle)) continue
    const start = Math.max(i - 2, 0)
    end = i + 7
    sections.push({ line: i + 1, text: lines.slice(start, end).join('\n').slice(0, 1600) })
  }
  return { parent, title: doc.title, sourceUrl: doc.sourceUrl, sections }
}

export function failureReason(error) {
  // Do not print a server response body, session ID, or the input on failure.
  if (error instanceof SyntaxError) return '华为服务未返回预期的 JSON。'
  if (error.name === 'TimeoutError') return '华为文档检索超时。'
  if (error instanceof TypeError) return error.cause?.code || '网络或文档响应异常。'
  return error.message
}
