import { useState } from 'react'

const PER_PAGE = 3
const SORTS = {
  name: ['Name A to Z', (a, b) => a.id.localeCompare(b.id)],
  small: ['Smallest first', (a, b) => a.size - b.size],
  large: ['Largest first', (a, b) => b.size - a.size]
}
const SIZES = {
  all: ['All sizes', () => true],
  light: ['Under 200 KB', m => m.size < 204800],
  heavy: ['200 KB and up', m => m.size >= 204800]
}
const field = 'w-full min-w-0 rounded-full border border-line bg-card px-5 py-3 text-base'
const pager = 'rounded-full border border-line px-5 py-3 disabled:opacity-40'

function Select({ label, value, options, onChange }) {
  return <select aria-label={label} className={field} value={value} onChange={e => onChange(e.target.value)}>
    {Object.entries(options).map(([k, [text]]) => <option key={k} value={k}>{text}</option>)}
  </select>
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
    <div className="mb-8 grid gap-3 sm:grid-cols-3">
      <input type="search" aria-label="Search models" placeholder="Search models" className={field}
        value={query} onChange={e => change(setQuery)(e.target.value)} />
      <Select label="Filter by size" value={size} options={SIZES} onChange={change(setSize)} />
      <Select label="Sort models" value={sort} options={SORTS} onChange={change(setSort)} />
    </div>
    <div className="grid gap-4">
      {found.slice((page - 1) * PER_PAGE, page * PER_PAGE).map(render)}
    </div>
    {!found.length && <p className="text-mute">No models match. <button className="underline" onClick={reset}>Clear filters</button></p>}
    {pages > 1 && <nav aria-label="Pages" className="mt-8 flex items-center justify-between">
      <button className={pager} disabled={page === 1} onClick={() => setPage(page - 1)}>Previous</button>
      <span className="text-mute" aria-live="polite">{page} of {pages}</span>
      <button className={pager} disabled={page === pages} onClick={() => setPage(page + 1)}>Next</button>
    </nav>}
  </>
}
