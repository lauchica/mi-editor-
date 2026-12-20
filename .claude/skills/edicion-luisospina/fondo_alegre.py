# Base musical alegre tipo video explicativo, generada con código (100 % libre de derechos).
# Uso: python3 fondo_alegre.py salida.wav duracion_en_segundos
# Do mayor (C-G-Am-F), 112 bpm, marimba + pad + bajo + bombo, palmas y shaker.
import sys, numpy as np, wave
dst=sys.argv[1]; dur=float(sys.argv[2])
sr=48000; bpm=112; beat=60/bpm; n=int(sr*dur); t=np.arange(n)/sr
out=np.zeros((n,2)); rng=np.random.default_rng(7)
nf=lambda m:440*2**((m-69)/12)
def add(a0,v,pan=0.5):
    if a0>=n: return
    L=min(len(v),n-a0); out[a0:a0+L,0]+=v[:L]*(1-pan); out[a0:a0+L,1]+=v[:L]*pan
def marimba(f,d=0.45):
    x=np.arange(int(d*sr))/sr
    return np.sin(2*np.pi*f*x)*np.exp(-x/0.16)+0.35*np.sin(2*np.pi*f*4*x)*np.exp(-x/0.03)
prog=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]
bar=4*beat
mel=[[72,None,76,None,79,76,None,74],[71,None,74,None,79,None,74,71],[72,None,76,None,81,79,76,None],[77,None,76,None,74,72,None,None]]
for k in range(int(dur/bar)+1):
    ch=prog[k%4]; s=k*bar
    i0=int(s*sr); i1=min(n,int((s+bar)*sr)+int(.3*sr))
    if i0<n:
        tt=t[i0:i1]-s; env=np.minimum(1,tt/0.15)*np.exp(-np.maximum(0,tt-bar)/0.2)
        pad=sum(np.sin(2*np.pi*nf(m)*tt)+0.5*np.sin(2*np.pi*nf(m+12)*1.002*tt) for m in ch)/len(ch)
        out[i0:i1]+=0.07*(pad*env)[:,None]
    for j in range(4):
        m=ch[0]-24+(7 if j%2 else 0); x=np.arange(int(beat*0.9*sr))/sr
        add(int((s+j*beat)*sr),0.20*np.sin(2*np.pi*nf(m)*x)*np.exp(-x/0.25))
    for j,m in enumerate(mel[k%4]):
        if m: add(int((s+j*beat/2)*sr),0.10*marimba(nf(m)),0.6)
    for j in range(8):
        add(int((s+j*beat/2+beat/4)*sr),0.035*marimba(nf(ch[j%3]+12),0.3),0.35)
for j in range(int(dur/beat)+1):
    st=j*beat
    if j%2==0:
        x=np.arange(int(.25*sr))/sr; add(int(st*sr),0.32*np.sin(2*np.pi*(55+90*np.exp(-x/0.025))*x)*np.exp(-x/0.10))
    else:
        L=int(.15*sr); x=np.arange(L)/sr; c=rng.normal(0,1,L)
        env=np.exp(-x/0.035)+0.6*np.exp(-np.maximum(0,x-0.01)/0.03)*(x>0.01)
        add(int(st*sr),np.convolve(c,[1,-0.9],'same')*env*0.09)
    for q in range(4):
        L=int(.04*sr); x=np.arange(L)/sr
        add(int((st+q*beat/4)*sr),np.diff(np.concatenate([[0],rng.normal(0,1,L)]))*np.exp(-x/0.01)*(0.018 if q%2 else 0.01),0.7)
fade=np.ones(n); fi=int(0.5*sr); fo=int(1.2*sr)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
out*=fade[:,None]; out/=np.abs(out).max()*1.1
w=wave.open(dst,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
