import subprocess as sp, os
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw, ImageFont, ImageOps
F='assets/fonts/anek-malayalam-latin-800.ttf'
F6='assets/fonts/anek-malayalam-latin-600.ttf'
def tag(d,W,H,text,y=None,size=44):
  f=ImageFont.truetype(F6,size);w=d.textlength(text,font=f);h=size+28
  x=W-w-60;y=H-h-50 if y is None else y
  d.rounded_rectangle([x-24,y,x+w+24,y+h],h//2,fill=(10,40,90,210));d.text((x,y+10),text,font=f,fill='white')
def photo(src,out,title):
  im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
  im=ImageOps.fit(im,(1080,1350),Image.LANCZOS,centering=(0.5,0.5))
  im=ImageOps.autocontrast(im,cutoff=0.5);im=ImageEnhance.Color(im).enhance(1.12);im=ImageEnhance.Brightness(im).enhance(1.03)
  im=im.filter(ImageFilter.UnsharpMask(2,60,3))
  o=Image.new('RGBA',im.size);d=ImageDraw.Draw(o)
  if title:
    f=ImageFont.truetype(F,64);w=d.textlength(title,font=f)
    d.rectangle([0,0,1080,150],fill=(0,0,0,0))
    for r in range(150): d.line([(0,r),(1080,r)],fill=(0,0,0,int(140*(1-r/150))))
    d.text(((1080-w)/2,40),title,font=f,fill='white')
  tag(d,1080,1350,'Blue Shell Cruise · Alleppey')
  Image.alpha_composite(im.convert('RGBA'),o).convert('RGB').save(out,quality=93)
def card(title,sub,path):
  o=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(o)
  for r in range(330): d.line([(0,r),(1080,r)],fill=(0,0,0,int(170*(1-r/330))))
  f=ImageFont.truetype(F,70);w=d.textlength(title,font=f);d.text(((1080-w)/2,150),title,font=f,fill='white')
  if sub: f2=ImageFont.truetype(F6,42);w=d.textlength(sub,font=f2);d.text(((1080-w)/2,240),sub,font=f2,fill=(230,240,255))
  tag(d,1080,1920,'Blue Shell Cruise · Alleppey',y=1920-330)
  o.save(path)
def video(src,out,title,sub,segs=None):
  ov=out+'.png';card(title,sub,ov)
  if segs:
    parts=''.join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i,(a,b) in enumerate(segs))
    parts+=''.join(f"[v{i}][a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=1[cv][ca];"; V,A='[cv]','[ca]'
  else: parts='';V,A='[0:v]','[0:a]'
  fc=parts+f"{V}split[b][f];[b]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.08[bg];[f]scale=1080:-2,eq=contrast=1.06:saturation=1.15,unsharp=5:5:0.6[fg];[bg][fg]overlay=0:(H-h)/2[m];[m][1:v]overlay=0:0:eof_action=repeat[v];{A}loudnorm=I=-16:TP=-1.5,aresample=44100[a]"
  sp.run(['ffmpeg','-v','error','-y','-i',src,'-i',ov,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True);os.remove(ov)

# 17 Dec (owner): BlueShell official page = one real photo/video a day, no Claude needed.
# Every factory run: hand-made posts in daily/ + auto-edited posts from daily_src/ go into library/daily, queue.json grows.
import json, glob, shutil
LIB='library/daily'; os.makedirs(LIB, exist_ok=True)
for f in glob.glob('daily/*'):
  if not os.path.exists(f"{LIB}/{os.path.basename(f)}") and not f.endswith('queue.json'): shutil.copy(f, LIB)
qp=f"{LIB}/queue.json"; q=json.load(open(qp)) if os.path.exists(qp) else json.load(open('daily/queue.json'))
have={x['id'] for x in q}
for x in json.load(open('daily/queue.json')):
  if x['id'] not in have: q.append(x); have.add(x['id'])
TITLES=["Life on the backwaters","Your stay on the lake","Slow mornings, Alleppey style","Rooms with a lake view","Relax on the deck","Comfort on the water","Kerala backwaters, your way","Space for the whole family","A quiet day on Vembanad","Made for long, easy days","Clean rooms, calm water","Your floating home for a day"]
CAP=["A private houseboat on the Alleppey backwaters 🛥","Clean AC rooms, a big deck and the lake all day 🌴","Home-style Kerala food, cooked on board 🐟","Plan a calm day or night on the backwaters 🌅"]
H="\n\n#alleppey #houseboat #alleppeyhouseboat #keralatourism #backwaters"
ph=sorted(glob.glob('daily_src/photos/*.jpg')); vd=sorted(glob.glob('daily_src/videos/*.mp4'))
order=[]; vi=0
for i,p in enumerate(ph):
  order.append(('image',p))
  if i%10==9 and vi<len(vd): order.append(('video',vd[vi])); vi+=1
order+= [('video',v) for v in vd[vi:]]
for k,(t,p) in enumerate(order):
  iid='a'+os.path.splitext(os.path.basename(p))[0]
  if iid in have: continue
  out=f"{LIB}/{iid}."+('jpg' if t=='image' else 'mp4')
  try:
    if t=='image': photo(p,out,TITLES[k%len(TITLES)]); cap=CAP[k%len(CAP)]+"\n\nComment BOAT 👇 for our trip guide in DM"
    else: video(p,out,'What our guests say','Straight from the boat'); cap="Our guests, in their own words 💬\nRecorded on the boat after their trip.\n\nComment BOAT 👇 to plan yours"
  except Exception as e: print('skip',p,e); continue
  q.append(dict(id=iid,file=os.path.basename(out),type=t,caption=cap+H)); have.add(iid)
json.dump(q,open(qp,'w'),ensure_ascii=False,indent=1); print('daily queue',len(q))

# 17 Dec (owner): when new photos run out, GitHub makes fresh posts from the same photos (no Claude):
# round 2 = slow-zoom reels with music-free ambient feel, round 3 = 3-photo collages. They go after round 1 in the queue.
def zoomreel(src,out,title):
  tmp=out+'.jpg'; im=ImageOps.exif_transpose(Image.open(src)).convert('RGB'); im=ImageOps.fit(im,(1296,2304),Image.LANCZOS)
  im=ImageOps.autocontrast(im,cutoff=0.5); im=ImageEnhance.Color(im).enhance(1.12); im.save(tmp,quality=92)
  ov=out+'.png'; card(title,'Alleppey backwaters',ov)
  sp.run(['ffmpeg','-v','error','-y','-loop','1','-i',tmp,'-i',ov,'-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-filter_complex',
    "[0:v]scale=1296:2304,zoompan=z='min(zoom+0.0007,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=240:s=1080x1920:fps=30[z];[z][1:v]overlay=0:0[v]",
    '-map','[v]','-map','2:a','-t','8','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',out],check=True)
  os.remove(tmp); os.remove(ov)
def collage(srcs,out,title):
  W,H=1080,1350; c=Image.new('RGB',(W,H),'white'); g=8
  boxes=[(0,0,W,H//2-g//2),(0,H//2+g//2,W//2-g//2,H),(W//2+g//2,H//2+g//2,W,H)]
  for p,(a,b,x2,y2) in zip(srcs,boxes):
    im=ImageOps.fit(ImageOps.exif_transpose(Image.open(p)).convert('RGB'),(x2-a,y2-b),Image.LANCZOS); im=ImageEnhance.Color(ImageOps.autocontrast(im,cutoff=0.5)).enhance(1.1); c.paste(im,(a,b))
  tmp=out+'.src.jpg'; c.save(tmp,quality=95)
  im=Image.open(tmp).convert('RGBA'); o=Image.new('RGBA',im.size); d=ImageDraw.Draw(o)
  for r in range(150): d.line([(0,r),(W,r)],fill=(0,0,0,int(140*(1-r/150))))
  f=ImageFont.truetype(F,64); w=d.textlength(title,font=f); d.text(((W-w)/2,40),title,font=f,fill='white'); tag(d,W,H,'Blue Shell Cruise · Alleppey')
  Image.alpha_composite(im,o).convert('RGB').save(out,quality=93); os.remove(tmp)
R2=["Take a slow look around","A day on the water","Feel the backwaters","Your calm escape","Breathe, you're on the lake"]
R3=["Rooms, deck and the lake","All in one houseboat","Everything you need on board","Pick your backwater stay"]
extra=[]
for k,p in enumerate(ph): extra.append(('zoom','z'+os.path.splitext(os.path.basename(p))[0],[p]))
for k in range(0,len(ph)-2,3): extra.append(('col','c%03d'%(k//3+1),ph[k:k+3]))
# interleave so reels and collages alternate
zs=[e for e in extra if e[0]=='zoom']; cs=[e for e in extra if e[0]=='col']; mix=[]
while zs or cs:
  if zs: mix.append(zs.pop(0))
  if cs: mix.append(cs.pop(0))
for k,(kind,iid,srcs) in enumerate(mix):
  if iid in have: continue
  out=f"{LIB}/{iid}."+('mp4' if kind=='zoom' else 'jpg')
  try:
    if kind=='zoom': zoomreel(srcs[0],out,R2[k%len(R2)]); t='video'
    else: collage(srcs,out,R3[k%len(R3)]); t='image'
  except Exception as e: print('skip',iid,e); continue
  q.append(dict(id=iid,file=os.path.basename(out),type=t,caption=CAP[k%len(CAP)]+"\n\nComment BOAT 👇 for our trip guide in DM"+H)); have.add(iid)
json.dump(q,open(qp,'w'),ensure_ascii=False,indent=1); print('daily queue after round 2/3',len(q))
