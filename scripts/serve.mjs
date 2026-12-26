import {createServer} from 'node:http'
import {createReadStream} from 'node:fs'
import {stat} from 'node:fs/promises'
import {resolve,extname,sep} from 'node:path'

const root=resolve('dist')
const mime={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.webp':'image/webp','.jpg':'image/jpeg','.png':'image/png','.svg':'image/svg+xml','.mp4':'video/mp4'}
const port=Number(process.env.PORT||4173)
createServer(async(req,res)=>{
 const end=(n,h={})=>res.writeHead(n,h).end()
 if(!['GET','HEAD'].includes(req.method))return end(405)
 try{
  const uri=decodeURIComponent(new URL(req.url,'http://localhost').pathname)
  const path=resolve(root,uri==='/'?'index.html':'.'+uri)
  if(!path.startsWith(root+sep)||!Object.hasOwn(mime,extname(path)))return end(404)
  const file=await stat(path)
  if(!file.isFile())return end(404)
  const size=file.size
  let start=0,stop=size-1
  const headers={'Content-Type':mime[extname(path)],'Accept-Ranges':'bytes','Cache-Control':'no-store'}
  const range=/^bytes=(\d+)-(\d*)$/.exec(req.headers.range||'')
  if(range){
   start=Number(range[1])
   if(range[2])stop=Math.min(stop,Number(range[2]))
   if(start>stop)return end(416,{'Content-Range':'bytes */'+size})
   headers['Content-Range']='bytes '+start+'-'+stop+'/'+size
  }
  headers['Content-Length']=stop-start+1
  res.writeHead(range?206:200,headers)
  if(req.method==='HEAD')return res.end()
  const stream=createReadStream(path,{start,end:stop})
  res.on('close',()=>stream.destroy())
  stream.on('error',()=>res.destroy()).pipe(res)
 }catch{end(404)}
}).listen(port,'127.0.0.1',()=>console.log('http://127.0.0.1:'+port))
