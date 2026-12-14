from PIL import Image,ImageDraw,ImageFont
from math import *
import pickle,functools,subprocess,sys,imageio_ffmpeg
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
import shapefile,os
from shapely.geometry import shape,box,Point
from shapely.ops import polygonize,unary_union
b=box(84,5,108,32)
def shapes(s):
 sf=shapefile.Reader(os.path.expanduser('~/.local/share/cartopy/shapefiles/natural_earth/'+s+'.shp'))
 return [shape(r.__geo_interface__).intersection(b) for r in sf.iterShapes(bbox=b.bounds)]
shore=shapes('physical/ne_10m_coastline')
seaarea=next(p for p in polygonize(unary_union(shore+[b.boundary])) if p.contains(Point(89,14)))
land=b.difference(seaarea).simplify(.012)
def mp(x,y):return (280+(x-96)*25,318-(y-18.5)*26)
def path(coords,c,w=2):line([mp(*p) for p in coords],c,w)
base=Image.new('RGB',(558,610),sea);d=ImageDraw.Draw(base)
for p in land.geoms:poly([mp(*v) for v in p.exterior.coords],'#24535a','#5e9997')
def border(g):
 if hasattr(g,'geoms'):
  for part in g.geoms:border(part)
 elif not g.is_empty and g.geom_type=='LineString':path(g.coords,'#739594',1)
for g in shapes('cultural/ne_10m_admin_0_boundary_lines_land'):border(g)
for lat in [10,15,20,25]:
 y=mp(0,lat)[1]
 for x in range(0,558,10):line([(x,y),(x+2,y)],'#54828a',1)
 txt(8,y-12,str(lat)+'°N',13,gray,False,'lm')
fault=[(96.9,26.8),(96.1,24),(96,22),(96.3,19.2),(96.48,17.3),(96.3,15.6)]
ranges=[(94.3,26),(93.8,24),(93.6,22),(93.9,20),(94.65,18),(94.6,16.3)]
arc=[(95.6,24.5),(95.3,22.2),(95.25,20.9),(95.4,19.4)]
for x,y,s in [(90,26.8,'INDIA'),(103,26,'CHINA'),(101.7,15.6,'THAILAND'),(90,23,'Bangladesh'),(89.4,18.1,'Bay of Bengal'),(94.4,7.85,'Andaman Sea'),(99,21,'Shan Plateau'),(95.4,27.8,'MYANMAR')]:
 txt(*mp(x,y),s,17,mint if s=='MYANMAR' else white,s=='MYANMAR','mm',2)
for x,y,s in [(96.09,21.98,'Mandalay'),(96.15,16.8,'Yangon')]:
 X,Y=mp(x,y);dot(X,Y,4,white);txt(X+14,Y,s,16,white,False,'lm',2)
