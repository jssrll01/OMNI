import { useEffect, useState } from 'react'

let saved = null
addEventListener('beforeinstallprompt', e => {
  e.preventDefault(); saved = e; dispatchEvent(new Event('can-install'))
})

export default function InstallPrompt() {
  const [prompt, setPrompt] = useState(saved)
  useEffect(() => {
    const show = () => { if (!sessionStorage.getItem('noInstall')) setPrompt(saved) }
    const hide = () => setPrompt(null)
    show()
    addEventListener('can-install', show); addEventListener('appinstalled', hide)
    return () => { removeEventListener('can-install', show); removeEventListener('appinstalled', hide) }
  }, [])
  if (!prompt) return null
  const install = async () => { setPrompt(null); saved = null; await prompt.prompt() }
  const later = () => { sessionStorage.setItem('noInstall', '1'); setPrompt(null) }
  return <div role="dialog" aria-label="Install OMNI" className="rise fixed inset-x-4 bottom-4 z-10 mx-auto flex max-w-md flex-wrap items-center justify-between gap-3 rounded-2xl border border-line bg-card p-4 shadow-xl">
    <p className="font-display">Install OMNI on this device</p>
    <div className="flex gap-2">
      <button className="px-4 py-3 text-mute" onClick={later}>Later</button>
      <button className="rounded-xl bg-accent px-6 py-3 text-on" onClick={install}>Install</button>
    </div>
  </div>
}
