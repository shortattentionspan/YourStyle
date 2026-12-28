# parse a Pebble font resource: glyph metrics {codepoint:(w,h,left,top,advance)}
import struct,sys
def parse(b):
    ver,maxh,n=struct.unpack('<BBH',b[:4]); wild=struct.unpack('<H',b[4:6])[0]
    if ver==3: tab,cpb,hs,feat=struct.unpack('<BBBB',b[6:10])
    else: tab,cpb,hs,feat=b[6],b[7],10,0
    off4=not(feat&1); buckets=[struct.unpack('<BBH',b[hs+4*i:hs+4*i+4]) for i in range(tab)]
    base=hs+4*tab; esz=cpb+(4 if off4 else 2); total=sum(x[1] for x in buckets); gb=base+total*esz; G={}
    for h,c,o in buckets:
        for i in range(c):
            e=b[base+o+i*esz:]; cp=int.from_bytes(e[:cpb],'little'); of=int.from_bytes(e[cpb:esz],'little')
            G[cp]=struct.unpack('<BBbbb',b[gb+of:gb+of+5])
    return maxh,G
if __name__=='__main__':
    for f in sys.argv[1:]:
        d=open(f,'rb').read()
        for skip in range(0,900):
            try:
                if d[skip]==3 and d[skip+1]<80:
                    m,G=parse(d[skip:])
                    if 0x30 in G and 0x39 in G and G[0x30][1]>4: break
            except Exception: pass
        else: print(f,'?'); continue
        gap=G[0x31][4]-G[0x31][2]-G[0x31][0]+G[0x32][2]
        print(f.split('F_')[1][:-5],'line',m,'zero',G[0x30],'top/height; gap in 12:',gap,'gap 11:',G[0x31][4]-G[0x31][0])
