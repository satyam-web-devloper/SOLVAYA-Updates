from PIL import Image,ImageDraw,ImageFont
import numpy as np, subprocess as sp, math, wave, os
P=os.path.dirname(os.path.abspath(__file__))
W,H=720,1280
C='#67dbff';B='#3788ff';M='#a1b6d2';T='#f5f8ff';K='#142742'
font='/usr/share/fonts/truetype/lato/Lato-Heavy.ttf'
def txt(d,x,y,s,n=30,c=T,a='la'): d.text((x,y),s,font=ImageFont.truetype(font,n),fill=c,anchor=a)
def box(d,b,c=K,r=18,o=None):d.rounded_rectangle(b,r,fill=c,outline=o,width=2)
def logo(d,x,y,s):d.polygon([(x+u*s,y+v*s) for u,v in [(-.1,-.5),(-.5,.12),(-.05,.12),(-.25,.5),(.55,-.16),(.1,-.16),(.3,-.5)]],fill=C)
S=[
(10,'THE REALITY','Har din ek naya plan...','Distractions ke beech kitne plans poore hote hain?','Har din ek naya plan. Distractions ke beech kitne plans poore hote hain?','student'),
(10,'THE REALISATION','Change the system.','Badalne ki zaroorat sapno ko nahi, system ko hai.','Badalne ki zaroorat sapno ko nahi, system ko hai.','list'),
(8,'INTRODUCING','SOLVAYA','Built for students. Designed for progress.','Introducing Solvaya. Students ke liye bana, progress ke liye design kiya gaya.','logo'),
(6,'STUDY TRACKER','Plan smarter.','Har chapter ka plan. Har task ka track.','Har chapter ka plan. Har task ka track.','study'),
(6,'FOCUS MODE','Find your focus.','Distractions kam. Concentration zyada.','Distractions kam. Concentration zyada.','focus'),
(6,'RESOURCES','Everything organised.','Notes, revision aur resources. Sab ek jagah.','Notes, revision aur resources. Sab ek jagah.','resources'),
(6,'PERFORMANCE','See your progress.','Mistakes se seekho. Apni growth dekho.','Mistakes se seekho. Apni growth dekho.','analytics'),
(8,'THE COMEBACK','Better, every day.','Perfect banna zaroori nahi. Har din thoda better bano.','Perfect banna zaroori nahi. Har din thoda better bano.','good'),
(10,'YOUR JOURNEY','SOLVAYA','Your comeback starts here.','Tumhare goals. Tumhari journey. Tumhara Solvaya.','end')]
y,x=np.mgrid[0:H,0:W];g=np.exp(-((x-490)**2/420**2+(y-500)**2/620**2));bg=Image.fromarray(np.uint8(np.stack([6+9*g,13+23*g,28+48*g],axis=-1)))
def wrap(d,s,n):
 f=ImageFont.truetype(font,n);out=[];a=''
 for w in s.split():
  z=(a+' '+w).strip()
  if a and d.textlength(z,font=f)>610:out.append(a);a=w
  else:a=z
 return out+[a]
def student(d,good):
 box(d,(70,270,650,830),'#0c1b2d',32,'#284968');box(d,(430,310,610,550),'#193650',14,'#43698d');d.line((520,310,520,550),fill='#43698d',width=3);d.line((430,430,610,430),fill='#43698d',width=3)
 box(d,(100,700,620,738),'#345877',9);d.rectangle((130,738,150,805),fill='#345877');d.rectangle((570,738,590,805),fill='#345877')
 d.line([(150,690),(150,480),(232,425)],fill='#75a0bd',width=12);d.polygon([(210,420),(275,449),(232,502),(180,468)],fill=C)
 box(d,(255,520,431,700),'#2b69ae' if good else '#40526a',55);d.ellipse((282,385,413,533),fill='#bb886b');d.pieslice((272,365,421,515),180,359,fill='#0b1524');d.rectangle((325,508,367,548),fill='#bb886b')
 d.line([(290,585),(260,648),(335,678)],fill='#bb886b',width=22,joint='curve');d.line([(407,585),(448,635),(390,680) if good else (469,567)],fill='#bb886b',width=22,joint='curve')
 d.polygon([(252,658),(338,649),(371,662),(424,650),(483,664),(472,695),(372,687),(277,696)],fill='#d8e6ef')
 if not good:
  box(d,(447,530,489,602),'#1d5b9d',8,C)
  for xx,yy,s in [(480,390,'NEW'),(510,464,'PLAY'),(446,300,'+1')]:box(d,(xx,yy,xx+90,yy+44),K,10,B);txt(d,xx+45,yy+22,s,17,C,'mm')
