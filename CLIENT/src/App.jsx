import { useEffect } from 'react'
import { ArrowDown } from 'lucide-react'
import Releases from './Releases.jsx'
import Announcements from './Announcements.jsx'
import InstallPrompt from './InstallPrompt.jsx'
import { useReleases } from './releases.js'
import { Models, Compatibility, Faq, Footer } from './Sections.jsx'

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
  const releases = useReleases()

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

  return <>
    <a className="skip" href="#releases">Skip to releases</a>
    <header className="nav"><div className="wrap"><b>OMNI</b>
      <nav aria-label="Main"><a href="#releases">Releases</a><a href="#models">Models</a><a href="#faq">FAQ</a><a href="#news">News</a></nav>
    </div></header>
    <main>
      <section className="wrap hero">
        <div>
          <h1><span>Give your AI</span><span>sharper skills.</span></h1>
          <p>Downloadable skill packs for code, research, psychology, Pinoy animation, visual staging, humanizing, questionnaires, studying, coursework, panel defense, strategy, prompt engineering and writing. Pick a model, attach it to your AI agent, and get to work.</p>
          <div className="actions">
            <a className="btn" href="#releases">View releases <ArrowDown size={18} /></a>
            <a className="btn alt" href="#how">How it works</a>
          </div>
        </div>
        <Art />
      </section>

      <Releases {...releases} />
      <Models />

      <section id="how" className="sec"><div className="wrap reveal">
        <h2>How it works</h2>
        <ol className="steps">
          <li>Choose your OMNI suite, then download a model with your chosen version.</li>
          <li>Unzip your downloaded ZIP, get the model skill ZIP and attach it to your AI agent as a plugin or skill.</li>
          <li>Ask your AI agent to do your next task.</li>
        </ol>
      </div></section>

      <Compatibility />
      <Faq />
      <section id="news" className="sec"><div className="wrap reveal grid gap-6"><Announcements /></div></section>
    </main>
    <Footer />
    <InstallPrompt />
  </>
}
