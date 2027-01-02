import { useEffect, useState } from 'react'

const API = 'https://api.github.com/repos/jssrll01/OMNI/releases?per_page=100'
export const RELEASES_URL = 'https://github.com/jssrll01/OMNI/releases'
const KEY = 'omni-releases-v8'
const TTL = 60 * 1000
const ZIP = /^OMNI_(ULTRA|MAX|LURE|KATHA|PEAK|EDGE|EDU|TURBO|LECT|PNL|ASTRA|NEO|PLUS)_(.+?)_V(\d+(?:\.\d+)*)\.zip$/i

const readCache = () => {
  try {
    const c = JSON.parse(localStorage.getItem(KEY))
    return Array.isArray(c?.items) ? c : null
  } catch { return null }
}

const parse = releases => releases
  .filter(r => !r.draft && !r.prerelease)
  .flatMap(r => r.assets.flatMap(a => {
    const hit = a.name.match(ZIP)
    if (!hit) return []
    return [{
      id: a.id, family: hit[1].toUpperCase(), model: hit[2].toUpperCase().replace(/[_.]+/g, ' '), version: hit[3],
      file: a.name, size: a.size, downloads: a.download_count, url: a.browser_download_url,
      notes: (r.body || '').replace(new RegExp(atob('SmVzc3JlbGwoXHMrTW9sb24pP1xzK0N1c3RvZGlv'), 'gi'), 'jssrll01').trim(), date: r.published_at
    }]
  }))

async function load(signal) {
  const all = []
  for (let page = 1; page <= 5; page++) {
    const res = await fetch(`${API}&page=${page}`, { signal, headers: { Accept: 'application/vnd.github+json' } })
    if (!res.ok) throw new Error(res.status === 403 || res.status === 429 ? 'limit' : 'failed')
    const batch = await res.json()
    all.push(...batch)
    if (batch.length < 100) break
  }
  return [...new Map(parse(all).reverse().map(i => [i.file, i])).values()]
}

export function useReleases() {
  const [state, setState] = useState(() => {
    const c = readCache()
    return c ? { status: 'ready', items: c.items } : { status: 'loading', items: [] }
  })
  const [attempt, setAttempt] = useState(0)

  useEffect(() => {
    const c = readCache()
    if (attempt === 0 && c && Date.now() - c.at < TTL) return
    const ctrl = new AbortController()
    load(ctrl.signal)
      .then(items => {
        try { localStorage.setItem(KEY, JSON.stringify({ at: Date.now(), items })) }
        catch (e) { console.warn('Release cache not saved', e) }
        setState({ status: 'ready', items })
      })
      .catch(e => {
        if (e.name === 'AbortError') return
        setState(s => s.items.length
          ? { status: 'ready', items: s.items, stale: true }
          : { status: 'error', items: [], limited: e.message === 'limit' })
      })
    return () => ctrl.abort()
  }, [attempt])

  const retry = () => {
    setState(s => s.items.length ? { ...s, stale: false } : { status: 'loading', items: [] })
    setAttempt(n => n + 1)
  }

  return { ...state, retry }
}
