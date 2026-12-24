const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('fs'),{once}=require('events')
const {lips,a,b,hit,turn,stop,wait,side,back,cue,reveal,landing,relief,joke,end}=require('./timing.json')
const width=Number(process.env.ASTRA_WIDTH||1280), height=Number(process.env.ASTRA_HEIGHT||720)
const C=createCanvas(width,height),g=C.getContext('2d'),pi=Math.PI
g.scale(width/1280,height/720)
g.imageSmoothingEnabled=true
g.imageSmoothingQuality='high'
function ease(x){x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)}
function oval(x,y,w,h,c){g.fillStyle=c;g.beginPath();g.ellipse(x,y,w,h,0,0,2*pi);g.fill()}
function text(v,x,y,size,c){g.font='bold '+size+'px Nunito, sans-serif';g.fillStyle=c;g.textAlign='center';g.fillText(v,x,y)}
function star(x,y,r,c){g.save();g.translate(x,y);g.fillStyle=c;g.beginPath();for(let i=0;i<4;i++){g.rotate(pi/2);g.lineTo(r,0);g.quadraticCurveTo(0,0,0,r)}g.fill();g.restore()}
function sprite(im,x,y,h){g.drawImage(im,x-h*im.width/im.height/2,y-h/2,h*im.width/im.height,h)}
// Local coordinates follow the original tilted 2D visor and the front-facing Blender pose.
function speak(x,y,angle,level,flat){
 g.save()
 g.translate(x,y)
 g.rotate(angle)
 g.fillStyle=flat?'#160f22':'#302642'
 g.beginPath()
 g.roundRect(-20,-14,40,28,6)
 g.fill()
 const pink=flat?'#f46f9f':'#ff54cf'
 if(!level){
  g.strokeStyle=pink
  g.lineCap='round'
  g.lineWidth=4
  g.beginPath()
  g.moveTo(-13,-2)
  g.quadraticCurveTo(0,7,13,-2)
  g.stroke()
 }else if(level===3){
  oval(0,0,10,9,pink)
 }else{
  const w=[0,10,14,10,17][level], h=[0,7,13,18,22][level]
  g.beginPath()
  g.ellipse(0,-h*.44,w,h,0,0,pi)
  g.fillStyle=pink
  g.fill()
 }
 g.restore()
}
function bubble(str,x,y,who,t){
 g.save();g.font='bold 36px Nunito, sans-serif';let w=g.measureText(str).width+74
 g.translate(x,y+9*(1-ease(t*8)));let c=who?'#6137a2':'#302049';g.fillStyle=c
 g.beginPath();g.roundRect(-w/2,-42,w,84,32);g.fill()
 let p=who?Math.min(92,w*.22):-Math.min(154,w*.3)
 g.beginPath();g.moveTo(p-19,38);g.lineTo(p+(who?16:-16),61);g.lineTo(p+19,38);g.fill()
 text(str,0,12,36,'white');g.restore()
}
;(async()=>{
let [obs,zen,...z]=await Promise.all(['student_chibi.png','robot_mentor.png',...Array.from({length:84},(_,i)=>'turn/zeno_'+String(i+1).padStart(4,'0')+'.png')].map(v=>loadImage(v)))
const poses=await Promise.all(Array.from({length:6},(_,i)=>loadImage('reveal/pose'+i+'.webp')))
let grad=g.createLinearGradient(0,0,1000,720);grad.addColorStop(0,'#faf7ff');grad.addColorStop(1,'#e5daf6')
for(let i=0;i<Math.ceil(end*24);i++){
 let t=i/24,s=t-hit,rev=ease((s+.22)/.46),react=ease((t-stop)/.2),bob=6*Math.sin(t*3.15)
 g.fillStyle=grad;g.fillRect(0,0,1280,720)
 oval(66,694,450,241,'#e8ddf7');oval(1240,120,367,340,'#f6f0ff')
 g.strokeStyle='#c9afe482';g.lineWidth=2;g.beginPath();g.arc(1160,24,330+t*1.4,0,2*pi);g.stroke()
 for(let x=0;x<5;x++)for(let y=0;y<4;y++)oval(53+x*16,190+y*16,2,2,'#c9b2df')
 for(let [x,y] of [[138,494],[668,357],[1157,537],[1100,206]])star(x,y,10+3*Math.sin(t*3+x),'#bca0db')
 text('LEARN WITH OBSCURE',161,49,18,'#755791')
 let push=ease((t-stop)/.36)*.07-ease((t-back)/.45)*.07
 g.save();g.translate(640,422);g.scale(1+push,1+push);g.translate(-640,-422)
 const X=875+45*ease((t-cue)/1.1), Y=398
 for(let j=12;j>0;j--){oval(375,636,j*13,j*1.45,'#63369809');oval(X,630,j*10,j*1.22,'#63369809')}
 // Hold the 2D pose through Zeno's punch line, then reveal the Blender performance.
 const delta=t-reveal
 const progress=ease((delta+.34)/.68)
 const sweep=668-520*progress
 if(progress<1){
  g.save();g.beginPath();g.rect(0,0,640,sweep);g.clip()
  sprite(obs,375-15*react,410-15*Math.sin(pi*react),464)
  g.restore()
 }
 if(progress>0){
  let pose=1+Math.round(Math.max(0,delta)*12)
  if(t>=landing&&t<relief)pose=Math.round(32+5*(t-landing)/(relief-landing))
  if(t>=relief&&t<joke)pose=Math.round(37+6*(t-relief)/(joke-relief))
  if(t>=joke){
   const q=(t-joke)/(end-joke-.84)
   const beats=[43,44,45,47,46,44,43,45,46,47,48,49,51,49,48,46,47,49,51,52,54]
   pose=beats[Math.min(beats.length-1,Math.floor(q*beats.length))]
  }
  const idx=Math.min(53,pose-1),j=idx%9
  g.save();g.beginPath();g.rect(0,sweep,685,720-sweep);g.clip()
  for(let k=1;k<=9;k++)oval(562,632,10*k,1.55*k,'rgba(61,29,97,'+(.014*ease((t-landing+.42)/.42))+')')
  // Once seated, keep the same curls and silhouette through the punchline.
  // The earlier Blender frames still animate the laptop landing and reaction.
  if(t>=joke){
   g.drawImage(poses[5],0,0,512,512,166,151,534,534)
   const scale=534/512, offset=[-1,-1,0,0,1,1,2,2,3,3,3,3][idx-42]
   g.beginPath()
   g.ellipse(166+205*scale,151+248*scale,35*scale,19*scale,0,0,2*pi)
   g.clip()
   g.drawImage(poses[Math.floor(idx/9)],j%3*512+165+offset,Math.floor(j/3)*512+224,
               80,48,166+165*scale,151+224*scale,80*scale,48*scale)
  }else{
   g.drawImage(poses[Math.floor(idx/9)],j%3*512,Math.floor(j/3)*512,512,512,166,151,534,534)
  }
  g.restore()
 }
 if(progress>0&&progress<1){
  g.save();g.shadowColor='#ad57ef';g.shadowBlur=20
  oval(368,sweep,212,5,'white')
  for(let j=0;j<18;j++){
   const u=j*2.4+delta*.4,r=177+progress*85
   star(366+Math.cos(u)*r,405+Math.sin(u)*r,13*Math.sin(progress*pi),j%2?'#a961da':'white')
  }
  g.restore()
 }
 if(t>stop&&t<back){g.save();g.translate(555,244);g.rotate(.22);text(t<side?'?':'?!',0,0,52*react,'#7541b0');g.restore()}
 if(t<stop)for(let j=0;j<3;j++){let v=(t*3+j*.24)%1;g.globalAlpha=Math.sin(pi*v);g.fillStyle='#9d68ce';g.fillRect(546+j*14,518-24*v-j*8,8,4)}g.globalAlpha=1
 let f=t<stop?1+(t-turn)*24:t<back?29+15*(t-stop)/(back-stop):45+(t-back)*24
 f=Math.max(1,Math.min(84,Math.round(f)))
 if(rev<1){g.save();g.beginPath();g.rect(X-240,Y-215+430*rev,480,430*(1-rev));g.clip();sprite(zen,X,Y+bob,398)
 if(t>=b && t<turn)speak(X+4,Y+bob-7,.14,lips[0][Math.floor((t-b)*24)],true)
 g.restore()}
 if(rev>0){
 g.save();if(rev<1){g.beginPath();g.rect(X-260,Y-215,520,430*rev);g.clip()}
 if(t>=cue){
  // Zeno gestures toward Obscure, then follows his reaction.
  const sequence=[[cue,84],[reveal-.42,84],[reveal,58],[reveal+.6,47],[landing,45],[relief,55],[joke,74],[end-1,81],[end-.45,66],[end,76]]
  let i=1
  while(i<sequence.length-1&&sequence[i][0]<t)i++
  const [l,m]=sequence[i-1],[r,n]=sequence[i]
  f=Math.round(m+(n-m)*ease((t-l)/(r-l)))
 }
 sprite(z[f-1],X,Y+10+(t>cue?6*Math.sin(3*(t-cue)):0)+(t>=stop&&t<back?4*Math.sin(pi*(t-stop)/(back-stop)):0),500)
 if(t>=cue && t<reveal-.42)speak(X,Y-11+6*Math.sin(3*(t-cue)),0,lips[1][Math.floor((t-cue)*24)],false)
 g.restore()}
 if(Math.abs(s)<.54){
 let k=Math.sin(pi*ease((s+.54)/1.08))
 for(let j=0;j<18;j++){let angle=j*2.4+.5*s,r=149+(s+.54)*118+23*Math.sin(j*7)
 star(X+Math.cos(angle)*r,Y+Math.sin(angle)*r*.86,14*k,j%2?'#a750e7':'white')}
 if(rev>0&&rev<1){let y=Y-215+430*rev;g.shadowColor='#b33bff';g.shadowBlur=23;oval(X,y,232,6,'white');g.shadowBlur=0}}
 g.restore()
 if(t>=a-.1&&t<b-.22)bubble('Zeno, what did 6.3 Astra help us build?',510,106,0,t-a+.1)
 else if(t>=b-.08&&t<hit-.36)bubble('Well, for starters…',810,105,1,t-b+.08)
 else if(t>=hit-.36&&t<turn+.35)bubble('This!',820,105,1,t-hit+.36)
 else if(t>=wait-.07&&t<side)bubble('Wait…',392,88,0,t-wait+.07)
 else if(t>=side&&t<back+.32)bubble('You have a SIDE?!',446,88,0,t-side)
 else if(t>=cue&&t<reveal-.08)bubble('Your turn.',866,106,1,t-cue)
 else if(t>=relief&&t<joke-.04)bubble('Finally!',420,98,0,t-relief)
 else if(t>=joke&&t<joke+.55*(end-joke-.84))bubble('I have been holding that thing…',475,98,0,t-joke)
 else if(t>=joke&&t<end-.35)bubble('…since Binary Search!',452,98,0,t-joke-.55*(end-joke-.84))
 if(process.argv[2]){if([302,321,335,362,383,399,425,465,495].includes(i))fs.writeFileSync('shot'+i+'.png',C.toBuffer('image/png'))}
 else if(!process.stdout.write(C.data()))await once(process.stdout,'drain')
}
})()
