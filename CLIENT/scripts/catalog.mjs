import fs from 'node:fs'
import path from 'node:path'

const catalog = {}

for (const skill of ['ultra', 'max']) {
  const dir = path.join('..', 'OMNI QUICK DOWNLOAD', `OMNI ${skill.toUpperCase()} MODELS DOWNLOAD`)
  const out = path.join('public', 'downloads', skill)
  fs.mkdirSync(out, { recursive: true })
  for (const f of fs.readdirSync(out)) if (/\.zip$/i.test(f)) fs.rmSync(path.join(out, f))
  const files = fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => /\.zip$/i.test(f)).sort() : []
  catalog[skill] = files.map(file => {
    fs.copyFileSync(path.join(dir, file), path.join(out, file))
    const hit = file.match(/^OMNI_(?:ULTRA|MAX)_(.+)_V(\d+(?:\.\d+)*)\.zip$/i)
    console.log(`${skill} ${file}`)
    return { id: hit ? hit[1].toUpperCase() : file.slice(0, -4), version: hit ? hit[2] : '', file, size: fs.statSync(path.join(dir, file)).size }
  })
}
fs.writeFileSync('src/catalog.json', JSON.stringify(catalog, null, 2) + '\n')