def phone(d,k):
 box(d,(164,260,556,900),'#040b16',46,'#6a90b7');box(d,(176,273,544,887),'#0a192d',39);box(d,(305,286,415,297),'#34495e',5);txt(d,205,325,'9:41',18,M);logo(d,222,373,25);txt(d,249,373,'SOLVAYA',22,T,'lm')
 txt(d,205,419,{'study':'Today\'s plan','focus':'Focus session','resources':'Resources','analytics':'Performance'}[k],31)
 if k=='focus':
  txt(d,205,464,'One task at a time',19,M);d.ellipse((241,515,479,753),outline='#263e59',width=15);d.arc((241,515,479,753),-90,180,fill=C,width=15);txt(d,360,632,'25:00',56,T,'mm');box(d,(220,790,500,844),B);txt(d,360,817,'Start session',23,T,'mm')
 elif k=='analytics':
  box(d,(201,505,518,700));txt(d,220,525,'WEEKLY STUDY',17,M)
  for j,v in enumerate([35,62,48,86,73,105,125]):box(d,(226+39*j,680-v,248+39*j,680),C if j==6 else B,6)
  box(d,(201,720,518,835));txt(d,222,740,'Mistake analysis',24);txt(d,222,780,'Review - Learn - Improve',17,M)
 else:
  rows=['Science|Carbon compounds','Mathematics|Practice questions','Revision|Review mistakes'] if k=='study' else ['My notes|Chapter summaries','PDF library|Study materials','Revision vault|Quick review','Saved questions|Practice again']
  if k=='study':box(d,(201,480,518,588));txt(d,220,495,'DAILY PROGRESS',16,C);txt(d,220,529,'3 of 5 tasks',25);box(d,(220,569,495,577),'#294562',4);box(d,(220,569,386,577),B,4)
  for j,item in enumerate(rows):
   a,b=item.split('|');yy=(605 if k=='study' else 480)+j*(76 if k=='study' else 88)
   box(d,(201,yy,518,yy+68));box(d,(215,yy+15,255,yy+55),'#234a76',9);txt(d,235,yy+35,'+',20,C,'mm');txt(d,270,yy+9,a,20);txt(d,270,yy+38,b,15,M)
 txt(d,360,868,'CONCEPT UI',13,M,'mm')
