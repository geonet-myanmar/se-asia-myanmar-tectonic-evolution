from PIL import Image,ImageDraw,ImageFont
from math import *
import pickle,functools,subprocess,sys,imageio_ffmpeg
land=pickle.load(open('/tmp/land','rb'))
navy='#071924';sea='#0e3449';mint='#80dfca';gold='#ffcb75';white='#f3f5ef';gray='#abc5ce';green='#347b72';blue='#4da5cd';red='#ff865d'
@functools.cache
def font(n,b):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def txt(x,y,s,n=18,c=white,b=False,a='mm',halo=0):
 d.text((x,y),s,c,font(n,b),anchor=a,stroke_width=halo,stroke_fill=navy)
def line(p,c,w=2):d.line(p,c,w,joint='curve')
def poly(p,c,edge=None):d.polygon(p,c,edge,width=2)
def dot(x,y,r,c=None,e=None,w=2):d.ellipse((x-r,y-r,x+r,y+r),c,e,w)
def arrow(x,y,X,Y,c=gold,w=4):
 a=atan2(Y-y,X-x)
 line([(x,y),(X-5*cos(a),Y-5*sin(a))],c,w)
 poly([(X,Y)]+[(X-14*cos(a+i),Y-14*sin(a+i)) for i in [-.51,.51]],c)
def mp(x,y):return ((x-89)*11,348-y*11)
def coast(p,f=green,e=mint):poly([mp(*v) for v in p.exterior.coords],f,e)
base=Image.new('RGB',(1280,720),navy);d=ImageDraw.Draw(base)
d.rectangle((0,0,615,593),sea)
for p in land.geoms:coast(p,'#285b60','#518781')
for x in range(11,616,110):line([(x,0),(x,593)],'#386072' if False else '#29515d',1)
for y in range(18,594,110):line([(0,y),(615,y)],'#29515d',1)
for x,y,s in [(103,20,'Indochina'),(115,26,'China'),(124,15,'Philippines'),(114,0,'Borneo'),(101,-3,'Sumatra'),(110,-8.8,'Java'),(124,-4,'Sulawesi'),(126,-11,'Timor'),(133,-18,'Australia'),(137,-5,'New Guinea'),(114,14,'South China'),(114,12,'Sea'),(96,-14,'Indian Ocean')]:
 txt(*mp(x,y),s,16,white if s not in ('Sea','Indian Ocean','South China') else gray,False,'mm',2)