d.rounded_rectangle((18,16,223,51),7,navy);txt(120,34,'PRESENT-DAY MAP',16,mint,True)
arrow(522,73,522,39,white,2);txt(522,22,'N',15,white,True)
def clamp(x):return min(1,max(0,x))
def smooth(x):x=clamp(x);return x*x*(3-2*x)
scenes=[
('~95 Ma','An island arc near the equator','The West Burma Terrane is a block of crust\nnow in Myanmar. Magnetism in its rocks places\nit near the equator in a chain of volcanic islands.','Westerweel et al. 2019'),
('80–50 Ma','The arc turns clockwise','As the arc turned, oceanic crust approached\nits edge at a more oblique angle.\nMore of the motion ran along the arc.','Westerweel et al. 2019'),
('From ~50 Ma','A journey north','One reconstruction puts the block beside India\nas both moved north. The block may have\ntravelled at least 2,000 km along Asia’s edge.','Westerweel et al. 2019'),
('~35–30 Ma','A link to Asia','Rivers carried grains eroded from Asia into\nthe Central Myanmar Basin. Those grains show\nthat the two regions were connected by then.','Tectonics 2022  •  doi:10.1029/2021TC007057'),
('Around 23 Ma','The western ranges rise','As the Indian plate slid underneath, sediment\nfolded and piled up. Erosion exposed deeper\nrocks in the Indo-Burman Ranges.','Tectonics 2022  •  doi:10.1029/2021TC007057'),
('Past 4 million years','The Andaman Sea widens','South of Myanmar, faults let blocks slide past\none another and pull apart. Magma cooled into\nnew oceanic crust in the central Andaman Sea.','Kamesh Raju et al. 2004  •  Diehl et al. 2013'),
('Today','Slip on the Sagaing Fault','The west side moves north relative to the east.\nThis right-lateral motion averages about 2 cm\nper year along much of the fault.','GNSS observations  •  Journal of Asian Earth Sciences 2022')]
def diagram(i,t):
 global d
 pic=Image.new('RGB',(640,284),sea);d=ImageDraw.Draw(pic)
 u=smooth(t)
 if i<2:
  a=radians(12 if i==0 else 12+60*u)
  def rot(x,y):return (320+x*cos(a)-y*sin(a),137+x*sin(a)+y*cos(a))
  if not i:
   for x in range(0,640,14):line([(x,87),(x+7,87)],gray,2)
   txt(18,66,'Equator',17,gray,False,'lm')
   txt(320,32,'Tethys Ocean',19,white,True)
  for j in range(-3,4):
   x=j*31;y=.0018*x*x
   poly([rot(x+19*cos(v),y+12*sin(v)) for v in range(0,7)],green,mint)
   X,Y=rot(x,y);poly([(X-7,Y+5),(X,Y-7),(X+7,Y+5)],gold)
  line([rot(x,24+.0018*x*x) for x in range(-119,120)],red,3)
  for x in range(-102,103,26):
   y=24+.0018*x*x;poly([rot(x-7,y),rot(x+7,y),rot(x,y-10)],red)
  for x in [126,178,230]:
   y=236+14*cos(t*4*pi);arrow(x,y,x,y-54)
  txt(27,263,'Incoming oceanic plate',16,gold,True,'lm')
  txt(611,25,'N ↑',17,mint,True)
  if i:
   d.arc((180,1,460,275),-43,42,gold,3);arrow(439,210,424,231)
   txt(537,152,'Clockwise',17,gold,True)
  else:txt(493,131,'Island arc',17,mint,True)
 elif i==2:
  poly([(390,0),(640,0),(640,284),(410,284),(368,210),(365,81)],green,mint)
  txt(503,30,'Asia',23,white,True)
  y=212-151*u
  poly([(71,y-30),(171,y-50),(288,y-20),(198,y+102),(137,y+84)],'#906444',gold)
  txt(193,y,'India',20,white,True)
  poly([(302,y-39),(331,y-55),(351,y-5),(332,y+58),(314,y+37)],green,mint)
  arrow(326,y+24,326,y-28);arrow(136,y+30,136,y-15)
  line([(341,y),(405,y)],white)
  txt(413,y,'West Burma',17,white,True,'lm');txt(413,y+21,'Terrane',17,white,True,'lm')
  txt(32,24,'N ↑',17,mint,True)
 elif i==3:
  poly([(0,103),(64,88),(143,184),(298,196),(412,108),(487,36),(532,83),(574,41),(640,84),(640,284),(0,284)],green,mint)
  for j in range(7):
   h=clamp(t*7-j)*9
   if h:
    y=193-j*9
    poly([(118-j*7,y-9),(298+j*10,y),(306+j*10,y-h),(111-j*7,y-9-h)],gold if j%2 else '#b87951')
  for j in range(18):
   v=(t*2+j/18)%1
   dot(483-289*v,min(39+289*v*.94,180-62*t),3,gold)
  txt(490,136,'Asian uplands',18,white,True)
  txt(168,49,'Central Myanmar',19,white,True);txt(168,74,'Basin',19,white,True)
  arrow(168,91,168,121)
  txt(223,234,'Sediment layers',17,white,True)
 elif i==4:
  d.rectangle((0,132,640,284),'#563e43')
  poly([(0,132),(213,132),(555,284),(469,284),(206,164),(0,164)],'#307e9e',blue)
  poly([(215,130),(418,94),(640,98),(640,221),(437,221)],green,mint)
  for j in range(6):
   x=158+j*34+u*(47-6*j);y=125-(9+u*(52-abs(j-3)*12))
   poly([(x-26,132),(x+11,y),(x+35,y+15),(x+21,132+j*5)],'#a76e49',gold)
  for j in range(3):
   x=9+((t*2+j/3)%1)*145;arrow(x,148,x+36,148)
  arrow(293,184,368,218)
  txt(115,195,'Indian plate',18,white,True)
  txt(295,30,'Indo-Burman Ranges',19,white,True)
  txt(505,142,'Myanmar',19,white,True)
 elif i==5:
  w=6+86*t
  for j in (-1,1):
   y=142+j*w
   d.rectangle((0,min(y,142+j*145),640,max(y,142+j*145)), '#23606b')
   for k in range(ceil(w/14)):
    y1=142+j*k*14;y2=142+j*min(w,k*14+14)
    d.rectangle((0,min(y1,y2),640,max(y1,y2)),blue if k%2 else '#29789a')
   for x in [95,545]:arrow(x,142+j*21,x,142+j*(75+20*t))
  line([(0,142),(640,142)],red,5)
  txt(320,115,'Spreading ridge',19,white,True,'mm',2)
  txt(320,183,'New oceanic crust',18,white,True,'mm',2)
  txt(320,27,'Older seafloor',17,white,True)
 else:
  d.rectangle((0,0,319,284),green);d.rectangle((320,0,640,284),'#27545a')
  for j in [-1,1]:
   y=142+j*u*62
   line([(320,y),(320+j*75,y-10),(320+j*128,y+7),(320+j*183,y),(320+j*320,y+34)],'#93d9ff',9)
   x=320+j*50;arrow(x,142-j*44,x,142+j*44)
  line([(320,0),(320,284)],red,5)
  txt(128,38,'Burma block',19,white,True);txt(510,38,'Sunda plate',19,white,True)
  txt(324,253,'Sagaing Fault',19,white,True,'mm',3)
  txt(107,211,'Stream',16,white,True)
  txt(605,251,'N ↑',17,mint,True)
 if i in [3,4]:
  txt(22,23,'W',16,mint,True);txt(617,23,'E',16,mint,True)
 return pic
