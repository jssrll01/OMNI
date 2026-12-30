import { useState } from 'react'
import { ChevronDown, Download } from 'lucide-react'
import { RELEASES_URL } from './releases.js'

const FAMILIES = [
  ['ULTRA', 'Skills for code.'],
  ['MAX', 'Skills for research.'],
  ['LURE', 'Skills for psychology and communication.']
]
const PAGE = 3
const size = n => n > 1048576 ? (n / 1048576).toFixed(1) + ' MB' : Math.ceil(n / 1024) + ' KB'
const day = d => new Date(d).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
const byVersion = (a, b) => b.version.localeCompare(a.version, undefined, { numeric: true })

// one entry per model, newest version first; most recently released model first
const group = list => {
  const models = {}
  for (const item of list) (models[item.model] ||= []).push(item)
  return Object.values(models)
    .map(v => v.sort(byVersion))
    .sort((a, b) => b[0].date.localeCompare(a[0].date) || a[0].model.localeCompare(b[0].model))
}

function Row({ item, title, latest, open, onToggle }) {
  const panel = `notes-${item.id}`
  return <li>
    <div className="rel-main">
      <strong>{title}{latest && <span className="tag">Latest</span>}</strong>
      <small>V{item.version} · {size(item.size)} · {day(item.date)}</small>
      <small>{item.downloads.toLocaleString('en-US')} downloads</small>
    </div>
    <a className="btn alt" href={item.url} aria-label={`Download OMNI ${item.family} ${item.model} version ${item.version}`}>
      <Download size={18} />Download
    </a>
    {item.notes && <>
      <button type="button" className="toggle" aria-expanded={open} aria-controls={panel} onClick={onToggle}>
        Notes and version <ChevronDown size={16} />
      </button>
      <div id={panel} className={open ? 'panel open' : 'panel'} inert={!open}>
        <div><p className="notes">{item.notes}</p></div>
      </div>
    </>}
  </li>
}

export default function Releases({ status, items, stale, limited, retry }) {
  const [query, setQuery] = useState('')
  const [family, setFamily] = useState('ALL')
  const [model, setModel] = useState(null)
  const [pages, setPages] = useState({})
  const [openId, setOpenId] = useState(null)
  const q = query.trim().toLowerCase()

  const suites = FAMILIES.filter(([key]) => family === 'ALL' || family === key).map(([key, text]) => ({
    key, text,
    models: group(items.filter(i => i.family === key && `omni ${key} ${i.model}`.toLowerCase().includes(q)))
  })).filter(s => s.models.length)

  const toggle = id => setOpenId(current => current === id ? null : id)
  const row = (item, title, latest) =>
    <Row key={item.id} item={item} title={title} latest={latest} open={openId === item.id} onToggle={() => toggle(item.id)} />
  const chooseFamily = f => { setFamily(f); setModel(null); setPages({}); setOpenId(null) }
  const turn = (key, page) => { setPages(p => ({ ...p, [key]: page })); setOpenId(null) }

  const overview = ({ key, models }) => {
    const total = Math.ceil(models.length / PAGE)
    const page = Math.min(pages[key] || 0, total - 1)
    return <div>
      <ul className="models">{models.slice(page * PAGE, (page + 1) * PAGE).map(v => row(v[0], v[0].model))}</ul>
      {total > 1 && <nav className="pager" aria-label={`OMNI ${key} pages`}>
        <button type="button" className="chip" disabled={page === 0} onClick={() => turn(key, page - 1)}>Previous</button>
        <span aria-live="polite">Page {page + 1} of {total}</span>
        <button type="button" className="chip" disabled={page === total - 1} onClick={() => turn(key, page + 1)}>Next</button>
      </nav>}
    </div>
  }

  const picker = ({ key, models }) => {
    const chosen = models.find(v => v[0].model === model)
    return <div>
      <div className="filters" role="group" aria-label={`Choose an OMNI ${key} model`}>
        {models.map(v => <button key={v[0].model} type="button" className="chip" aria-pressed={model === v[0].model}
          onClick={() => { setModel(v[0].model); setOpenId(null) }}>{v[0].model}</button>)}
      </div>
      {chosen
        ? <ul className="models versions" key={model}>{chosen.map((item, i) => row(item, `${item.model} V${item.version}`, i === 0))}</ul>
        : <p className="notice">Choose a model to see its versions.</p>}
    </div>
  }

  return <section id="releases" className="sec"><div className="wrap reveal">
    <h2>Releases</h2>
    <input className="search" type="search" aria-label="Search releases" placeholder="Search models" value={query}
      onChange={e => { setQuery(e.target.value); setPages({}); setOpenId(null) }} />
    <div className="filters" role="group" aria-label="Filter by suite">
      {['ALL', ...FAMILIES.map(f => f[0])].map(f =>
        <button key={f} type="button" className="chip" aria-pressed={family === f} onClick={() => chooseFamily(f)}>{f === 'ALL' ? 'All' : f}</button>)}
    </div>

    {status === 'loading' && <div role="status" aria-label="Loading releases">{[1, 2, 3].map(n => <div key={n} className="skeleton" />)}</div>}
    {status === 'error' && <div className="notice" role="alert">
      <p>{limited ? 'GitHub’s request limit was reached. Try again later.' : 'Couldn’t load releases.'}</p>
      <button type="button" className="btn" onClick={retry}>Retry</button>
      <a className="btn alt" href={RELEASES_URL}>Open on GitHub</a>
    </div>}
    {stale && <div className="notice" role="status">
      <p>Showing saved releases. The latest list couldn’t be loaded.</p>
      <button type="button" className="btn alt" onClick={retry}>Retry</button>
    </div>}
    {status === 'ready' && !suites.length && <p className="notice">{items.length ? 'No models match.' : 'No releases yet.'}</p>}

    {status === 'ready' && suites.map(suite =>
      <div className="family" key={suite.key}>
        <header><h3>OMNI {suite.key}</h3><p>{suite.text}</p></header>
        {family === 'ALL' ? overview(suite) : picker(suite)}
      </div>)}
  </div></section>
}
