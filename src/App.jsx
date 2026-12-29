import { useEffect, useState } from 'react'
import { ArrowDown, ChevronDown, Code2, Download, Monitor, Moon, Search, Sun } from 'lucide-react'
import catalog from './catalog.json'
import ModelList from './ModelList.jsx'
import Announcements from './Announcements.jsx'
import InstallPrompt from './InstallPrompt.jsx'

const SKILLS = { ultra: { name: 'OMNI ULTRA', tag: 'Code', Icon: Code2 }, max: { name: 'OMNI MAX', tag: 'Research', Icon: Search } }
const THEMES = { system: Monitor, light: Sun, dark: Moon }
const kb = n => n > 1048576 ? (n / 1048576).toFixed(1) + ' MB' : Math.ceil(n / 1024) + ' KB'
const read = k => { try { return localStorage.getItem(k) } catch { return null } }
const save = (k, v) => { try { localStorage.setItem(k, v) } catch {} }

function ThemeButton() {
  const [mode, setMode] = useState(read('theme') || 'system')
  useEffect(() => {
    const q = matchMedia('(prefers-color-scheme: dark)')
    const apply = () => { document.documentElement.dataset.theme = mode === 'system' ? (q.matches ? 'dark' : 'light') : mode }
    apply(); save('theme', mode)
    q.addEventListener('change', apply)
    return () => q.removeEventListener('change', apply)
  }, [mode])
  const keys = Object.keys(THEMES), Icon = THEMES[mode] || Monitor
  return <button className="rounded-full border border-line p-3" aria-label={`Theme: ${mode}. Change theme`}
    onClick={() => setMode(keys[(keys.indexOf(mode) + 1) % keys.length])}><Icon size={20} /></button>
}

function DownloadButton({ skill, model }) {
  const [now, setNow] = useState(Date.now())
  useEffect(() => { const t = setInterval(() => setNow(Date.now()), 500); return () => clearInterval(t) }, [])
  const wait = Math.max(0, Math.ceil((Number(read('nextDownload')) - now) / 1000))
  const start = () => {
    if (Date.now() < Number(read('nextDownload'))) return
    save('nextDownload', Date.now() + 60000); setNow(Date.now())
    const a = document.createElement('a')
    a.href = `${import.meta.env.BASE_URL}downloads/${skill}/${model.file}`
    a.download = model.file; a.click()
  }
  return <button onClick={start} disabled={wait > 0} className="mt-4 flex w-full items-center justify-center gap-3 rounded-full bg-accent py-4 font-medium text-on disabled:opacity-50">
    <Download size={20} />{wait > 0 ? `Wait ${wait}s` : 'Download'}</button>
}

export default function App() {
  const [skill, setSkill] = useState('ultra')
  const [open, setOpen] = useState(null)
  useEffect(() => {
    const on = () => document.documentElement.style.setProperty('--y', scrollY + 'px')
    addEventListener('scroll', on, { passive: true })
    return () => removeEventListener('scroll', on)
  }, [])
  const row = m => <div key={m.id} className="card !block !p-0">
    <button className="flex w-full items-center justify-between p-6 text-left" aria-expanded={open === m.id} onClick={() => setOpen(open === m.id ? null : m.id)}>
      <span><span className="block font-display text-xl">{m.id}</span><span className="text-mute">{kb(m.size)}</span></span>
      <ChevronDown className={`text-accent transition-transform ${open === m.id ? 'rotate-180' : ''}`} />
    </button>
    {open === m.id && <div className="rise px-6 pb-6"><p className="break-all text-sm text-mute">{m.file}</p><DownloadButton skill={skill} model={m} /></div>}
  </div>

  return <div className="mx-auto max-w-3xl px-6">
    <div aria-hidden="true" className="orb -left-24 top-16 h-72 w-72" style={{ '--speed': 0.2 }} />
    <div aria-hidden="true" className="orb -right-28 top-1/2 h-96 w-96" style={{ '--speed': -0.12 }} />
    <header className="flex items-center justify-between py-6">
      <span className="font-display text-lg font-semibold tracking-[.3em]">OMNI</span>
      <nav className="flex items-center gap-2"><a href="#announcements" className="p-3 text-mute">News</a><ThemeButton /></nav>
    </header>
    <main>
      <section className="rise flex min-h-[70svh] flex-col justify-center py-16">
        <h1 className="font-display text-5xl font-semibold leading-tight tracking-tight sm:text-7xl">Skills for sharper <span className="text-accent">AI work.</span></h1>
        <p className="mt-6 max-w-md text-lg text-mute">OMNI ULTRA for code, OMNI MAX for research. Pick a model and download it.</p>
        <a href="#skills" className="mt-10 inline-flex items-center gap-3 self-start rounded-full bg-accent px-8 py-4 font-medium text-on">Choose a skill<ArrowDown size={20} /></a>
      </section>
      <section id="skills" className="py-20">
        <h2 className="mb-8 font-display text-3xl font-semibold">Choose your skill</h2>
        <div className="mb-10 grid grid-cols-2 gap-3">
          {Object.entries(SKILLS).map(([k, { name, tag, Icon }]) => <button key={k} aria-pressed={skill === k} onClick={() => { setSkill(k); setOpen(null) }}
            className={`rounded-3xl border p-5 text-left ${skill === k ? 'border-accent bg-accent text-on' : 'border-line bg-card'}`}>
            <Icon size={26} strokeWidth={1.5} /><span className="mt-3 block font-display">{name}</span><span className="text-sm opacity-80">{tag}</span>
          </button>)}
        </div>
        <ModelList key={skill} models={catalog[skill]} render={row} />
      </section>
      <section id="announcements" className="py-20"><Announcements /></section>
    </main>
    <footer className="border-t border-line py-10 text-sm text-mute">OMNI</footer>
    <InstallPrompt />
  </div>
}
