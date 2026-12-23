import hashlib
from pathlib import Path
import subprocess as sp,os,sys,json,wave
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
S=48000
lines=[('Achird','Zeno, what did six point three Astra help us build?'),('Leda','Well, for starters... this!'),('Achird','Wait...'),('Achird','You have a SIDE?!')]
lines += [
 ('Leda','Your turn.'),
 ('Achird','Finally!'),
 ('Achird','I have been holding that thing since Binary Search!'),
]
official='--gemini'  in sys.argv
root=Path('voices' if official else 'scratch_audio')
root.mkdir(exist_ok=True)
clips=[]
for i,(voice,line) in enumerate(lines):
 style=['Youthful, conversational and sincerely curious','Playful and confident, take a beat before this','Caught completely off guard','Incredulous, amused, emphasize side','Warm, playful and mischievous','A huge sigh of relief','Amused, stress Binary Search like an inside joke'][i]
 model='gemini-3.1-flash-tts-preview'
 speaker='slt' if voice=='Leda' else 'rms'
 spoken=line.replace('... this!', '. This!').replace('Wait...', 'Wait!').replace('SIDE?!','side?')
 settings=[model,voice,line,style] if official else ['flite',speaker,spoken]
 token=hashlib.sha256(json.dumps(settings).encode()).hexdigest()[:20]
 p=root/f'{token}.wav'
 temp=p.with_suffix('.tmp.wav')
 print('Final' if official else 'Draft',i,'cached' if p.is_file() else 'generating',p)
 if not p.exists():
  if official:
   from google import genai
   from google.genai import types
   client=genai.Client(api_key=os.environ['GEMINI_API_KEY'])
   r=client.models.generate_content(model=model,contents=style+'. Say only the following line: '+line,config=types.GenerateContentConfig(response_modalities=['AUDIO'],speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)))))
   raw=r.candidates[0].content.parts[0].inline_data.data
   with wave.open(str(temp),'wb') as w:w.setparams((1,2,24000,0,'NONE',''));w.writeframes(raw)
  else:
   from local_voice import flite, windows_voice
   source=root/'line.txt'
   source.write_text(spoken,encoding='utf8')
   if not flite:
    windows_voice('Z' if speaker=='slt' else 'O',source,temp)
   else:
    sp.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i',f"flite=textfile={source.as_posix()}:voice={speaker}",str(temp)],check=True)
   source.unlink()
  temp.replace(p)
 sr,x=wavfile.read(p);x=resample_poly(x.astype(float),S,sr);x/=max(abs(x))
 ix=np.where(abs(x)>.014)[0];x=x[max(0,ix[0]-1800):ix[-1]+2400];clips.append(x*.64)
d=[len(x)/S for x in clips]
a=.48;b=a+d[0]+.42;hit=b+d[1]-.12;turn=hit+.39;stop=turn+1.14;wait=stop+.32;side=wait+d[2]+.36;back=side+d[3]+.12;cue=back+1.85
reveal=cue+d[4]+.42
landing=reveal+31/12
relief=landing+.38
joke=relief+d[5]+.23
end=joke+d[6]+.84
json.dump(dict(a=a,b=b,hit=hit,turn=turn,stop=stop,wait=wait,side=side,back=back,cue=cue,reveal=reveal,landing=landing,relief=relief,joke=joke,end=end),open('timing.json','w'))
print(d,open('timing.json').read())
mix=np.zeros(int(S*end))
def put(t,v):
 i=round(S*t);mix[i:i+len(v)]+=v
for t,x in zip([a,b,wait,side,cue,relief,joke],clips):put(t,x)
rng=np.random.default_rng(27)
for t in np.arange(.08,stop-.1,.135):
 if rng.random()<.24:continue
 q=np.arange(2200)/S
 put(t+rng.random()*.046,(.076*rng.normal(size=len(q))+.08*np.sin(q*rng.uniform(2400,4200)))*np.exp(-110*q))
for t,n,vol in [(hit-.14,440,.075),(hit,660,.09),(hit+.13,880,.078),(back+.83,1175,.067),(back+.92,1568,.048)]:
 q=np.arange(S//2)/S;put(t,vol*np.sin(2*np.pi*n*q)*np.exp(-9*q)*(1-np.exp(-160*q)))
for t in [hit-.32,turn+.25,back+.08]:
 q=np.arange(int(S*.56))/S;put(t,np.convolve(rng.normal(size=len(q)),np.ones(32)/32,'same')*np.sin(q*np.pi/.56)**2*.24)
for off,n in [(-.19,523),(-.08,659),(.04,784),(.17,1047)]:
 q=np.arange(S//2)/S
 put(reveal+off,.073*np.sin(2*np.pi*n*q)*np.exp(-8*q)*(1-np.exp(-160*q)))
q=np.arange(int(.55*S))/S
put(reveal-.27,np.convolve(rng.normal(size=len(q)),np.ones(30)/30,'same')*np.sin(q*np.pi/.55)**2*.28)
q=np.arange(int(.25*S))/S
put(landing,.23*np.sin(2*np.pi*(122*q-94*q*q))*np.exp(-27*q)+.054*rng.normal(size=len(q))*np.exp(-75*q))
wavfile.write('mix.wav' ,S,(np.tanh(mix*1.46)*31600).astype('int16'))
