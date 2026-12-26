import {readFile,writeFile,cp,mkdir,stat,readdir} from 'node:fs/promises'
import {join} from 'node:path'
import {strict as assert} from 'node:assert'
const {version} = JSON.parse(await readFile('package.json','utf8'))
await mkdir('dist',{recursive:true})
for(const file of await readdir('site',{recursive:true})){
 const src=join('site',file)
 if(!(await stat(src)).isFile())continue
 assert(!file.startsWith('.')&&!file.includes('..')&&/\.(html|css|js|webp|png|mp4|svg|jpg)$|^_headers$/.test(file))
 assert((await stat(src)).size<25*1024**2)
 await cp(src,join('dist',file))
}
for(const file of await readdir('dist',{recursive:true})) assert((await stat(join('site',file))).size>0||!(await stat(join('dist',file))).isFile())
for(let i=1;i<=4;i++){
 for(const rel of ['images/mini-'+i+'.webp','images/scene-'+i+'.webp','media/ride-'+i+'.mp4'])assert((await stat('dist/'+rel)).size>10000)
}
const page=(await readFile('site/index.html','utf8')).replaceAll('__VERSION__',version)
assert.equal(page.split('cloud.umami.is/script.js').length,2)
await writeFile('dist/index.html',page)
console.log('shanghai-rides',version,'ready')

const sizes={}
for (let i=1;i<=4;i++) {
 const url='/media/ride-'+i+'.mp4'
 sizes[url]=(await stat('dist'+url)).size
}
await writeFile('media-lengths.json',JSON.stringify(sizes,null,2)+'\n')
