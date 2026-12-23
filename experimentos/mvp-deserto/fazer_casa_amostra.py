# Amostra (23/12/2026): a casa de barro com o dobro da resolução e detalhe novo. Não está no jogo; espera o sim do Caio.
# Rode: python3 fazer_casa_amostra.py --amostras=11
import sys, os, math, random
AQUI=os.path.dirname(os.path.abspath(__file__)); M=AQUI; sys.path[:0]=[M,os.path.join(AQUI,'..','sprite-detalhado')]
import bpy
import fazer_cenario2 as D
C,fs,r=D.C,D.fs,D.r
from PIL import Image
caixa,tubo,anel,bola=D.caixa,D.tubo,D.anel,D.bola
import tempfile; S=tempfile.mkdtemp(prefix='rahal_casa_')  # a folha com o antes e o depois sai aqui; o caminho aparece no fim
def curvo(n,raiz,p,q,m,l=8): return D.curvo(n,raiz,p,q,(m,) if isinstance(m,str) else m,l)
fs.TONS=((0.40,1.22,0.075),(0.56,1.16,0.055),(0.76,1.08,0.028),(1,1,0),(1.12,0.92,-0.018),(1.24,0.82,-0.034),(1.40,0.66,-0.05))
fs.LIMIARES=(0.30,0.48,0.72,1.02,1.24,1.52)
fs.COR.update({'tijolo':'#a06a44','tijolo_e':'#7e5034','pimenta':'#a83a28','palha_t':'#b89a5c','roupa_b':'#d8cdb4','roupa_z':'#5a7488','couro':'#7a4e30','luz_l':'#ffd070'})
fs.refaz_paleta()
def casa(raiz):
    rnd=random.Random(4); L,P,H=240,150,128; F=-P/2
    caixa('paredes',(L,P,H),(0,0,H/2),'barro_m',raiz,3,dobra=1.4)
    caixa('rodape',(L+7,P+7,13),(0,0,6),'barro_escuro',raiz,2.4,dobra=1.2)
    # reboco caído: os tijolos de adobe aparecem
    for cx,cz,n in ((-104,30,4),(96,26,5),(14,112,4),(108,104,3)):
        for j in range(n):
            for i in range(n-abs(j-n//2)):
                x=cx+(i-n/2)*11+(j%2)*5; z=cz+(j-n/2)*6
                if abs(x)<L/2-5 and z>14: caixa('tj%d_%d_%d'%(cx,i,j),(9.6,2,4.8),(x,F-0.7,z),'tijolo' if rnd.random()<.65 else 'tijolo_e',raiz,.7)
    # rachaduras
    for k,(x,z) in enumerate(((82,104),(-20,60),(-84,96))):
        pts=[(x,F-0.6,z)]
        for i in range(5): pts.append((pts[-1][0]+rnd.uniform(-6,6),F-0.6,pts[-1][2]-rnd.uniform(5,9)))
        curvo('rx%d'%k,raiz,pts,[1.2,1,.9,.7,.5,.3],'tijolo_e',5)
    caixa('teto',(L+8,P+8,8),(0,0,H+4),'barro_escuro',raiz,2,dobra=.8)
    for s,(a,b,x,y) in enumerate(((L+10,9,0,F-1),(L+10,9,0,-F+1),(9,P+10,-L/2-1,0),(9,P+10,L/2+1,0))): caixa('mureta%d'%s,(a,b,16),(x,y,H+13),'barro_m',raiz,2.4,dobra=1.2)
    caixa('quebra',(26,14,12),(-92,F-1,H+22),'barro_escuro',raiz,3,rot=(0,r(9),0))
    for k in range(8):
        x=-105+k*30; ll=rnd.uniform(13,22)
        tubo('viga%d'%k,3.6,3.2,ll,(x,F-ll/2+2,H-9+rnd.uniform(-1,1)),'madeira_escura',raiz,rot=(r(90),0,0),lados=10); tubo('vt%d'%k,2.4,2.4,.8,(x,F-ll+1.8,H-9),'madeira',raiz,rot=(r(90),0,0),lados=10)
    # porta de tábuas entreaberta, batente, verga, degrau
    px=-50; caixa('vao',(42,3,84),(px,F-.4,42),'porta_escura',raiz,.4)
    for s in (-1,1): caixa('bat%d'%s,(6,7,88),(px+s*24,F-2,44),'madeira_escura',raiz,1)
    caixa('verga',(66,9,8),(px,F-3,91),'madeira',raiz,1.4,dobra=.6)
    for i in range(4): caixa('tab%d'%i,(8,2.4,78-rnd.uniform(0,3)),(px-17+i*8.4,F-3-i*2.6,40),'madeira' if i%2 else 'galho',raiz,.7,rot=(0,0,r(-17)))
    for z in (20,60): caixa('trv%d'%z,(33,2,5),(px-5,F-8.6,z),'madeira_escura',raiz,.6,rot=(0,0,r(-17)))
    anel('arg',3,.8,(px+6,F-13,42),'ferro_escuro',raiz,rot=(r(80),0,0))
    caixa('deg',(62,20,6),(px,F-11,3),'pedra',raiz,2,dobra=1); caixa('deg2',(50,16,5),(px+2,F-26,2),'pedra_escura',raiz,2,dobra=1)
    # janela com folhas de ripa, grade e pano
    wx=52; caixa('jan',(36,2,32),(wx,F-.6,76),'porta_escura',raiz,.4)
    caixa('peit',(46,9,4),(wx,F-4,58),'madeira',raiz,1); caixa('jv',(44,6,5),(wx,F-2.5,94),'madeira_escura',raiz,1)
    for i in range(3): tubo('gr%d'%i,.9,.9,32,(wx-10+i*10,F-2.4,76),'ferro_escuro',raiz,lados=6)
    curvo('cort',raiz,[(wx-14,F-2,90),(wx-12,F-3,76),(wx-15,F-3,62)],[4,6,4],'pano',8)
    for s in (-1,1):
        for i in range(6): caixa('rp%d_%d'%(s,i),(15,1.6,4),(wx+s*27,F-4,64+i*5),'pano_azul',raiz,.5,rot=(r(-24),0,r(-22*s)))
        for q in (-1,1): caixa('fr%d_%d'%(s,q),(2.4,2.6,34),(wx+s*27+q*8,F-4-q*s*3,76),'pano_azul',raiz,.5)
    for i,(x,m) in enumerate(((wx-14,'folha_palmeira'),(wx,'folha_escura'),(wx+13,'folha_palmeira'))):
        tubo('vs%d'%i,3.6,4.8,8,(x,F-6,64),'jarro',raiz,lados=12)
        for k in range(5): curvo('fl%d_%d'%(i,k),raiz,[(x,F-6,67),(x+(k-2)*2,F-7,73),(x+(k-2)*4.4,F-9,73+3*abs(k%2))],[1.4,1.2,.4],m,5)
    # toldo de listras, com franja e remendo, nas varas
    for i in range(9): caixa('tl%d'%i,(8.2,44,2),(px-33+i*8.2,F-20,97+math.sin(i*.8)*1.2),'toldo' if i%2 else 'toldo2',raiz,.8,rot=(r(18),0,0),dobra=.7); caixa('fj%d'%i,(7,1.4,8),(px-33+i*8.2,F-41,86-(i%3)),'toldo' if i%2 else 'toldo2',raiz,.6)
    caixa('rem',(13,10,1),(px+15,F-22,98),'pano_azul',raiz,.4,rot=(r(18),0,r(12)))
    for s in (-1,1): curvo('vr%d'%s,raiz,[(px+s*36,F-39,0),(px+s*35,F-39,45),(px+s*36,F-39,92)],[2,1.8,1.7],'galho',8)
    # réstia de pimenta, lampião, ferradura
    for i in range(11): bola('pm%d'%i,2.6,(16+(i%2)*3.4-1.7,F-3.4,86-i*3.1),'pimenta',raiz,esc=(.75,.75,1.4),seg=8)
    curvo('gl',raiz,[(-88,F,84),(-88,F-10,86),(-88,F-13,80)],[1.2,1.2,1],'ferro_escuro',6); tubo('lp',4,4,9,(-88,F-13,72),'luz_l',raiz,lados=10); tubo('lt',5.4,2,4,(-88,F-13,78),'ferro_escuro',raiz,lados=10); tubo('lb',5,5,2.4,(-88,F-13,66.5),'ferro_escuro',raiz,lados=10)
    # em cima: caixa d'água com aros, escada, esteira com pimenta secando, varal
    tubo('tq',17,17,32,(74,22,H+26),'ferrugem',raiz,lados=20)
    for z in (14,26,38): anel('ar%d'%z,17.3,1,(74,22,H+z),'ferrugem_clara',raiz)
    tubo('tp',18,3,7,(74,22,H+45),'metal',raiz,lados=20); [tubo('cn%d'%i,2,2,l,p,'metal',raiz,rot=q,lados=8) for i,(l,p,q) in enumerate(((68,(74,-32,H+13),(r(90),0,0)),(20,(74,F-6,H+22),(0,0,0)),(118,(74,F-9,H-38),(0,0,0))))]
    caixa('est',(58,34,1.6),(-54,8,H+9),'palha_t',raiz,.6,rot=(0,0,r(9)),dobra=.6)
    for i in range(34): bola('sp%d'%i,2.3,(-54+rnd.uniform(-24,24),8+rnd.uniform(-13,13),H+11),'pimenta' if i%4 else 'tamara',raiz,esc=(1.3,.8,.7),seg=8)
    for x in (-108,34): tubo('mt%d'%x,1.8,1.6,56,(x,50,H+34),'galho',raiz,lados=8)
    curvo('co',raiz,[(-108+i*142/8,50,H+59-math.sin(i/8*math.pi)*8) for i in range(9)],[.8]*9,'corda',5)
    for i,(x,w,h,m) in enumerate(((-88,20,26,'roupa_b'),(-60,15,32,'roupa_z'),(-34,24,20,'toldo'),(-6,14,28,'roupa_b'),(14,16,18,'pano_roxo'))): caixa('rp%d'%i,(w,1.2,h),(x,50,H+50-h/2),m,raiz,.5,rot=(r(4*(i%3-1)),r(3*(i%2)),0),dobra=1.6)
    for s in (-1,1): curvo('es%d'%s,raiz,[(118+s*7,F-22,0),(118+s*7,F-4,H+26)],[2,1.8],'galho',8)
    for i in range(9): z=10+i*16; caixa('dg%d'%i,(16,2.4,2.4),(118,F-22+18*z/(H+26)-1,z),'madeira',raiz,.6)
    # na frente: potes, saco, lenha, vassoura, banco, capim no pé da parede
    for i,(x,y,h,q) in enumerate(((6,-13,20,9),(24,-12,15,7),(15,-27,10,6))):
        tubo('p%da'%i,q*.62,q,h*.5,(x,F+y,h*.25),'jarro',raiz,lados=18); tubo('p%db'%i,q,q*.55,h*.4,(x,F+y,h*.7),'jarro',raiz,lados=18); anel('p%dc'%i,q*.6,1.3,(x,F+y,h*.92),'jarro',raiz); anel('p%dd'%i,q*.98,.7,(x,F+y,h*.5),'toldo2',raiz)
    bola('sc',12,(96,F-13,9),'pano',raiz,esc=(1,.8,1)); tubo('sb',3.4,6,6,(96,F-13,21),'pano',raiz,lados=12); anel('sa',3.6,1,(96,F-13,18.5),'corda',raiz)
    for i in range(7): tubo('ln%d'%i,3.4,3.4,30,(56+(i%4)*7.4-(i//4)*-3.5,F-16,4+(i//4)*6),'galho' if i%2 else 'madeira_escura',raiz,rot=(r(90),0,0),lados=9)
    curvo('vs',raiz,[(-92,F-14,4),(-96,F-3,66)],[1.2,1.1],'madeira',6); tubo('vp',5,2,13,(-91.5,F-15,7),'palha_t',raiz,lados=9)
    for i in range(46):
        x=rnd.choice((rnd.uniform(-118,-92),rnd.uniform(30,118),rnd.uniform(-118,118))); y=F-rnd.uniform(4,9)
        if -84<x<-16: continue
        curvo('cp%d'%i,raiz,[(x,y,0),(x+rnd.uniform(-2,2),y,5),(x+rnd.uniform(-5,5),y-1,rnd.uniform(7,13))],[1,.8,.2],'palha_t' if i%3 else 'folha_escura',4)
def um(f,q,dens,saida):
    bpy.ops.wm.read_factory_settings(use_empty=True); fs.MATS.clear(); fs.DOBRA=None; C.ROCHA=None
    fs.FW,fs.FH,fs.OX,fs.OY=q; raiz=C.vazio('raiz',(0,0,0)); f(raiz); fs.cena()
    fs.FW,fs.FH,fs.OX,fs.OY=[v*dens for v in q]; rd=bpy.context.scene.render; rd.resolution_x,rd.resolution_y=fs.FW*fs.SS,fs.FH*fs.SS
    b=S+'/t'
    for k in ('luz','cor','prof'): fs.render('%s_%s.png'%(b,k),k)
    Image.fromarray(fs.pixelizar(b+'_luz.png',b+'_cor.png',b+'_prof.png')).save(saida)
um(casa,(360,350,180,270),2,S+'/nova.png')
a=Image.open(M+'/arte/casa_barro.png').convert('RGBA'); a=a.resize((a.width*3,a.height*3),0); n=Image.open(S+'/nova.png'); n=n.resize((n.width*3//2,n.height*3//2),0)
f=Image.new('RGBA',(2200,1080),(210,168,114,255)); f.alpha_composite(a,(10,60)); f.alpha_composite(n,(1105,0)); f.convert('RGB').save(S+'/folha.png')
print(S)
