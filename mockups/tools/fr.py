import subprocess,re,sys
d=subprocess.run([sys.argv[2],'-d',sys.argv[1]],capture_output=True,text=True).stdout
fr={};calls={};cur=None
for l in d.split('\n'):
    m=re.match(r'[0-9a-f]+ <(.+)>:',l)
    if m: cur=m[1];fr[cur]=0;calls[cur]=set();n=0;continue
    if not cur: continue
    n+=1
    m=re.search(r'\t(?:push|stmdb)\S*\s+(?:sp!, )?\{(.*)\}',l)
    if m and n<12: fr[cur]+=4*sum((lambda a:1 if '-' not in a else int(a.split('-')[1][1:])-int(a.split('-')[0][1:])+1)(x.strip()) for x in m[1].split(','))
    m=re.search(r'\tsub(?:\.w|w)?\s+sp, (?:sp, )?#(\d+)',l)
    if m and n<25: fr[cur]+=int(m[1])
    m=re.search(r'\tb(?:l|\.w|\.n)?\s+[0-9a-f]+ <([^+>]+)>',l)
    if m and m[1]!=cur: calls[cur].add(m[1])
def deep(f,seen=()):
    b=(0,())
    for c in calls.get(f,()):
        if c in seen: continue
        x=deep(c,seen+(f,)); b=max(b,x)
    return (b[0]+fr.get(f,0),((f,fr.get(f,0)),)+b[1])
print(sorted(((v,k) for k,v in fr.items() if v>=56),reverse=True))
for r in ('dot_update_proc','hands_update_proc'): print(r,deep(r))
