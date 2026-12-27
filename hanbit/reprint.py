from pathlib import Path
import os,subprocess,functools,zlib,shutil
import pikepdf as p, pymupdf as mu
from PIL import Image,ImageCms as cms
os.chdir(Path(__file__).resolve().parent)
subprocess.run(['node','print.cjs'],check=True)
profile='press.icc'
desc=cms.getProfileDescription(profile).strip()
transform=cms.buildTransform(cms.createProfile('sRGB'),cms.getOpenProfile(profile),'RGB','CMYK',renderingIntent=1,flags=cms.Flags.BLACKPOINTCOMPENSATION)
@functools.cache
def convert(rgb):
 return [round(x/255,5) for x in cms.applyTransform(Image.new('RGB',(1,1),rgb),transform).getpixel((0,0))]
views=[]
report=[desc]
for name,w,h,count in [('flyer',216,303,1),('fold',303,216,2),('book',154,216,4)]:
 tmp=Path(name+'.tmp.pdf')
 out=name+'-CMYK.pdf'
 with p.open(tmp) as pdf:
  assert len(pdf.pages)==count
  icc=pdf.make_stream(Path(profile).read_bytes());icc.N=4
  pdf.Root.OutputIntents=[p.Dictionary(Type=p.Name.OutputIntent,S=p.Name.GTS_PDFX,OutputConditionIdentifier=desc,Info=desc,DestOutputProfile=icc)]
  for o in list(pdf.objects):
   if not isinstance(o,p.Stream) or o.get('/Subtype')!=p.Name.Image or o.ColorSpace==p.Name.DeviceGray: continue
   im=p.PdfImage(o).as_pil_image().convert('RGB')
   raw=cms.applyTransform(im,transform).tobytes()
   o.write(zlib.compress(raw),filter=p.Name.FlateDecode);o.ColorSpace=p.Name.DeviceCMYK
   if '/DecodeParms' in o:del o.DecodeParms
  for pg in pdf.pages:
   a,b=w*72/25.4,h*72/25.4;m=3*72/25.4
   x,y=map(float,list(pg.mediabox)[2:])
   ops=[]
   for args,op in p.parse_content_stream(pg):
    if str(op) in ['RG','rg']:
     args=convert(tuple(round(float(v)*255) for v in args));op=p.Operator('K' if str(op)=='RG' else 'k')
    ops.append((args,op))
   pg.Contents=pdf.make_stream(f'q {a/x:.9f} 0 0 {b/y:.9f} 0 0 cm\n'.encode()+p.unparse_content_stream(ops)+b'\nQ')
   pg.MediaBox=pg.BleedBox=pg.CropBox=[0,0,a,b];pg.TrimBox=[m,m,a-m,b-m]
   if '/Group' in pg.obj:pg.Group.CS=p.Name.DeviceCMYK
  pdf.save(out)
 tmp.unlink()
 with p.open(out) as d,mu.open(out) as doc:
  assert d.Root.OutputIntents[0].DestOutputProfile.read_bytes()[16:20]==b'CMYK'
  for i,pg in enumerate(d.pages):
   ops={str(op) for _,op in p.parse_content_stream(pg)}
   assert not ops.intersection({'rg','RG','cs','CS','sh'}) and 'k' in ops
   assert '/Form' not in [str(im.Subtype) for im in pg.Resources.get('/XObject',{}).values()]
   assert all(im.ColorSpace==p.Name.DeviceCMYK for im in pg.get_images().values())
   assert all(doc.extract_font(f[0])[3] for f in doc[i].get_fonts())
   dims=lambda box:[round(float(v)*25.4/72,2) for v in box]
   dpi=[round(im['width']*72/(im['bbox'][2]-im['bbox'][0])) for im in doc[i].get_image_info()]
   report.append(f'{name} {i+1} Media={dims(pg.MediaBox)} Trim={dims(pg.TrimBox)} mm, CMYK vector + images, fonts embedded, image ppi={dpi}')
   stem=name+str(i+1)
   pop=shutil.which('pdftoppm') or 'C:/Program Files/Calibre2/app/bin/pdftoppm.exe'
   if Path(pop).exists():subprocess.run([pop,'-f',str(i+1),'-l',str(i+1),'-singlefile','-scale-to','1350','-png',out,stem],check=True)
   else:doc[i].get_pixmap(dpi=135).save(stem+'.png')
   im=Image.open(stem+'.png').convert('RGB');im.thumbnail((570,410));views.append(im)
canvas=Image.new('RGB',(1500,850),'#483c39')
for im,(x,y) in zip(views,[(10,10),(10,430),(595,430),(305,10),(600,10),(895,10),(1190,10)]):canvas.paste(im,(x,y))
canvas.crop((0,0,1500,850)).save('preview.jpg',quality=94)
print(*report,sep='\n')
Path('check.txt').write_text('\n'.join(report),encoding='utf8')