def frame(i,t):
 global d
 im=Image.new('RGB',(1280,720),navy);im.paste(base);d=ImageDraw.Draw(im)
 if i in [-1,7]:
  path(ranges,gold,5);path(fault,red,4)
  for x in [130,161,192]:arrow(x,429,x+22,365+10*cos(4*pi*t))
  txt(605,77,'EARTH HISTORY     /     SOUTHEAST ASIA',19,mint,True,'lm')
  for j,s in enumerate(['Myanmar','in motion'] if i==-1 else ['Oblique','convergence']):
   txt(600,178+j*76,s,68,white,True,'lm')
  line([(605,326),(605+540*smooth(t*2),326)],gold,4)
  for j,s in enumerate(['How an ancient island arc became part','of Myanmar over 95 million years.'] if i==-1 else ['India pushes northeast into Southeast Asia.','The west shortens as rocks fold and thrust.','Farther east, blocks slide past each other.']):
   txt(604,388+36*j,s,24,white,False,'lm')
  for x,s,c in [(605,'Indo-Burman Ranges',gold),(952,'Sagaing Fault',red)]:
   line([(x,549),(x+37,549)],c,5);txt(x+49,549,s,18,c,True,'lm')
  txt(36,651,'Ma means million years ago. The dates mark selected stages in an evolving landscape.' if i==-1 else 'Research    Westerweel et al. (2019)   •   Tectonics (2022)   •   Diehl et al. (2013)   •   GNSS measurements (2022)',20,white,False,'lm')
  txt(36,689,'The early reconstruction is one interpretation. Diagrams simplify shapes, distances and rates.' if i==-1 else 'Natural Earth coastlines and borders    /    Fault and range locations are approximate.',18,gray,False,'lm')
  return im
 date,title,body,src=scenes[i]
 if i==6:path(fault,red,5)
 elif i==4:path(ranges,gold,6)
 elif i==5:
  dot(*mp(94.1,10.5),51+4*sin(4*pi*t),None,gold,3)
  path([(93.1,10),(95,11)],red,4)
 else:
  x,y=mp(95.2,21.3);r=5*sin(4*pi*t)
  d.ellipse((x-34-r,y-98-r,x+34+r,y+98+r),outline=gold,width=3)
  if i<2:
   for p in arc:dot(*mp(*p),5,gold)
 txt(603,42,f'0{i+1}   /   07     MYANMAR',17,mint,True,'lm')
 txt(1239,42,date,21,gold,True,'rm')
 txt(600,98,title,35,white,True,'lm')
 im.paste(diagram(i,t),(602,141));d=ImageDraw.Draw(im)
 for j,s in enumerate(body.splitlines()):txt(603,464+33*j,s,23,white,False,'lm')
 txt(603,581,src,15,gray,False,'lm')
 txt(1241,581,'CROSS SECTION' if i in (3,4) else ('SEAFLOOR VIEW' if i==5 else 'MAP VIEW'),15,mint,True,'rm')
 line([(0,610),(1280,610)],'#386073')
 for j,s in enumerate(['Island arc','Rotation','Drift','Basin','Uplift','Spreading','Fault slip']):
  x=34+174*j
  line([(x,646),(x+162,646)],mint if j<i else '#365465',4)
  if j==i:line([(x,646),(x+162*t,646)],gold,5)
  txt(x+81,679,s,18,gold if j==i else gray,j==i)
 return im
if 'test' in sys.argv:
 sheet=Image.new('RGB',(1280,1800))
 for i in range(-1,8):sheet.paste(frame(i,.85).resize((640,360)),((i+1)%2*640,(i+1)//2*360))
 sheet.save('/tmp/mm.jpg',quality=93)
else:
 enc=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','Myanmar.mp4'],stdin=subprocess.PIPE)
 for i in range(-1,8):
  count=(7 if i in [-1,7] else 12)*24
  for k in range(count):
   im=frame(i,clamp((k-12)/(count-32)))
   if k<10 and i>-1:im=Image.blend(prev,im,k/10)
   enc.stdin.write(im.tobytes())
  prev=im
 enc.stdin.close();assert enc.wait()==0
