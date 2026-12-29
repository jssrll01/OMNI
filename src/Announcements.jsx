import { useEffect, useState } from 'react'

export default function Announcements() {
  const [state, setState] = useState({ items: [], status: 'loading' })
  useEffect(() => {
    const ctrl = new AbortController()
    fetch(`${import.meta.env.BASE_URL}announcements.json`, { signal: ctrl.signal })
      .then(r => { if (!r.ok) throw new Error(); return r.json() })
      .then(list => setState({ items: [...list].sort((a, b) => b.date.localeCompare(a.date)), status: 'ready' }))
      .catch(e => { if (e.name !== 'AbortError') setState({ items: [], status: 'error' }) })
    return () => ctrl.abort()
  }, [])
  const { items, status } = state
  return <>
    <h2 className="font-display text-2xl font-semibold">Announcements</h2>
    <div className="divide-y divide-line">
      {status === 'loading' && <p className="text-mute">Loading…</p>}
      {status === 'error' && <p className="text-mute">Couldn’t load announcements. Reload to try again.</p>}
      {status === 'ready' && !items.length && <p className="text-mute">No announcements yet.</p>}
      {items.map(a => <article key={a.date + a.title} className="rise py-5 first:pt-0">
        <time className="text-sm text-mute">{a.date}</time>
        <h3 className="my-1 font-display text-lg font-semibold">{a.title}</h3>
        <p className="whitespace-pre-line text-mute">{a.body}</p>
      </article>)}
    </div>
  </>
}
