import { useEffect, useState } from 'react'
import { ArrowDown, Download } from 'lucide-react'
import catalog from './catalog.json'
import Announcements from './Announcements.jsx'
import InstallPrompt from './InstallPrompt.jsx'

const FAMILIES = [['ultra', 'OMNI ULTRA', 'Skills for code.'], ['max', 'OMNI MAX', 'Skills for research.']]
const kb = n => n > 1048576 ? (n / 1048576).toFixed(1) + ' MB' : Math.ceil(n / 1024) + ' KB'
const read = () => { try { return Number(localStorage.getItem('nextDownload')) || 0 } catch { return 0 } }

function Art() {
  const layer = d => ({ className: 'l', style: { '--d': d } })
  return <svg className="art" viewBox="0 0 520 460" role="img" aria-label="Skill files flowing into an AI workspace">
    <g {...layer(6)}><circle cx="270" cy="230" r="200" fill="#e8effc" /><circle cx="270" cy="230" r="150" fill="none" stroke="#c9d8f6" /></g>
    <g {...layer(12)}><g className="float">
      <rect x="150" y="90" width="300" height="230" rx="18" fill="#fff" stroke="#cbd7ee" />
      <path d="M150 134h300" stroke="#e3e9f5" />
      {[172, 190, 208].map(x => <circle key={x} cx={x} cy="112" r="5" fill="#b8c9ee" />)}
      {[[176, 164, 150], [196, 190, 200], [196, 216, 120], [196, 242, 170], [176, 268, 90]].map(([x, y, w], i) =>
        <rect key={y} x={x} y={y} width={w} height="10" rx="5" fill={i % 2 ? '#dbe4f7' : '#2b5fd0'} />)}
    </g></g>
    <path className="flow" d="M125 330C140 280 170 300 200 320" fill="none" stroke="#2b5fd0" strokeWidth="2" />
    <g {...layer(24)}><g className="float" style={{ animationDelay: '-2s' }}>
      {[40, 20, 0].map((o, i) => <rect key={o} x={50 + o} y={290 - o} width="130" height="110" rx="14" fill={i === 2 ? '#2b5fd0' : '#fff'} stroke="#b8c9ee" />)}
      <path d="M78 325h60M78 345h74M78 365h42" stroke="#fff" strokeWidth="8" strokeLinecap="round" />
    </g></g>
    <g {...layer(36)}><g className="float" style={{ animationDelay: '-4s' }}>
      <rect x="340" y="300" width="130" height="90" rx="16" fill="#121a2e" />
      <path d="M385 325l-20 20 20 20M425 325l20 20-20 20" fill="none" stroke="#8fb0ff" strokeWidth="7" strokeLinecap="round" />
    </g></g>
  </svg>
}

export default function App() {
  const [query, setQuery] = useState('')
  const [until, setUntil] = useState(read)
  const [now, setNow] = useState(Date.now())
  const wait = Math.max(0, Math.ceil((until - now) / 1000))

  useEffect(() => { const t = setInterval(() => setNow(Date.now()), 500); return () => clearInterval(t) }, [])

  useEffect(() => {
    const root = document.documentElement
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) }
    }), { rootMargin: '0px 0px -8% 0px' })
    root.classList.add('js')
    document.querySelectorAll('.reveal').forEach(el => io.observe(el))
    const set = (k, v) => root.style.setProperty(k, v)
    const scroll = () => set('--sy', Math.min(scrollY, 700))
    const move = e => { if (e.pointerType === 'mouse') { set('--mx', e.clientX / innerWidth - .5); set('--my', e.clientY / innerHeight - .5) } }
    addEventListener('scroll', scroll, { passive: true })
    addEventListener('pointermove', move)
    return () => { io.disconnect(); removeEventListener('scroll', scroll); removeEventListener('pointermove', move) }
  }, [])

  const download = (skill, file) => {
    if (Date.now() < read()) return
    const next = Date.now() + 60000
    try { localStorage.setItem('nextDownload', next) } catch {}
    setUntil(next); setNow(Date.now())
    const a = document.createElement('a')
    a.href = `${import.meta.env.BASE_URL}downloads/${skill}/${encodeURIComponent(file)}`
    a.download = file; a.click()
  }

  const q = query.trim().toLowerCase()

  return <>
    <header className="nav"><div className="wrap"><b>OMNI</b>
      <nav aria-label="Main"><a href="#models">Models</a><a href="#how">How it works</a><a href="#news">News</a></nav>
    </div></header>
    <main>
      <section className="wrap hero">
        <div>
          <h1><span>Give your AI</span><span>sharper skills.</span></h1>
          <p>Downloadable skill packs for coding and research. Pick a model, attach it to your AI chat, and get to work.</p>
          <div className="actions">
            <a className="btn" href="#models">Browse all models <ArrowDown size={18} /></a>
            <a className="btn alt" href="#how">How it works</a>
          </div>
        </div>
        <Art />
      </section>

      <section id="models" className="sec"><div className="wrap reveal">
        <h2>All models</h2>
        <input className="search" type="search" aria-label="Search models" placeholder="Search models" value={query} onChange={e => setQuery(e.target.value)} />
        <p className="text-sm text-mute mt-3" role="status">{wait > 0 ? `Next download in ${wait}s` : 'One download per 60 seconds.'}</p>
        {FAMILIES.map(([key, name, text]) => {
          const list = catalog[key].filter(m => `${name} ${m.id}`.toLowerCase().includes(q))
          return <div className="family" key={key}>
            <header><h3>{name}</h3><p>{text}</p></header>
            <ul className="models">
              {list.map(m => <li key={m.id}>
                <div><strong>{m.id}</strong><small>{m.file}</small><small>{m.version && `V${m.version} · `}{kb(m.size)}</small></div>
                <button className="btn alt" disabled={wait > 0} onClick={() => download(key, m.file)} aria-label={`Download ${name} ${m.id}`}><Download size={18} />Download</button>
              </li>)}
              {!list.length && <li>{catalog[key].length ? 'No models match.' : 'No models yet.'}</li>}
            </ul>
          </div>
        })}
      </div></section>

      <section id="how" className="sec"><div className="wrap reveal">
        <h2>How it works</h2>
        <ol className="steps">
          <li>Choose ULTRA for code or MAX for research, then download a model.</li>
          <li>Attach the ZIP to your AI chat.</li>
          <li>Ask it to read the skills before starting your task.</li>
        </ol>
      </div></section>

      <section id="news" className="sec"><div className="wrap reveal grid gap-6"><Announcements /></div></section>
    </main>
    <InstallPrompt />
  </>
}
