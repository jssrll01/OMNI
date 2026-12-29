import { readdirSync, statSync, writeFileSync } from 'node:fs'
const out = {}
for (const skill of ['ultra', 'max']) {
  const dir = `public/downloads/${skill}`
  out[skill] = readdirSync(dir).filter(f => f.endsWith('.zip')).sort().map(file => ({
    id: file.split('_')[2], file, size: statSync(`${dir}/${file}`).size
  }))
}
writeFileSync('src/catalog.json', JSON.stringify(out, null, 2))
