# (start,end,sentence) estimated voice timing; replace with real times once the voice exists
S=[(0.15,7.9,"When you have open-heart surgery, a surgeon saws your breastbone in half and spreads your ribs apart to reach the heart."),
(8.1,15.8,"Once the heart is repaired, steel wires are looped around the bone and twisted tight to pull your chest closed."),
(16.1,21.9,"Blood then clots inside the crack, and new cells build a soft bridge across the gap."),
(22.1,26.3,"Over the next few months, that bridge hardens into solid bone."),
(26.7,31.3,"But the steel wires? They usually stay inside your chest for life.")]
f=lambda t:f"0:{int(t//60):02d}:{t%60:05.2f}"
o="""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: C,Kanit ExtraBold,128,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,9,2,2,50,50,400,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
for a,b,s in S:
    w=s.split(); ch=[]; cur=[]
    for x in w:
        cur.append(x)
        if len(cur)==3 or x[-1] in ',.?': ch.append(cur); cur=[]
    if cur: ch.append(cur)
    i=1
    while i<len(ch):
        if len(ch[i])==1 and ch[i-1][-1][-1] not in ',.?': ch[i-1]+=ch.pop(i)
        else: i+=1
    n=sum(len(' '.join(c))+2 for c in ch); t=a
    for c in ch:
        d=(b-a)*(len(' '.join(c))+2)/n
        o+=f"Dialogue: 0,{f(t)},{f(t+d)},C,,0,0,0,,{{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{' '.join(c)}\n"; t+=d
open('caps.ass','w').write(o)
