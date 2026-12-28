from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/257296309176/scratchpad/'
f=lambda p,z:Image.open(S+'s_%s_%d.png'%(p,z)).convert('RGB')
T=['Normal: 7:12 and 5:42','1  Overlapping: 7:15 and 7:20','2  Pushed apart','3  Two radii','4  Merged into one','Overlapping: 7:15 and 7:35']
F=ImageFont.load_default(22)
W,H=560,560; o=Image.new('RGB',(3*W,2*H),(60,60,60)); d=ImageDraw.Draw(o)
for i,z in enumerate((1,2,3,4,5,6)):
    x,y=i%3*W,i//3*H; d.text((x+10,y+8),T[i],font=F,fill='white')
    e=f('emery',z); q=f('diorite',z)
    o.paste(e.resize((400,456),0),(x+10,y+44))
    # dial area at the lower right, enlarged, black and white watch below
    o.paste(e.crop((80,130,180,205) if z==1 else (115,130,165,205)).resize((130,98) if z==1 else (130,195),0),(x+418,y+44))
    o.paste(q.crop((60,90,130,150) if z==1 else (80,90,130,150)).resize((130,111) if z==1 else (130,156),0),(x+418,y+300))
o.save(S+'sun-close.png')
