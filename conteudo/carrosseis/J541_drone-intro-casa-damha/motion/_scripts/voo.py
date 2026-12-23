# Voo de drone: aproximação contínua de wide2 -> wide1 -> quadro 0 real, saída 1080x1920 30 fps
# uso: python voo.py previa t1,t2,...   |   python voo.py video saida.mp4
import cv2, numpy as np, json, sys, subprocess, math
FF='C:/Users/DELL/AppData/Local/Programs/Python/Python312/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe'
OW,OH,FPS=1080,1920,30
VOO,PARADO=4.0,0.25            # segundos de voo + quadro parado antes do vídeo começar
TOTAL=VOO+PARADO
A=json.load(open('img/alinhamento.json'))
def h(M): return np.vstack([np.array(M),[0,0,1]])
W1=h(A['w1_in_w2']); F0=W1@h(A['f0_in_w1'])
w2=cv2.imread('img/wide2.png').astype(np.float32)
w1=cv2.imread('img/wide1.png').astype(np.float32)
f0=cv2.imread('img/f0.png').astype(np.float32)
# iguala cor: transfere média/desvio em Lab da região sobreposta (camada de cima define)
def iguala(img,ref,M):
    reg=cv2.warpAffine(img,np.linalg.inv(M)[:2],(ref.shape[1],ref.shape[0]),flags=cv2.INTER_AREA)
    a=cv2.cvtColor((reg/255).astype(np.float32),cv2.COLOR_BGR2LAB).reshape(-1,3)
    b=cv2.cvtColor((ref/255).astype(np.float32),cv2.COLOR_BGR2LAB).reshape(-1,3)
    L=cv2.cvtColor((img/255).astype(np.float32),cv2.COLOR_BGR2LAB)
    L=(L-a.mean(0))*(b.std(0)/a.std(0))+b.mean(0)
    return np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255,0,255)
w1=iguala(w1,f0,h(A['f0_in_w1']))
w2=iguala(w2,w1,W1)
def pena(h_,w_,b):
    m=np.ones((h_,w_),np.float32)
    r=np.minimum(np.minimum(np.arange(w_)[None,:],w_-1-np.arange(w_)[None,:]),np.minimum(np.arange(h_)[:,None],h_-1-np.arange(h_)[:,None]))
    return np.clip(r/b,0,1)**1.5*m
m1=pena(*w1.shape[:2],60); m0=pena(*f0.shape[:2],40)
# câmera: retângulo 9:16 no espaço do wide2
endc=(F0@[360,640,1])[:2]; endw=720*math.hypot(F0[0,0],F0[1,0])
stw=864*0.9; stc=np.array([512.0,768.0])
def cam(t):
    u=min(t/VOO,1)
    p=1-(1-u)**3                            # chega embalado e freia até parar
    vw=math.exp(math.log(stw)+(math.log(endw)-math.log(stw))*p)
    k=(vw-endw)/(stw-endw)
    c=endc+(stc-endc)*k
    roll=(-2.2+0.5*math.sin(u*5.0))*k        # leve inclinação de drone que endireita na chegada
    bob=6*math.sin(u*7.3)*k                  # balanço vertical
    return c+[0,bob],vw,roll,p
def quadro(t):
    c,vw,roll,p=cam(t)
    s=OW/vw; a=math.radians(roll)
    R=np.array([[s*math.cos(a),-s*math.sin(a),0],[s*math.sin(a),s*math.cos(a),0],[0,0,1]])
    Mc=np.array([[1,0,OW/2],[0,1,OH/2],[0,0,1]])@R@np.array([[1,0,-c[0]],[0,1,-c[1]],[0,0,1]])
    out=cv2.warpAffine(w2,Mc[:2],(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    for img,msk,M,op in ((w1,m1,Mc@W1,1.0),(f0,m0,Mc@F0,np.clip((p-0.5)/0.35,0,1))):
        if op<=0: continue
        L=cv2.warpAffine(img,M[:2],(OW,OH),flags=cv2.INTER_CUBIC)
        k=cv2.warpAffine(msk,M[:2],(OW,OH),flags=cv2.INTER_LINEAR)[...,None]*op
        out=out*(1-k)+L*k
    return out
def borrado(t):
    # desfoque de movimento: média de 3 sub-quadros
    return sum(quadro(t+d/FPS) for d in (-0.33,0,0.33))/3 if t<VOO-0.3 else quadro(min(t,VOO))
modo,arg=sys.argv[1],sys.argv[2]
if modo=='previa':
    ims=[cv2.resize(np.clip(borrado(float(x)),0,255).astype(np.uint8),(300,533)) for x in arg.split(',')]
    cv2.imwrite('previa/grid.jpg',np.hstack(ims)); print('ok')
else:
    n=round(TOTAL*FPS)
    p=subprocess.Popen([FF,'-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-pix_fmt','yuv420p','-crf','15','-preset','slow',arg],stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(np.clip(borrado(i/FPS),0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print('ok',arg,n,'quadros')