for i,(dur,k,title,cap,narr,kind) in enumerate(S):
 im=bg.copy();d=ImageDraw.Draw(im);txt(d,55,55,'SOLVAYA',26,C);txt(d,665,55,'PROMO CONCEPT',16,M,'ra');d.line((55,102,665,102),fill='#294463',width=2);txt(d,55,140,f'{i+1:02d} / {k}',23,C)
 if kind in ('student','good'):student(d,kind=='good')
 elif kind=='list':
  box(d,(105,290,615,825),'#10233b',32,'#45698c');txt(d,145,332,'TODAY\'S PLAN',26,M);txt(d,145,390,'Not finished.',48)
  for j,s in enumerate(['Complete science chapter','Practice mathematics','Revise important topics']):
   yy=490+j*80;box(d,(145,yy,575,yy+62));box(d,(162,yy+17,191,yy+46),'#263c55',5,M);txt(d,209,yy+31,s,22,T,'lm')
  txt(d,145,755,'A fresh start is possible.',26,C)
 elif kind in ('logo','end'):
  for rad in [110,155,210,260]:d.ellipse((360-rad,550-rad,360+rad,550+rad),outline='#244773',width=2)
  box(d,(250,440,470,660),'#122d51',49,B);logo(d,360,550,150)
  if kind=='end':txt(d,360,741,'Quality First. Privacy Always.',27,T,'mm');txt(d,360,780,'Private by Design. Local by Default.',22,M,'mm')
 else:phone(d,kind)
 yy=930
 for a in wrap(d,title,54):txt(d,55,yy,a,54);yy+=65
 yy=max(1020,yy+12)
 for a in wrap(d,cap,29):txt(d,55,yy,a,29,M);yy+=39
 d.line((55,1185,665,1185),fill='#294463',width=2);txt(d,55,1207,'MADE BY SATYAM',18,C);txt(d,665,1207,f'{i+1:02d} / 09',18,M,'ra');im.save(f'{P}/s{i}.png')
sr=24000;total=sum(s[0] for s in S);audio=np.zeros(total*sr,dtype=np.float32);t=np.arange(len(audio))/sr
for start,stop,root in [(0,20,55),(20,40,65.4),(40,52,73.4),(52,70,82.4)]:
 mask=(t>=start)&(t<stop);tt=t[mask]-start;en=np.minimum(1,tt/1.2)*np.minimum(1,(stop-start-tt)/1.2)
 audio[mask]+=sum(np.sin(2*np.pi*root*k*tt+.3*np.sin(tt)) for k in [1,1.5,2,2.378])*.025*en
for bt in np.arange(0,total,.65):
 j=int(bt*sr);n=min(int(.25*sr),len(audio)-j);q=np.arange(n)/sr;audio[j:j+n]+=np.sin(2*np.pi*(65*q-40*q*q))*np.exp(-q*18)*(.07 if bt>20 else .035)
start=0
for i,(dur,_,_,_,narr,_) in enumerate(S):
 wav=f'{P}/v{i}.wav'
 sp.run(['espeak','-v','hi','-s','142','-p','40','-w',wav,narr],check=True)
 v=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',wav,'-f','f32le','-ac','1','-ar',str(sr),'-']),dtype=np.float32).copy()
 limit=int((dur-.85)*sr)
 if len(v)>limit:
  speed=min(2,len(v)/limit+0.025)
  v=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',wav,'-af',f'atempo={speed}','-f','f32le','-ac','1','-ar',str(sr),'-']),dtype=np.float32).copy()[:limit]
 v=v/max(.12,np.max(np.abs(v)))*.63;j=int((start+.4)*sr)
 audio[j:j+len(v)]*=.42;audio[j:j+len(v)]+=v;start+=dur
with wave.open(P+'/mix.wav','wb') as f:
 f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr)
 f.writeframes((np.clip(audio,-1,1)*32767).astype('<i2').tobytes())
with open(P+'/list.txt','w') as f:
 for i in range(len(S)):f.write(f"file 's{i}.mp4'\n")
for i,s in enumerate(S):
 n=s[0]*24
 vf=f"zoompan=z='1+0.035*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=720x1280:fps=24,fade=t=in:st=0:d=0.18,fade=t=out:st={s[0]-.2}:d=0.2,format=yuv420p"
 sp.run(['ffmpeg','-y','-v','error','-i',f'{P}/s{i}.png','-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','ultrafast','-crf','22','-threads','3',f'{P}/s{i}.mp4'],check=True)
sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',P+'/list.txt','-i',P+'/mix.wav','-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',P+'/SOLVAYA_Promo_Hinglish.mp4'],check=True)
print('Created',P+'/SOLVAYA_Promo_Hinglish.mp4')
