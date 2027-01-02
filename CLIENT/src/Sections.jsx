const REPO = 'https://github.com/jssrll01/OMNI'

const SUITES = [
  ['ULTRA', 'Programming and software engineering.', [
    ['NANO', 'Small website fixes'], ['MINI', 'Web UI and pages'], ['CORE', 'Full web apps and APKs'],
    ['APEX', 'Complete results at lower token cost'], ['PRIME', 'Large, heavy builds']]],
  ['MAX', 'Research and structured investigation.', [
    ['MICRO', 'Citations, grammar and search queries'], ['LITE', 'Drafting, slides and exam plans'],
    ['BASE', 'Thesis, statistics and literature reviews'], ['ELITE', 'Full scope with fewer tokens'],
    ['ALPHA', 'Math, exams, grants, IP and all-in-one work']]],
  ['LURE', 'Psychology, persuasion, negotiation and defense.', [
    ['PRO', 'Deep analysis, strategy and long-form writing'], ['FLASH', 'Fast replies with low token use']]],
  ['KATHA', 'Pinoy animation: narrated story and mystery videos.', [
    ['SPARK', 'Quick, light 2D story videos with low token use'], ['STUDIO', 'Narrated mystery videos with 2D characters in 3D worlds']]],
  ['PEAK', 'Visual staging for screenshots and UI presentations.', [
    ['PRO', 'Layered 3D screenshot layouts, isometric UI collages and hero shots']]],
  ['EDGE', 'Humanizer: natural rewriting at your chosen writing level.', [
    ['LITE', 'Fast, concise rewrites that strip obvious AI phrasing with low token use'],
    ['PRO', 'Deep rewrites of structure, rhythm and tone that keep the exact meaning']]],
  ['EDU', 'Questionnaire solving and verification.', [
    ['PRO', 'Fast, direct answers with light checks and low token use'],
    ['MAX', 'Full research, source cross-checks and step-by-step reasoning'],
    ['PRO MAX', 'Deep research plus a second verification pass for traps and edge cases']]],
  ['TURBO', 'Student assistant for study, homework and exam prep.', [
    ['BOOST', 'Deep reviewers, chapter summaries, step-by-step math and science help, and thesis outlines'],
    ['PACE', 'Daily study workflows, answer checking, simple explanations, flashcards and exam-week timetables'],
    ['CRAM', 'Last-minute cheat sheets, rapid practice quizzes with answer keys and 80/20 cram plans']]],
  ['LECT', 'Coursework and exam mastery.', [
    ['PRIME', 'Full-semester planning, syllabus mapping, priorities, prerequisite order and course tracking'],
    ['CORE', 'Active-recall notes and Feynman checks from transcripts, slides or handouts'],
    ['DRILL', 'SM-2 spaced-repetition decks, timed mock exams and weak-spot diagnosis'],
    ['LITE', 'Fast source-grounded chapter digests, key terms and formula sheets']]],
  ['PNL', 'Panel and defense preparation.', [
    ['PRIME', 'Hostile panel simulation, weak-point prediction, claim defense, slide narrative, Q&A matrix checks and revision log'],
    ['CORE', 'Claim defense, mock Q&A, slide narrative, anti-sycophancy checks and Q&A matrix checks'],
    ['LITE', 'Quick outlines, prepared answers, holding lines and core guardrails']]],
  ['ASTRA', 'Systems thinking and strategy.', [
    ['NOVA', 'Problem decomposition, systems maps, premortems, decision matrices, roadmaps and handoff briefs'],
    ['HALO', 'Quick comparisons, assumption checks, failure modes and handoff briefs']]],
  ['NEO', 'Prompt, skill and agent engineering.', [
    ['PRO', 'System prompts, modular skill packs, agent workflows, output schemas and evaluation rubrics']]],
  ['PLUS', 'Writing and copywriting.', [
    ['PRO', 'Sales pages, ad copy, product listings, email funnels, scripts and long-form guides']]]
]

const FAQS = [
  ['Is OMNI free to use?', 'Yes, for personal, educational and non-commercial work.'],
  ['Is OMNI open source?', 'No. OMNI is proprietary.'],
  ['Can I edit OMNI files?', 'No. Only the owner, jssrll01, may edit or publish modified versions.'],
  ['Can I share or resell it?', 'No. Share the official repository link so others get the unmodified version.'],
  ['How do I report a bug or request a change?', 'Open an issue on GitHub.']
]

export function Models() {
  return <section id="models" className="sec"><div className="wrap reveal">
    <h2>Which model should you use?</h2>
    {SUITES.map(([name, text, models]) => <div className="family" key={name}>
      <header><h3>OMNI {name}</h3><p>{text}</p></header>
      <dl className="guide">{models.map(([model, use]) => <div key={model}><dt>{model}</dt><dd>{use}</dd></div>)}</dl>
    </div>)}
  </div></section>
}

export function Compatibility() {
  return <section id="compatibility" className="sec"><div className="wrap reveal">
    <h2>Compatibility</h2>
    <p className="lead">Best supported on AI platforms such as Claude and Gemini, and in Markdown or plain-text editors such as Acode and VS Code.</p>
    <p className="lead">Behavior may vary as third-party models change. <a href={`${REPO}/issues`}>Report a compatibility issue</a>.</p>
  </div></section>
}

export function Faq() {
  return <section id="faq" className="sec"><div className="wrap reveal">
    <h2>Questions</h2>
    <div className="faq">{FAQS.map(([q, a]) => <details key={q}><summary>{q}</summary><p>{a}</p></details>)}</div>
  </div></section>
}

export function Footer() {
  return <footer className="foot"><div className="wrap">
    <p>© 2026 jssrll01. All rights reserved.</p>
    <nav aria-label="Footer">
      <a href={REPO}>GitHub</a>
      <a href={`${REPO}/releases`}>All releases</a>
      <a href={`${REPO}/issues`}>Issues</a>
      <a href={`${REPO}/blob/main/LICENSE`}>License</a>
    </nav>
  </div></footer>
}
