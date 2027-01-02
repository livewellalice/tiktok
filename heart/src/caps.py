import json
w=json.load(open('words.json'))
i=next(k for k,x in enumerate(w) if x[0]=='open'); w[i][0]='open-heart'; w.pop(i+1)
for x in w:
    if x[0]=='wires,' and x[1]>20: x[0]='wires?'
    if x[0]=='they': x[0]='They'
w[-1][0]='life.'
END={'surgery,':1.9,'heart.':6.95,'repaired,':8.75,'closed.':13.75,'crack,':16.08,'gap.':19.0,'months,':20.5,'bone.':23.0,'wires?':24.5,'life.':28.3}
txt=' '.join(x[0] for x in w); print(len(w),txt)
g=[];c=[]
for x in w:
    c.append(x)
    if x[0][-1] in ',.?' or len(c)==3 or sum(len(y[0])+1 for y in c)>17: g.append(c);c=[]
k=1
while k<len(g):
    if len(g[k])==1 and g[k-1][-1][0][-1] not in ',.?' and sum(len(y[0])+1 for y in g[k-1]+g[k])<=21: g[k-1]+=g.pop(k)
    else: k+=1
f=lambda t:f"0:{int(t//60):02d}:{t%60:05.2f}"
h=open('caps.ass').read().split('[Events]')[0]
o=h+"[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"
flat=[x for q in g for x in q]
for q in g:
    for j,x in enumerate(q):
        n=flat.index(x)+1; e=END.get(x[0]) or flat[n][1]
        t=' '.join(('{\\c&H2BD9FF&}'+y[0]+'{\\c&HFFFFFF&}') if y is x else y[0] for y in q)
        pop='{\\fscx88\\fscy88\\t(0,80,\\fscx100\\fscy100)}' if j==0 else ''
        o+=f"Dialogue: 0,{f(max(0,x[1]-.04))},{f(e-.04 if x[0] not in END else e)},C,,0,0,0,,{pop}{t}\n"
open('caps2.ass','w').write(o); print([' '.join(y[0] for y in q) for q in g])
