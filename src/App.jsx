import { useEffect, useState } from 'react'
import { Code2, Download, Minus, Plus, Search } from 'lucide-react'
import catalog from './catalog.json'
import ModelList from './ModelList.jsx'
import Announcements from './Announcements.jsx'
import InstallPrompt from './InstallPrompt.jsx'

const SKILLS = { ultra: { name: 'ULTRA', tag: 'Code', Icon: Code2 }, max: { name: 'MAX', tag: 'Research', Icon: Search } }
const kb = n => n > 1048576 ? (n / 1048576).toFixed(1) + ' MB' : Math.ceil(n / 1024) + ' KB'
const read = k => { try { return localStorage.getItem(k) } catch { return null } }
const save = (k, v) => { try { localStorage.setItem(k, v) } catch {} }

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
  return <button onClick={start} disabled={wait > 0} className="mt-4 flex w-full items-center justify-center gap-2 rounded-xl bg-accent py-3.5 font-medium text-on disabled:opacity-50 sm:w-auto sm:px-10">
    <Download size={18} />{wait > 0 ? `Wait ${wait}s` : 'Download'}</button>
}

export default function App() {
  const [skill, setSkill] = useState('ultra')
  const [open, setOpen] = useState(null)
  const row = m => <li key={m.id}>
    <button className="flex w-full items-center justify-between gap-4 px-5 py-5 text-left" aria-expanded={open === m.id} onClick={() => setOpen(open === m.id ? null : m.id)}>
      <span className="font-display text-lg font-semibold">{m.id}</span>
      <span className="flex items-center gap-4 text-sm text-mute">{kb(m.size)}
        {open === m.id ? <Minus size={18} className="text-accent" /> : <Plus size={18} className="text-accent" />}</span>
    </button>
    {open === m.id && <div className="rise px-5 pb-5"><p className="break-all text-sm text-mute">{m.file}</p><DownloadButton skill={skill} model={m} /></div>}
  </li>

  return <div className="mx-auto max-w-5xl px-5 sm:px-8">
    <header className="flex items-center justify-between border-b border-line py-4">
      <span className="font-display font-semibold tracking-[.3em]">OMNI</span>
      <a href="#announcements" className="py-3 text-sm text-mute">News</a>
    </header>
    <main>
      <div className="grid gap-8 py-10 lg:grid-cols-[2fr_3fr] lg:items-start lg:gap-16 lg:py-16">
        <section className="lg:sticky lg:top-10">
          <h1 className="font-display text-4xl font-semibold leading-tight tracking-tight lg:text-5xl">Skills for sharper <span className="text-accent">AI work.</span></h1>
          <p className="mt-4 text-mute">Choose a skill, then a model.</p>
          <div role="group" aria-label="Skill" className="mt-8 grid grid-cols-2 gap-1 rounded-2xl bg-tint p-1">
            {Object.entries(SKILLS).map(([k, { name, tag, Icon }]) => <button key={k} aria-pressed={skill === k} onClick={() => { setSkill(k); setOpen(null) }}
              className={`flex items-center gap-3 rounded-xl px-4 py-3 text-left ${skill === k ? 'bg-card shadow-sm' : 'text-mute'}`}>
              <Icon size={22} strokeWidth={1.5} className={skill === k ? 'text-accent' : ''} />
              <span><span className="block font-display font-semibold">{name}</span><span className="block text-sm text-mute">{tag}</span></span>
            </button>)}
          </div>
        </section>
        <section aria-label="Models"><ModelList key={skill} models={catalog[skill]} render={row} /></section>
      </div>
      <section id="announcements" className="grid gap-6 border-t border-line py-12 lg:grid-cols-[2fr_3fr] lg:gap-16"><Announcements /></section>
    </main>
    <InstallPrompt />
  </div>
}
