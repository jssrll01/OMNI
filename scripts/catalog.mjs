import fs from 'node:fs'
import path from 'node:path'

const ROOT = 'OMNI QUICK DOWNLOAD'
const catalog = {}
const copies = []
const newer = (a, b) => a.localeCompare(b, undefined, { numeric: true }) > 0

for (const skill of ['ultra', 'max']) {
  const SKILL = skill.toUpperCase()
  const dir = path.join(ROOT, `OMNI ${SKILL} MODELS DOWNLOAD`)
  const latest = new Map()
  for (const file of fs.readdirSync(dir)) {
    const hit = file.match(new RegExp(`^OMNI_${SKILL}_(.+)_V(\\d+(?:\\.\\d+)*)\\.zip$`, 'i'))
    if (!hit) { console.warn('Ignored (name not recognised): ' + file); continue }
    const [, id, version] = hit
    const old = latest.get(id.toUpperCase())
    if (!old || newer(version, old.version)) latest.set(id.toUpperCase(), { id: id.toUpperCase(), version, file })
  }
  if (!latest.size) throw new Error('No models found in ' + dir)
  catalog[skill] = [...latest.values()].sort((a, b) => a.id.localeCompare(b.id))
    .map(m => ({ ...m, size: fs.statSync(path.join(dir, m.file)).size }))
  copies.push([skill, dir])
}

for (const [skill, dir] of copies) {
  const out = path.join('public', 'downloads', skill)
  fs.mkdirSync(out, { recursive: true })
  for (const f of fs.readdirSync(out)) if (f.endsWith('.zip')) fs.rmSync(path.join(out, f))
  for (const m of catalog[skill]) {
    fs.copyFileSync(path.join(dir, m.file), path.join(out, m.file))
    console.log(`${skill} ${m.id} V${m.version}`)
  }
}
fs.writeFileSync('src/catalog.json', JSON.stringify(catalog, null, 2) + '\n')
