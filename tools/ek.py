#!/usr/bin/env python3
"""Testwerkzeug für DreamVale. Bilder landen in bilder/.
  python3 tools/ek.py pruefen            alle Tiere + Mutationen + Wächter bauen, Fehler melden
  python3 tools/ek.py tiere [typ|Namen]  Übersicht aller Tiere (oder ein Typ wie mam, sit, bird, blob, oder "Fuchs,Eule")
  python3 tools/ek.py tier "Fuchs"       ein Tier aus 4 Blickwinkeln
  python3 tools/ek.py schlaf [typ|Namen] Schlafposen aller Tiere
  python3 tools/ek.py waechter yeti      ein Wächter aus 4 Blickwinkeln (bear frog scorp gorilla yeti golem octo trex dragon rainbow moor wolf geist)
  python3 tools/ek.py spiel 4            Wächter im Spiel testen (Biom 0-8)
Einrichten: cd tools && npm i ; pip install playwright pillow ; playwright install chromium
"""
import sys,asyncio,base64,io,pathlib
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
ROOT=pathlib.Path(__file__).resolve().parent.parent
THREE=ROOT/'tools/node_modules/three/build/three.min.js'
OUT=ROOT/'bilder'
def seite():
    s=(ROOT/'index.html').read_text()
    for a,b in (("const spOf=p=>p.u?UNIS[p.uv||0]:PETS[p.b][p.s];","window.__P=()=>({PETS,UNIS});"),):
        assert s.count(a)==1,a; s=s.replace(a,a+b)
    assert s.count('class Guardian')==1
    return s.replace('class Guardian','window.__G=()=>GUARD;class Guardian')

# gemeinsamer Renderer im Browser
BASIS=r"""const R=THREE,{PETS,UNIS}=__P(),GD=__G();
const rd=new R.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rd.setSize(450,450,false);
const sc=new R.Scene();sc.background=new R.Color(0xcfeaff);sc.add(new R.HemisphereLight(0xffffff,0x6a7a5a,1.7));
const li=new R.DirectionalLight(0xfff2dc,2.1);li.position.set(4,8,6);sc.add(li);
const cam=new R.PerspectiveCamera(30,1,0.1,900),alle=[];
PETS.forEach((a,b)=>a.forEach((s,i)=>alle.push({n:s.n,t:s.t,p:{b,s:i,r:1,size:1}})));
UNIS.forEach((s,uv)=>alle.push({n:s.n,t:'uni',p:{b:0,s:'u',r:5,size:1,u:1,uv}}));
const bilder=(o,winkel)=>{sc.add(o);o.position.set(0,0,0);o.rotation.set(0,0,0);const L=o.userData.lids;if(L)[].concat(L).forEach(e=>e.visible=false);o.updateMatrixWorld(true);
 const box=new R.Box3();o.traverse(m=>{let v=true;for(let q=m;q;q=q.parent)if(!q.visible)v=false;if(m.isMesh&&v)box.expandByObject(m)});
 const c=box.getCenter(new R.Vector3()),d=box.getSize(new R.Vector3()).length()/2/Math.sin(15*Math.PI/180)*0.9;
 const out=winkel.map(a=>{cam.position.set(c.x+Math.sin(a)*d,c.y+d*0.24,c.z+Math.cos(a)*d);cam.lookAt(c);rd.render(sc,cam);return rd.domElement.toDataURL('image/jpeg',0.9)});sc.remove(o);return out};
"""
JS={
'pruefen':"()=>{"+BASIS+r"""const f=[];for(const x of alle)for(const mut of [undefined,'Gold','Diamant','Mond','Glitzer','Regenbogen']){try{EK.makePet({...x.p,mut},1)}catch(e){f.push(x.n+' '+mut+': '+e.message)}}
 for(const k in GD){try{GD[k]()}catch(e){f.push(k+': '+e.message)}}return{tiere:alle.length,waechter:Object.keys(GD).length,fehler:f.slice(0,10)}}""",
'tiere':"(typ)=>{"+BASIS+"return alle.filter(x=>!typ||x.t===typ||typ.split(',').includes(x.n)).map(x=>[x.n,bilder(EK.makePet(x.p,1),[0.55])[0]])}",
'schlaf':"(typ)=>{"+BASIS+"return alle.filter(x=>!typ||x.t===typ||typ.split(',').includes(x.n)).map(x=>[x.n,bilder(EK.makePet({...x.p,schlaf:1},1),[0.8])[0]])}",
'liegt':"(n)=>{"+BASIS+"return n.split(',').flatMap(m=>{const x=alle.find(x=>x.n===m);return bilder(EK.makePet({...x.p,schlaf:1},1),[0,0.8,1.57,2.6]).map(u=>[m,u])})}",
'tier':"(n)=>{"+BASIS+"const x=alle.find(x=>x.n===n);if(!x)return alle.map(x=>x.n);return bilder(EK.makePet(x.p,1),[0,0.75,1.57,3.14]).map(u=>[n,u])}",
'waechter':"(k)=>{"+BASIS+"return bilder(GD[k](),[0,0.6,1.57,3.14]).map(u=>[k,u])}",
'spiel':r"""([mode,b])=>{const E=window.EK,R=THREE,G=E.guardians.find(q=>q.b===b),cam=E.camera,p=G.home;
 if(mode!=='schlaf')G.sleep=false;G.setSign();
 if(mode==='jagd'){G.state='alert';G.t=0;const ei={};G.kind='thief';G.egg=ei;G.tgt={pos:new R.Vector3(p.x+30,0,p.z),eff:()=>0,rag:0,carrying:ei};}
 for(let i=0;i<(mode==='jagd'?9:mode==='schlaf'?90:20);i++)G.update(0.05,10+i*0.05);
 const pos=G.g.position;G.g.visible=true;G.g.rotation.y=0.3;
 cam.position.set(pos.x+9,10,pos.z+20);cam.lookAt(pos.x,4,pos.z);cam.updateMatrixWorld();E.renderer.render(E.world.parent||E.world,cam);
 return [mode+' '+G.state,E.renderer.domElement.toDataURL('image/jpeg',0.9)]}"""}

