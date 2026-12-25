import sys,os,base64,subprocess,time
from playwright.sync_api import sync_playwright
S=os.path.dirname(os.path.abspath(__file__)); cena=sys.argv[1]; modo=sys.argv[2]; FPS=30
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g=b.new_page(viewport={'width':1280,'height':720}); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300]))
    g.add_init_script("const pm=Worker.prototype.postMessage;Worker.prototype.postMessage=function(m,...r){if(m&&m.dados)window.DADOS=m.dados;return pm.call(this,m,...r)}")
    g.goto('http://localhost:8011/experimentos/mvp-deserto/#dev'); g.wait_for_function("window.__mvp&&__mvp.G.menu&&__mvp.G.menu.opcoes",timeout=60000)
    print(g.evaluate(open(S+'/demo.js').read())); t0=time.time(); dur=g.evaluate("n=>abreCena(n)",cena); print('dur',dur,'monta',round(time.time()-t0,1))
    f=lambda i: base64.b64decode(g.evaluate("([t,d])=>foto(t,d)",[i/FPS,1/FPS]).split(',')[1])
    N=int(dur*FPS)
    if modo=='prova':
        q=[int(N*k/6)+3 for k in range(6)] if len(sys.argv)<4 else [int(float(x)*FPS) for x in sys.argv[3].split(',')]; n=0
        for i in range(max(q)+1):
            if i in q: open(f'{S}/{cena}_{q.index(i)}.jpg','wb').write(f(i))
            else: g.evaluate("([t,d])=>{C.quadro(t,d)}",[i/FPS,1/FPS])
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p',f'{S}/{cena}.mp4'],stdin=subprocess.PIPE)
        for i in range(N): ff.stdin.write(f(i))
        ff.stdin.close(); ff.wait()
    print('faltou desenho',g.evaluate("window.FALTA||0"),er[:3],round(time.time()-t0)); b.close()
