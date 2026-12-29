import { useEffect, useState } from 'react'
import { ArrowLeft, ChevronRight, Code2, Download, Monitor, Moon, Search, Sun } from 'lucide-react'
import catalog from './catalog.json'
import ModelList from './ModelList.jsx'
import Announcements from './Announcements.jsx'
import InstallPrompt from './InstallPrompt.jsx'
import { Megaphone } from 'lucide-react'

const SKILLS = { ultra: { name: 'OMNI ULTRA', tag: 'Code', Icon: Code2 }, max: { name: 'OMNI MAX', tag: 'Research', Icon: Search } }
const THEMES = { system: Monitor, light: Sun, dark: Moon }
const kb = n => n > 1048576 ? (n / 1048576).toFixed(1) + ' MB' : Math.ceil(n / 1024) + ' KB'
const read = k => { try { return localStorage.getItem(k) } catch { return null } }
const save = (k, v) => { try { localStorage.setItem(k, v) } catch {} }

function useRoute() {
  const [hash, setHash] = useState(location.hash)
  useEffect(() => {
    const on = () => { setHash(location.hash); scrollTo(0, 0) }
    addEventListener('hashchange', on)
    return () => removeEventListener('hashchange', on)
  }, [])
  return hash.split('/').slice(1)
}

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
  return <button onClick={start} disabled={wait > 0} className="mt-10 flex w-full items-center justify-center gap-3 rounded-full bg-ink py-5 font-medium text-bg disabled:opacity-50">
    <Download size={20} />{wait > 0 ? `Wait ${wait}s` : 'Download'}</button>
}

const Card = ({ href, title, sub, Icon }) => <a href={href} className="card rise">
  <span className="flex items-center gap-4">{Icon && <Icon size={28} strokeWidth={1.5} />}
    <span><span className="block font-display text-xl">{title}</span><span className="text-mute">{sub}</span></span></span>
  <ChevronRight size={20} /></a>

const Back = ({ href }) => <a href={href} className="mb-8 inline-flex items-center gap-2 py-2 text-mute"><ArrowLeft size={18} />Back</a>
const Title = ({ children }) => <h1 className="rise mb-10 font-display text-4xl font-semibold tracking-tight sm:text-6xl">{children}</h1>

export default function App() {
  const [page, key, id] = useRoute()
  useEffect(() => {
    const on = () => document.documentElement.style.setProperty('--y', scrollY + 'px')
    addEventListener('scroll', on, { passive: true })
    return () => removeEventListener('scroll', on)
  }, [])
  const skill = page === 'skill' && Object.hasOwn(SKILLS, key) ? SKILLS[key] : null
  const model = skill && catalog[key].find(m => m.id === id)
  let view
  if (page === 'announcements') view = <Announcements />
  else if (model) view = <><Back href={`#/skill/${key}`} /><Title>{skill.name} {model.id}</Title>
    <p className="break-all text-mute">{model.file}<br />{kb(model.size)}</p><DownloadButton skill={key} model={model} /></>
  else if (skill) view = <><Back href="#/" /><Title>{skill.name}</Title>
    <ModelList models={catalog[key]} render={m => <Card key={m.id} href={`#/skill/${key}/${m.id}`} title={m.id} sub={kb(m.size)} />} /></>
  else view = <><Title>Choose your skill.</Title>
    <div className="grid gap-5 sm:grid-cols-2">{Object.entries(SKILLS).map(([k, s]) => <Card key={k} href={`#/skill/${k}`} title={s.name} sub={s.tag} Icon={s.Icon} />)}</div></>
  return <div className="mx-auto min-h-screen max-w-3xl px-6">
    <div aria-hidden="true" className="orb -left-24 top-10 h-72 w-72" style={{ '--speed': 0.25 }} />
    <div aria-hidden="true" className="orb -right-24 top-1/2 h-96 w-96" style={{ '--speed': -0.15 }} />
    <header className="flex items-center justify-between py-6"><a href="#/" className="font-display text-lg font-semibold tracking-[.3em]">OMNI</a><nav className="flex gap-2"><a href="#/announcements" aria-label="Announcements" className="rounded-full border border-line p-3"><Megaphone size={20} /></a><ThemeButton /></nav></header>
    <main key={page + key + id} className="py-16">{view}</main>
    <InstallPrompt />
  </div>
}