def blatt(liste,name,spalten):
    ims=[(n,Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')) for n,u in liste]
    w,h=ims[0][1].size; W=Image.new('RGB',(w*spalten,h*((len(ims)+spalten-1)//spalten)),'white'); d=ImageDraw.Draw(W)
    for i,(n,im) in enumerate(ims):
        x,y=(i%spalten)*w,(i//spalten)*h; W.paste(im,(x,y)); d.text((x+8,y+6),n,fill=(29,27,46))
    OUT.mkdir(exist_ok=True); W.save(OUT/(name+'.jpg'),quality=90); print(OUT/(name+'.jpg'),W.size)

async def main(was,arg):
    html=seite().encode()
    async with async_playwright() as p:
        br=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await br.new_page(viewport={'width':900,'height':700}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        async def route(r):
            u=r.request.url
            if 'three.min.js' in u: await r.fulfill(body=THREE.read_bytes(),content_type='application/javascript')
            elif u.startswith('http://page.test/'): await r.fulfill(body=html,content_type='text/html; charset=utf-8')
            else: await r.abort()
        await pg.route('**/*',route)
        await pg.add_init_script('window.__EK_TEST=true'); await pg.goto('http://page.test/',wait_until='commit')   # ohne Grafikkarte dauert das Laden inzwischen über 30 s
        await pg.wait_for_function('!!window.EK',timeout=450000,polling=500)
        if was=='pruefen': print(await pg.evaluate(JS[was]))
        elif was=='tiere': blatt(await pg.evaluate(JS[was],arg),'tiere_'+('auswahl' if arg and ',' in arg else arg or 'alle'),6)
        elif was=='schlaf': blatt(await pg.evaluate(JS[was],arg),'schlaf_'+('auswahl' if arg and ',' in arg else arg or 'alle'),8)
        elif was=='liegt': blatt(await pg.evaluate(JS[was],arg),'liegt',4)
        elif was in('tier','waechter'):
            r=await pg.evaluate(JS[was],arg)
            if r and isinstance(r[0],str): print('Unbekannt. Namen:',', '.join(r))
            else: blatt(r,arg,4)
        elif was=='spiel':
            b=int(arg); modi=['schlaf','wach','jagd'] if b in(6,8) else ['wach','jagd']
            blatt([await pg.evaluate(JS[was],[m,b]) for m in modi],'spiel_%d'%b,len(modi))
        print('Seitenfehler:',errs[:4]); await br.close()

if len(sys.argv)<2: print(__doc__); sys.exit()
asyncio.run(main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None))
