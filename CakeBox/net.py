from PIL import Image,ImageDraw,ImageFont,ImageCms
import math,pikepdf as p,zlib,os,pymupdf as mu
from pathlib import Path
os.chdir(Path(__file__).parent)
S=12
cream='#fff3db'; red='#922039'; gold='#bd763b'; leaf='#386452'; blush='#f4b79a'
logo=Image.open('../hanbit/logo.png').convert('RGBA')
icc='../hanbit/press.icc'
tr=ImageCms.buildTransform(ImageCms.createProfile('sRGB'),ImageCms.getOpenProfile(icc),'RGB','CMYK',renderingIntent=1,flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
def canvas(w,h,c):
 global im,d
 im=Image.new('RGB',(S*w,S*h),c);d=ImageDraw.Draw(im)
def pts(l):return [(round(x*S),round(y*S)) for x,y in l]
def line(l,c=red,t=.45):d.line(pts(l),fill=c,width=round(t*S),joint='curve')
def dot(x,y,r,c,ry=None):
 ry=ry or r;d.ellipse(pts([(x-r,y-ry),(x+r,y+ry)]),c)
def txt(x,y,s,sz,font='georgiai',c=red):
 f=ImageFont.truetype(font+'.ttf',round(sz*S));l,t,r,b=d.textbbox((0,0),s,font=f);d.text((x*S-(l+r)/2,y*S-(t+b)/2),s,font=f,fill=c)
def brand(x,y,w):
 a=logo.resize((int(w*S),round(w*S*3/8)),Image.Resampling.LANCZOS);im.paste(a,(round(x*S-a.width/2),round(y*S-a.height/2)),a)
def flower(x,y,k):
 for i in range(5):
  a=i*math.tau/5;dot(x+k*math.cos(a),y+k*math.sin(a),.78*k,blush)
 dot(x,y,k*.55,gold)
def berry(x,y,k,ang):
 def pt(a,b):return (x+k*(a*math.cos(ang)-b*math.sin(ang)),y+k*(b*math.cos(ang)+a*math.sin(ang)))
 def shape(path,c):
  out=[]
  for i in range(0,len(path)-3,3):
   for j in range(31):
    t=j/30;u=1-t;out.append(pt(*[sum(a[b]*w for a,w in zip(path[i:i+4],[u**3,3*u*u*t,3*u*t*t,t**3])) for b in (0,1)]))
  d.polygon(pts(out),fill=c)
 shape([(0,-14),(25,-20),(19,5),(4,20),(1,23),(-2,23),(-6,18),(-22,-2),(-22,-19),(0,-14)],red)
 for j,n in enumerate([5,4,5,4,3,2,1]):
  for i in range(n):
   xx=(i-(n-1)/2)*(5.5 if j<4 else 5);yy=j*4.35-8
   line([pt(xx,yy),pt(xx*.98,yy+1.6)],cream,.69*k)
 for a,b in [(-16,-17),(-11,-8),(2,-6),(13,-10),(17,-17),(4,-22)]:
  shape([(0,-14),(a*.5-3,b-3),(a*.78,b), (a,b),(a*.8,b+2),(a*.45+2,b+4),(0,-14)],leaf)
 line([pt(0,-14),pt(-1,-21),pt(-5,-25)],leaf,1.3*k)
def border(w,m,c):
 d.rounded_rectangle(pts([(m,m),(w-m,w-m)]),radius=S*8,outline=c,width=6)
def face(lid,w,h):
 if lid:
  canvas(w,w,cream)
  border(w,8,red);border(w,10,gold)
  for a in [20,w-20]:
   for b in [20,w-20]:flower(a,b,2.5)
  brand(102,30,57)
  txt(102,57,'Strawberry',21)
  txt(102,73,'& Cream',13)
  berry(92,113,1.27,-.29);berry(122,118,.85,.35)
  for x,y,k in [(63,103,2.9),(143,110,2.6),(130,140,1.9),(72,135,1.8),(138,91,1.7)]:flower(x,y,k)
  txt(102,157,'딸기 생크림 케이크',11,'HANBatangB')
  txt(102,177,'H A N B I T    B A K E R Y',4.1,'georgia')
 else:
  canvas(w,w,cream);brand(100,100,70)
 center=im
 canvas(w,h,red if lid else cream)
 if lid:
  for x in range(0,w+1,12):dot(x,0,6,cream)
  for y in (10,50):line([(0,y),(w,y)],blush,.35)
  txt(w/2,30,'H A N B I T     B A K E R Y',7,'georgia',cream)
  for x in (32,w-32):flower(x,30,2.3)
 else:
  for y in [139,142]:line([(0,y),(w,y)],red,.6 if y==139 else .3)
  brand(w/2,94,70)
  txt(w/2,119,'Strawberry & Cream',8)
  for x in [29,171]:
   berry(x,102,.49,(-.32 if x<100 else .32));flower(x-9,111,1.25);flower(x+9,92,1.4)
 return center,im
def build(name,w,h,t,lid):
 n=w+2*h+6;a=h+3;b=a+w;z=n-3
 center,side=face(lid,w,h)
 center.save(name+'-top.png');side.save(name+'-side.png')
 art=Image.new('RGB',(n*S,n*S),cream)
 art.paste(center,(a*S,a*S))
 for j,(x,y) in enumerate([(a,b),(3,a),(a,3),(b,a)]):
  panel=side.rotate(90*(j+(0 if lid else 2)),expand=True)
  # south, east, north, west
  x,y=[(a,b),(b,a),(a,3),(3,a)][j]
  art.paste(panel,(x*S,y*S))
  if j%2==0:
   for dx in [-3,w]:
    art.paste(panel.crop(((0 if dx<0 else w*S-1),0,(1 if dx<0 else w*S),h*S)).resize((3*S,h*S)),((x+dx)*S,y*S))
  else:
   for dy in [-3,w]:
    art.paste(panel.crop((0,(0 if dy<0 else w*S-1),h*S,(1 if dy<0 else w*S))).resize((h*S,3*S)),(x*S,(y+dy)*S))
 for i in range(4):
  art.paste(art.crop((0,S*3,n*S,S*3+1)).resize((n*S,S*3)),(0,0));art=art.transpose(Image.Transpose.ROTATE_90)
 cut=[(a,3),(b,3),(b,5),(b+t,10),(b+t,a-6),(b,a),(z,a),(z,b),(b,b),(b+t,b+6),(b+t,z-7),(b,z-2),(b,z),(a,z),(a,z-2),(a-t,z-7),(a-t,b+6),(a,b),(3,b),(3,a),(a,a),(a-t,a-6),(a-t,10),(a,5),(a,3)]
 folds=[[(a,y),(b,y)] for y in (a,b)]+[[(x,y),(x,v)] for x in (a,b) for y,v in [(5,a),(a,b),(b,z-2)]]
 # remove ink outside the 3 mm bleed envelope and from tab bonding areas
 mask=Image.new('L',art.size);md=ImageDraw.Draw(mask);md.polygon(pts(cut),255);md.line(pts(cut),255,6*S,joint='curve')
 for x in (a-t+2,b+4):
  for y in (13,b+9):md.rectangle(pts([(x,y),(x+t-6,y+h-19)]),0)
 art.paste('white',(0,0,n*S,n*S),Image.eval(mask,lambda v:255-v))
 raw=zlib.compress(ImageCms.applyTransform(art,tr).tobytes())
 def path(l):return ' '.join(f'{x} {n-y} '+('l' if i else 'm') for i,(x,y) in enumerate(l))+' S\n'
 knives='/Cut CS 1 SCN 0.12 w '+path(cut)+'/Crease CS 1 SCN 0.12 w '+''.join(map(path,folds))
 for mode in ['ART','DIE','PROOF']:
  doc=p.new();u=72/25.4;pg=doc.add_blank_page(page_size=(n*u,n*u));pg.TrimBox=[3*u,3*u,z*u,z*u];pg.BleedBox=pg.MediaBox
  res=pg.Resources;cmd=f'{u} 0 0 {u} 0 0 cm\n'
  if mode!='DIE':
   obj=doc.make_stream(raw);obj.update if False else None
   obj.Type=p.Name.XObject;obj.Subtype=p.Name.Image;obj.ColorSpace=p.Name.DeviceCMYK;obj.Filter=p.Name.FlateDecode;obj.BitsPerComponent=8;obj.Width=obj.Height=n*S
   res.XObject=p.Dictionary(Art=obj);cmd+=f'q {n} 0 0 {n} 0 0 cm /Art Do Q\n'
   profile=doc.make_stream(Path(icc).read_bytes());profile.N=4
   doc.Root.OutputIntents=[p.Dictionary(Type=p.Name.OutputIntent,S=p.Name.GTS_PDFX,OutputConditionIdentifier='Artifex CMYK SWOP Profile',DestOutputProfile=profile)]
  if mode!='ART':
   def spot(s,c):return [p.Name.Separation,p.Name('/'+s),p.Name.DeviceCMYK,p.Dictionary(FunctionType=2,Domain=[0,1],C0=[0]*4,C1=c,N=1)]
   res.ColorSpace=p.Dictionary(Cut=spot('CutContour',[0,1,0,0]),Crease=spot('Crease',[1,0,0,0]))
   cmd+=knives
  pg.Contents=doc.make_stream(cmd.encode());fn=name+'-'+mode+'.pdf';doc.save(fn)
  with mu.open(fn) as check:
   assert abs(check[0].rect.width/u-n)<.01
   if mode=='PROOF':check[0].get_pixmap(matrix=mu.Matrix(880/n/u,880/n/u)).save(name+'-proof.png')
  print(fn,n,'mm')
 svg=lambda l:'<polyline points="'+' '.join(f'{x},{y}' for x,y in l)+'"/>'
 Path(name+'-die.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{n}mm" height="{n}mm" viewBox="0 0 {n} {n}" fill="none" stroke-width=".12"><g id="CutContour" stroke="#ff0088">'+svg(cut)+'</g><g id="Crease" stroke="#00a4eb">'+''.join(map(svg,folds))+'</g></svg>')
build('lid',204,55,22,True)
build('base',200,150,30,False)

