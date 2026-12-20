# Quita ruido de fondo con un perfil tomado de los silencios (puerta espectral suave)
import sys, numpy as np, torch, subprocess, wave
src,dst=sys.argv[1],sys.argv[2]; tramos=[tuple(map(float,s.split('-'))) for s in sys.argv[3].split(',')]
red_db=float(sys.argv[4]) if len(sys.argv)>4 else 18
sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).copy()
X=torch.stft(torch.from_numpy(x),2048,512,window=torch.hann_window(2048),return_complex=True)
M=X.abs()
fr=lambda s:int(s*sr/512)
ruido=torch.cat([M[:,fr(a):fr(b)] for a,b in tramos],1)
mu=ruido.mean(1,keepdim=True); sd=ruido.std(1,keepdim=True)
umbral=mu+1.5*sd
g=torch.clamp((M-umbral)/(umbral*1.0+1e-9),0,1)  # 0 = ruido, 1 = voz
k=torch.ones(1,1,5,7)/35
g=torch.nn.functional.conv2d(g[None,None],k,padding=(2,3))[0,0]
piso=10**(-red_db/20)
G=piso+(1-piso)*g
y=torch.istft(X*G,2048,512,window=torch.hann_window(2048),length=len(x)).numpy()
w=wave.open(dst,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());w.close()
