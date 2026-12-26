// The static asset service can return 200 for a byte range. A media element
// needs bounded 206 responses for seeking before the full movie has loaded.
import lengths from './media-lengths.json'

export function parseRange(value, size) {
  if (!value) return [0,size-1]
  const m=/^bytes=(\d*)-(\d*)$/.exec(value.trim())
  if (!m || !(m[1] || m[2])) return null
  const from=m[1] ? Number(m[1]) : Math.max(0,size-Number(m[2]))
  const to=m[1] && m[2] ? Math.min(size-1,Number(m[2])) : size-1
  return from<=to ? [from,to] : null
}

async function sendPart(input, output, from, to) {
  const r=input.getReader(), w=output.getWriter()
  let offset=0
  try {
    while(offset <= to) {
      const {done,value}=await r.read()
      if (done) throw new Error('Truncated movie')
      const next=offset+value.byteLength
      if (next>from) await w.write(value.subarray(Math.max(0,from-offset),to-offset+1))
      offset=next
    }
    await w.close()
  } catch(e) {
    await w.abort(e).catch(()=>{})
  } finally {
    await r.cancel().catch(()=>{})
  }
}

export default {
  async fetch(req,env,ctx) {
    const path=new URL(req.url).pathname, size=lengths[path]
    if (!size || !['GET','HEAD'].includes(req.method)) return env.ASSETS.fetch(req)
    const range=req.headers.get('Range')
    const part=parseRange(range,size)
    const headers=new Headers({'Accept-Ranges':'bytes','Content-Type':'video/mp4','Cache-Control':'public, max-age=86400, no-transform','X-Content-Type-Options':'nosniff'})
    if (!part) {
      headers.set('Content-Range','bytes */'+size)
      return new Response(null,{status:416,headers})
    }
    const [start,end]=part
    if (range) headers.set('Content-Range','bytes '+start+'-'+end+'/'+size)
    const status=range ? 206 : 200
    const length=end-start+1
    headers.set('Content-Length',String(length))
    if(req.method==='HEAD')return new Response(null,{status,headers})
    const full=await env.ASSETS.fetch(new Request(req.url))
    if(full.status!==200)return full
    const stream=new FixedLengthStream(length)
    ctx.waitUntil(sendPart(full.body,stream.writable,start,end))
    return new Response(stream.readable,{status,headers})
  }
}