d.rounded_rectangle((22,20,249,54),8,navy)
txt(136,37,'PRESENT-DAY MAP',16,mint,True)
arrow(578,75,578,40,white,2);txt(578,25,'N',15,white,True)
bor=next(p for p in land.geoms if p.contains(__import__('shapely').Point(114,0)))
scenes=[
(45,41,110,-10,102,'Australia moves north','Subduction resumed as oceanic crust\nsank beneath Sundaland, the continental\ncore of Southeast Asia.','Hall 2011'),
(41,34,114,0,81,'Borneo turns','Magnetism preserved in rocks suggests\nBorneo rotated about 35° counterclockwise\nrelative to Indochina. The timing is debated.','Advokaat et al. 2018'),
(33,25,115,14,72,'A sea opens','As the margins pulled apart, magma rose\nand cooled to form new oceanic crust.\nSpreading began in the northeast.','Li et al. 2014'),
(25,20,122,-2,54,'Collision at Sulawesi','Around 23 million years ago, a projection of\nAustralia called the Sula Spur collided with\neastern Sundaland near today’s Sulawesi.','Hall 2011'),
(20,15,115,14,72,'Spreading ends','By about 15 million years ago, the South\nChina Sea had stopped making new crust.\nThe extinct ridge remains on the seafloor.','Li et al. 2014'),
(10,0,125,-9,52,'Timor rises','Australia’s buoyant continental margin met\nthe Banda arc. Compression stacked slices\nof rock and lifted Timor above the sea.','Hall 2011  •  Timor collision shown schematically'),
(0,0,109,-10,86,'Beneath Java today','Oceanic lithosphere sinks under Java. Water\nreleased by the slab helps mantle rock melt.\nMagma rises to feed a chain of volcanoes.','USGS 2014  •  Java and vicinity')]
def clamp(x):return min(1,max(0,x))
def smooth(x):x=clamp(x);return x*x*(3-2*x)
def diag(i,t):
 global d
 im=Image.new('RGB',(580,278),sea);d=ImageDraw.Draw(im)
 if i==1:
  a=radians(35*t)
  def rot(x,y):
   x=(x-114)*13;y=(.5-y)*13; x,y=(x-y)*.7071,(x+y)*.7071
   return (270+x*cos(a)+y*sin(a),142-x*sin(a)+y*cos(a))
  poly([rot(*p) for p in bor.exterior.coords],green,mint)
  line([(270,142),(366,142)],gray)
  arrow(270,142,270+96*cos(a),142-96*sin(a))
  d.arc((140,12,400,272),-degrees(a),0,gold,4)
  txt(260,168,'Borneo',18,white,True,'mm',2)
  txt(477,121,f'{degrees(a):.0f}°',34,gold,True)
  txt(477,155,'rotation',16)
  txt(21,24,'N ↑',17,mint,True,'lm')
 elif i in (2,4):
  u=(.04+.55*t) if i==2 else .79+.21*(1-(1-clamp(t*1.33))**2)
  w=165*u;l=290-w;r=290+w
  d.rectangle((0,0,580,54),'#22495b')
  d.rectangle((0,116,580,278),'#593f44')
  for j in [-1,1]:
   def side(x,y):return 290+j*x,y
   poly([side(x,y) for x,y in [(w,126),(w+50,75),(w+85,39),(320,36),(320,177),(w+60,177),(w,147)]],green,mint)
   for k in range(ceil(w/20)):
    lo=k*20;hi=min(w,lo+20)
    poly([side(x,y) for x,y in [(lo,126),(hi,126),(hi,148),(lo,148)]],blue if k%2 else '#3989ac')
   if u<.999:arrow(290+j*25,91,290+j*(71+12*sin(t*pi*4)),91)
  if u<.999:
   poly([(261,226),(290,102),(319,226)],red)
   arrow(290,205,290,132,gold)
   txt(290,244,'Rising magma',17,white,True)
  else:txt(290,89,'Extinct ridge',17,gold,True)
  txt(290,27,'South China Sea',19,white,True)
  if w>89:txt(290,166 if u>=.999 else 56,'Oceanic crust',16,white,True,'mm',2)
  txt(18,24,'S',16,mint,True,'lm');txt(558,24,'N',16,mint,True)
 elif i==3:
  poly([(0,0),(255,0),(236,53),(276,115),(245,155),(263,205),(180,278),(0,278)],green,mint)
  txt(127,84,'Eastern',18,white,True);txt(127,108,'Sundaland',18,white,True)
  m=smooth(t*1.65);x=373-102*m;y=176-61*m
  poly([(x,y),(x+48,y-27),(x+106,y+7),(650,y-4),(660,330),(x+94,310),(x+40,y+53)],'#926b47',gold)
  txt(x+98,y+40,'Sula Spur',19,white,True)
  arrow(x+105,y+86,x+48,y+44)
  if m>.94:
   for j in range(3):
    X=x+13*j
    line([(X-12,y-32),(X+10,y),(X-10,y+41)],red,5)
  txt(550,26,'N ↑',16,mint,True)
 else:
  tim=i==5;java=i==6
  d.rectangle((0,0,580,62),'#21485b')
  d.rectangle((0,110,580,278),'#593f44')
  rise=smooth((t-.35)*1.5) if tim else 0
  poly([(0,104),(194,104),(243,123),(454,278),(387,278),(220,151),(182,134),(0,134)],'#307e9e',blue)
  poly([(207,109),(262,84),(350,71),(444,66),(580,65),(580,152),(313,152),(242,124)],green,mint)
  if tim:
   X=82+158*smooth(t*1.6)
   poly([(0,83),(X,90),(X+40,127),(0,145)],'#946d49',gold)
   for j in range(4):
    xx=190+j*21;yy=99-rise*(51-abs(2-j)*10)
    poly([(xx-25,124),(xx+5,yy),(xx+29,yy-7),(xx+17,120)],'#ac7950',gold)
   txt(231,23,'Timor' if rise>.6 else 'Collision zone',17,white,True)
   txt(447,97,'Banda arc',18,white,True)
   txt(99,176,'Australian margin',16,gold,True)
  else:
   txt(447,107,'Java' if java else 'Sundaland',20,white,True)
   txt(104,82,'Indian Ocean',17,white)
   txt(129,177,'Oceanic plate',17,blue,True)
   if java:
    poly([(349,74),(399,16),(412,16),(464,71)],'#825a49',gold)
    for j in range(4):
     yy=197-170*((t*2+j/4)%1)
     dot(405+5*sin(yy/20),yy,5,red)
    txt(489,189,'Magma',16,gold,True)
    txt(490,236,'Mantle',16,gray)
   else:txt(452,201,'Mantle',17,gray)
  for j in range(3):
   q=(j/3+t*.85)%1
   arrow(14+117*q,119,48+117*q,119)
   arrow(242+135*q,139+99*q,270+135*q,160+99*q)
  txt(17,23,'S',16,mint,True,'lm');txt(557,23,'N',16,mint,True)
 return im
