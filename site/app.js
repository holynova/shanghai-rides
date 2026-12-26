const repo='https://github.com/holynova/shanghai-rides'
const films=[
 ['创极速光轮','明日世界',86,['966 米','最高时速约 95 公里'],'双座光轮从室内发射，冲出门洞，在弧形膜顶下爬升，随后回到室内的多层轨道。'],
 ['七个小矮人矿山车','梦幻世界',98,['约 610 米','最高时速约 47 公里'],'两次链条提升之间，矿车摆过山脊和木栈桥，穿进矿灯和晶体照亮的山洞。'],
 ['抱抱龙冲天赛车','玩具总动员',61,['约 82 米','最高时速约 76 公里'],'五排座椅沿同一条 U 形轨道往返。每次穿过谷底，直线电机都会再次推动赛车。'],
 ['雷鸣山漂流','探险岛',99,['圆筏漂流','八座模型'],'从输送带上升到山腰，跟随圆筏驶入暗河，再经过瀑布和急弯回到营地。']
]
const $=id=>document.getElementById(id)
const time=s=>String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')
const event=(key,more={})=>window.umami?.track?.(key,{ride:active,...more})
const names=['全景','结构拆解','部件分解','载具特写','第一视角','项目数据']
const frame=$('film'),panel=$('panel'),player=$('player'),content=document.querySelector('.content')
const icon=id=>'<svg aria-hidden="true"><use href="#'+id+'"/></svg>'
let active=1,marks=[]
const urlRide=()=>{const i=Number(new URL(location.href).searchParams.get('ride'));return Number.isInteger(i)&&i>=1&&i<=4?i:1}
const href=i=>location.origin+location.pathname+(i==1?'':'?ride='+i)
const section=$('films')
section.innerHTML=films.map(([n,l,d],j)=>'<button class="card" aria-label="选择'+n+'"><span class="frame"><img src="images/mini-'+(j+1)+'.webp" alt=""><span class="playing">'+icon('play')+'已选</span><span class="clock">'+time(d)+'</span></span><span class="caption"><b>0'+(j+1)+'</b>'+n+'</span></button>').join('')
function choose(i,update=true){
 const next=(i+3)%4+1
 const [name,area,sec,spec]=films[next-1]
 active=next
 document.title=name+' · 轨迹放映室 | 上海迪士尼乐园'
 $('episode').textContent='0'+active
 $('name').textContent=name
 $('area').textContent=area
 $('specs').innerHTML=[time(sec),...spec].map(text=>'<span>'+text+'</span>').join('')
 $('cover').src='/images/scene-'+active+'.webp'
 $('cover').alt=name+'的三维重建画面'
 Array.from(section.children).forEach((b,j)=>b.setAttribute('aria-pressed',String(j+1===active)))
 if(update){if(location.href!==href(active))history.pushState({},'',href(active));event('choose_film')}
}
Array.from(section.children).forEach((btn,j)=>btn.onclick=()=>choose(j+1))
$('prev').onclick=()=>choose(active-1)
$('next').onclick=()=>choose(active+1)
window.onpopstate=()=>{player.close();panel.close();choose(urlRide(),false)}
document.addEventListener('keydown',e=>{
 if(player.open||panel.open||e.ctrlKey||e.metaKey||e.altKey)return
 if(e.key==='ArrowLeft'||e.key==='ArrowRight')choose(active+(e.key==='ArrowLeft'?-1:1))
})
for(const dialog of [player,panel]){
 dialog.querySelector('.dismiss').onclick=()=>dialog.close()
 dialog.addEventListener('click',e=>{
  const r=dialog.getBoundingClientRect()
  if(e.target===dialog&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))dialog.close()
 })
}
frame.onerror=()=>{if(player.open&&frame.getAttribute('src'))$('error').hidden=false}
frame.ontimeupdate=()=>{
 const i=marks.findLastIndex(t=>frame.currentTime+.025>=t)
 Array.from($('chapters').children).forEach((b,j)=>b.setAttribute('aria-current',String(j===i)))
}
function seek(i){
 frame.currentTime=marks[i]
 if(!frame.ended)frame.play().catch(()=>{})
 event('seek_chapter',{chapter:i+1})
}
function play(i){
 const [name,,sec]=films[active-1]
 marks=[0,6,18,24,29,sec-5]
 $('chapters').innerHTML=marks.map((s,j)=>'<button><span>'+time(s)+'</span>'+names[j]+'</button>').join('')
 Array.from($('chapters').children).forEach((b,j)=>b.onclick=()=>seek(j))
 $('watchTitle').textContent=name
 $('error').hidden=true
 player.showModal()
 frame.src='/media/ride-'+active+'.mp4'
 frame.poster=$('cover').src
 frame.currentTime=marks[i]
 frame.play().catch(()=>{})
 event('play_film',{from:i?'pov':'beginning'})
}
player.onclose=()=>{frame.pause();frame.removeAttribute('src');frame.load()}
$('start').onclick=()=>play(0)
$('pov').onclick=()=>play(4)
function show(title,html){
 $('panelTitle').textContent=title
 content.innerHTML=html
 panel.showModal()
}
$('about').onclick=()=>{
 const [n,l,,spec,desc]=films[active-1]
 show('项目资料','<p><strong>'+n+'</strong>　'+l+'</p><p>'+desc+'</p><p>四部影片使用 Blender 制作。线路参考 OpenStreetMap，标高、支撑、场景与速度变化均有推算。乘坐时间已压缩，画面与音效均为模拟。</p><div class="links"><a href="'+repo+'/blob/main/docs/research.md" target="_blank" rel="noopener">数据与来源 ↗</a><a href="'+repo+'/blob/main/docs/map.png" target="_blank" rel="noopener">线路总图 ↗</a></div><p class="note">独立制作，与上海迪士尼度假区无隶属关系。<br>地图数据 © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap 贡献者</a>　·　环境与纹理 <a href="https://polyhaven.com/license" target="_blank" rel="noopener">Poly Haven</a></p>')
 event('read_notes')
}
$('download').onclick=()=>{
 show('下载影片与工程','<p>'+films[active-1][0]+'　·　'+time(films[active-1][2])+'</p><div class="links"><a download="0'+active+'-'+films[active-1][0]+'-720p.mp4" href="/media/ride-'+active+'.mp4">'+icon('down')+' 网页版 720p</a><a class="primary" href="'+repo+'/releases" rel="noopener" target="_blank">高清原片与模型 ↗</a></div><p class="note">网页版保留完整章节和立体声音效。高清影片及可编辑的 Blender 工程按片名和编号列在 GitHub Releases。</p>')
 content.querySelectorAll('a').forEach((a,j)=>a.onclick=()=>event('download',{format:j?'releases':'720p'}))
}
async function makeCard(i){
 const picture=new Image();picture.src='/images/scene-'+i+'.webp';await picture.decode()
 const c=document.createElement('canvas');c.width=1200;c.height=630
 const g=c.getContext('2d')
 g.drawImage(picture,0,-22,1200,675)
 const gradient=g.createLinearGradient(0,0,0,630)
 gradient.addColorStop(0,'#050f2166');gradient.addColorStop(.2,'#00122411');gradient.addColorStop(1,'#020710f8')
 g.fillStyle=gradient;g.fillRect(0,0,1200,630)
 g.fillStyle='#fff';g.font='bold 32px "Microsoft YaHei",sans-serif';g.fillText('轨迹放映室   /   上海迪士尼乐园',52,76)
 g.fillStyle='#67e2fa';g.font='bold 29px "Microsoft YaHei",sans-serif';g.fillText('0'+i+'   ──   '+films[i-1][1],52,402)
 g.fillStyle='white';g.font='bold 86px "Microsoft YaHei",sans-serif';g.fillText(films[i-1][0],46,512)
 g.font='30px "Microsoft YaHei",sans-serif';g.fillText('三维重建   ·   结构拆解   ·   第一视角',52,578)
 g.textAlign='right';g.font='26px Consolas, monospace';g.fillText('shanghai-rides.xiaosang.cc'+(i===1?'':'/?ride='+i),1150,578)
 return c
}
$('shareBtn').onclick=async()=>{
 const url=href(active)
 show('分享这部影片','<div id="pic"></div><input class="url" readonly aria-label="影片链接"><div class="links"><button class="primary" id="copy">复制链接</button><button id="save" disabled>下载分享卡</button></div>')
 content.querySelector('input').value=url
 $('copy').onclick=async()=>{try{await navigator.clipboard.writeText(url);$('copy').textContent='已复制';event('copy_link')}catch{content.querySelector('input').select();$('copy').textContent='请手动复制'}}
 event('share_card_open')
 try{
  const c=await makeCard(active)
  if(!$('pic')||!panel.open)return
  const img=new Image();img.alt=films[active-1][0]+'分享卡';img.src=c.toDataURL()
  $('pic').append(img);$('save').disabled=false
  $('save').onclick=()=>{const a=document.createElement('a');a.href=img.src;a.download='shanghai-ride-'+active+'.png';a.click();event('share_card_download')}
 }catch{if($('pic'))$('pic').textContent='图片暂时不可用，可复制链接。'}
}
choose(urlRide(),false)
