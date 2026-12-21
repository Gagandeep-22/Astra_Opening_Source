from pathlib import Path
import subprocess as sp,os,sys,json,wave
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
S=48000
lines=[('Achird','Zeno, what can Astra six point three actually do?'),('Leda','Well, for starters... this!'),('Achird','Wait...'),('Achird','You have a SIDE?!')]
official='--gemini' in sys.argv
root=Path('voices' if official else 'scratch_audio')
root.mkdir(exist_ok=True)
clips=[]
for i,(voice,line) in enumerate(lines):
 p=root/f'{i}.wav'
 if not p.exists():
  if official:
   from google import genai
   from google.genai import types
   client=genai.Client(api_key=os.environ['GEMINI_API_KEY'])
   style=['Youthful, conversational and sincerely curious','Playful and confident, take a beat before this','Caught completely off guard','Incredulous, amused, emphasize side'][i]
   r=client.models.generate_content(model='gemini-3.1-flash-tts-preview',contents=style+'. Say only the following line: '+line,config=types.GenerateContentConfig(response_modalities=['AUDIO'],speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)))))
   raw=r.candidates[0].content.parts[0].inline_data.data
   with wave.open(str(p),'wb') as w:w.setparams((1,2,24000,0,'NONE',''));w.writeframes(raw)
  else:
   t=['Zeno, what can Astra six point three actually do?','Well, for starters. This!','Wait!','You have a side?'][i]
   sp.run(['ffmpeg','-loglevel','error','-f','lavfi','-i',f"flite=text='{t}':voice="+('slt' if i==1 else 'rms'),str(p)],check=True)
 sr,x=wavfile.read(p);x=resample_poly(x.astype(float),S,sr);x/=max(abs(x))
 ix=np.where(abs(x)>.014)[0];x=x[max(0,ix[0]-1800):ix[-1]+2400];clips.append(x*.64)
d=[len(x)/S for x in clips]
a=.48;b=a+d[0]+.42;hit=b+d[1]-.12;turn=hit+.39;stop=turn+1.14;wait=stop+.32;side=wait+d[2]+.36;back=side+d[3]+.12;end=back+1.85
json.dump(dict(a=a,b=b,hit=hit,turn=turn,stop=stop,wait=wait,side=side,back=back,end=end),open('timing.json','w'))
print(d,open('timing.json').read())
mix=np.zeros(int(S*end))
def put(t,v):
 i=round(S*t);mix[i:i+len(v)]+=v
for t,x in zip([a,b,wait,side],clips):put(t,x)
rng=np.random.default_rng(27)
for t in np.arange(.08,stop-.1,.135):
 if rng.random()<.24:continue
 q=np.arange(2200)/S
 put(t+rng.random()*.046,(.076*rng.normal(size=len(q))+.08*np.sin(q*rng.uniform(2400,4200)))*np.exp(-110*q))
for t,n,vol in [(hit-.14,440,.075),(hit,660,.09),(hit+.13,880,.078),(back+.83,1175,.067),(back+.92,1568,.048)]:
 q=np.arange(S//2)/S;put(t,vol*np.sin(2*np.pi*n*q)*np.exp(-9*q)*(1-np.exp(-160*q)))
for t in [hit-.32,turn+.25,back+.08]:
 q=np.arange(int(S*.56))/S;put(t,np.convolve(rng.normal(size=len(q)),np.ones(32)/32,'same')*np.sin(q*np.pi/.56)**2*.24)
wavfile.write('mix.wav',S,(np.tanh(mix*1.46)*31600).astype('int16'))