def frame(i,t):
 global d
 im=base.copy();d=ImageDraw.Draw(im)
 d.rectangle((0,594,1280,720),navy)
 if i<0 or i==7:
  txt(660,86,'EARTH HISTORY    /    45 MILLION YEARS',19,mint,True,'lm')
  for j,s in enumerate(['Southeast Asia','in motion'] if i<0 else ['A moving','plate boundary']):
   txt(657,173+j*68,s,59,white,True,'lm')
  line([(661,311),(661+round(505*smooth(t*2)),311)],gold,4)
  lines=['How shifting plates opened a sea,','raised islands and built volcanoes.'] if i<0 else ['Spreading ended in the South China Sea.','Farther south, plates still converge','beneath Java and around Timor.']
  for j,s in enumerate(lines):txt(660,373+j*38,s,24,white,False,'lm')
  txt(660,548,'TECTONIC EVOLUTION   /   SOUTHEAST ASIA',18,mint,True,'lm')
  txt(40,642,'Modern coastlines locate each event. Diagrams simplify the geology and are not to scale.' if i<0 else 'Sources     Hall (2011)   •   Li et al. (2014)   •   Advokaat et al. (2018)   •   USGS (2014)',21,white,False,'lm')
  txt(40,680,'Ma = million years ago    /    The timeline skips some intervals.' if i<0 else 'Coastlines from Natural Earth     /     Selected events from the Eocene to today',18,gray,False,'lm')
  for x,y in [(110,-10),(125,-9),(115,14)]:
   dot(*mp(x,y),47+4*sin(2*pi*t),None,gold,3)
  return im
 a,b,x,y,r,title,body,src=scenes[i];age=a+(b-a)*t
 dot(*mp(x,y),r+3*sin(t*4*pi),None,gold,3)
 txt(654,44,f'0{i+1}   /   07',18,mint,True,'lm')
 txt(1237,44,f'{a} – {b} Ma' if a else 'PRESENT DAY',21,gold,True,'rm')
 txt(652,102,title,36,white,True,'lm')
 chart=diag(i,t);im.paste(chart,(655,151));d=ImageDraw.Draw(im)
 for j,s in enumerate(body.splitlines()):txt(655,470+32*j,s,23,white,False,'lm')
 txt(655,579,src,15,gray,False,'lm')
 txt(1236,579,'MAP VIEW' if i in [1,3] else 'CROSS SECTION',15,mint,True,'rm')
 line([(0,604),(1280,604)],'#33505e')
 txt(36,658,f'{age:.1f} Ma' if a else 'Today',29,gold,True,'lm')
 def tx(v):return 240+(45-v)*22
 line([(240,652),(1230,652)],'#49606c',4)
 line([(240,652),(tx(age),652)],mint,4)
 for k in range(0,46,5):
  line([(tx(k),646),(tx(k),660)],white,2)
  txt(tx(k),683,str(k) if k else 'Today',16,gray)
 dot(tx(age),652,9,gold)
 return im
if 'test' in sys.argv:
 sheet=Image.new('RGB',(1280,1800))
 for i in range(-1,8):sheet.paste(frame(i,.85).resize((640,360)),((i+1)%2*640,(i+1)//2*360))
 sheet.save('/tmp/test.jpg',quality=93)
else:
 enc=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','Southeast-Asia.mp4'],stdin=subprocess.PIPE)
 for i in range(-1,8):
  count=(7 if i in [-1,7] else 11)*24
  for k in range(count):
   im=frame(i,clamp((k-12)/(count-32)))
   if k<10 and i>-1:im=Image.blend(prev,im,k/10)
   enc.stdin.write(im.tobytes())
  prev=im
 enc.stdin.close();assert enc.wait()==0
