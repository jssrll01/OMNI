import { useState } from 'react'

const PER_PAGE = 3
const SORTS = {
  name: ['A to Z', (a, b) => a.id.localeCompare(b.id)],
  small: ['Smallest', (a, b) => a.size - b.size],
  large: ['Largest', (a, b) => b.size - a.size]
}
const SIZES = {
  all: ['All sizes', () => true],
  light: ['Under 200 KB', m => m.size < 204800],
  heavy: ['200 KB and up', m => m.size >= 204800]
}
const pager = 'rounded-xl border border-line bg-card px-4 py-3 text-sm disabled:opacity-40'

function Chips({ label, value, options, onChange }) {
  return <div role="group" aria-label={label} className="flex flex-wrap items-center gap-2">
    <span className="w-10 text-sm text-mute">{label}</span>
    {Object.entries(options).map(([k, [text]]) => <button key={k} aria-pressed={value === k} onClick={() => onChange(k)}
      className={`min-h-11 rounded-full border px-4 text-sm ${value === k ? 'border-accent bg-accent text-on' : 'border-line bg-card'}`}>{text}</button>)}
  </div>
}

export default function ModelList({ models, render }) {
  const [query, setQuery] = useState('')
  const [size, setSize] = useState('all')
  const [sort, setSort] = useState('name')
  const [page, setPage] = useState(1)
  const found = models
    .filter(m => m.id.toLowerCase().includes(query.trim().toLowerCase()) && SIZES[size][1](m))
    .sort(SORTS[sort][1])
  const pages = Math.max(1, Math.ceil(found.length / PER_PAGE))
  const change = set => value => { set(value); setPage(1) }
  const reset = () => { setQuery(''); setSize('all'); setPage(1) }

  return <>
    <input type="search" aria-label="Search models" placeholder="Search models" value={query} onChange={e => change(setQuery)(e.target.value)}
      className="w-full rounded-xl border border-line bg-card px-4 py-3 text-base" />
    <div className="my-4 grid gap-2">
      <Chips label="Size" value={size} options={SIZES} onChange={change(setSize)} />
      <Chips label="Sort" value={sort} options={SORTS} onChange={change(setSort)} />
    </div>
    {found.length > 0 && <ul className="divide-y divide-line overflow-hidden rounded-2xl border border-line bg-card">
      {found.slice((page - 1) * PER_PAGE, page * PER_PAGE).map(render)}
    </ul>}
    {!found.length && <p className="text-mute">No models match. <button className="underline" onClick={reset}>Clear filters</button></p>}
    {pages > 1 && <nav aria-label="Pages" className="mt-4 flex items-center justify-between">
      <button className={pager} disabled={page === 1} onClick={() => setPage(page - 1)}>Previous</button>
      <span className="text-sm text-mute" aria-live="polite">{page} of {pages}</span>
      <button className={pager} disabled={page === pages} onClick={() => setPage(page + 1)}>Next</button>
    </nav>}
  </>
}
