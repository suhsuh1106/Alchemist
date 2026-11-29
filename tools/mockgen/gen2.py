exec(open('base.py').read())
PROPS=[('온화','L'),('생장','L'),('활성','L'),('둔화','P'),('자극','P'),('응고','T'),('침전','T'),('탁기','T'),('묽음','W'),('온기','F'),('가연','F')]
LIT={'온화':.42,'응고':.12,'탁기':.20}
ACCS={'치유약':82,'경화약':28,'마비약':0,'마력 회복약':0}
REQ={'치유약':['온화'],'경화약':['온화','응고'],'마비약':['둔화','응고'],'마력 회복약':['생장']}
# positions
ys={};y=34;prev=None
for n,e in PROPS:
    if prev and prev!=e:y+=5
    ys[n]=y;y+=20;prev=e
H=308
# effects: known sorted by avg y, unknown placed in remaining slots
known=sorted(REQ,key=lambda k:sum(ys[p]+9 for p in REQ[k])/len(REQ[k]))
slots=[34+i*23 for i in range(11)]
eff=[]  # (name,y,known)
kn_y={}
for k in known:
    t=sum(ys[p]+9 for p in REQ[k])/len(REQ[k])-11
    kn_y[k]=t
# resolve overlaps for known
last=-99
for k in known:
    kn_y[k]=max(kn_y[k],last+27);last=kn_y[k]
unk_slots=[s for s in slots if all(abs(s-v)>=26 for v in kn_y.values())][:7]
PX=282;EX=570;EW=230
svg='<svg width="828" height="308" style="position:absolute;left:0;top:0;pointer-events:none">'
for k in known:
    for p in REQ[k]:
        y1=ys[p]+9;y2=kn_y[k]+11
        on=p in LIT
        svg+='<path d="M%d %d C %d %d %d %d %d %d" fill="none" stroke="%s" stroke-width="%s"%s/>'%(PX+0,y1,PX+190,y1,EX-190,y2,EX,y2,ACC if on else '#b8a67e','2.4' if on else '1.6','' if True else '')
svg+='</svg>'
nodes=''

EV={'L':.30,'P':.12,'T':.06,'W':.02,'F':0}
groups={}
for n,e in PROPS: groups.setdefault(e,[]).append(ys[n])
svg=svg[:-6]
el=''
for e,l in groups.items():
    cy=(l[0]+l[-1]+18)/2
    lit=EV[e]>=.05
    for n,pe in PROPS:
        if pe==e:
            on=lit and (n in LIT)
            svg+='<path d="M92 %.1f C 120 %.1f 122 %.1f 150 %.1f" fill="none" stroke="%s" stroke-width="%s"/>'%(cy,cy,ys[n]+9,ys[n]+9,EC[e] if on else '#d6c8a4','2.2' if on else '1.4')
    el+='<div style="position:absolute;left:18px;top:%.1fpx;width:74px;height:30px;border-radius:15px;border:2px solid %s;background:%s;display:flex;align-items:center;justify-content:center;gap:5px;font-size:14px;font-weight:700;color:%s"><i style="width:10px;height:10px;border-radius:50%%;background:%s"></i>%s<span style="font-size:11px;font-weight:400;color:%s">%s</span></div>'%(cy-15,EC[e],'#fff1d0' if lit else CARD,INK,EC[e],EN[e],MUTE,('%.2f'%EV[e])[1:] if EV[e] else '')
svg+='</svg>'

for n,e in PROPS:
    lit=n in LIT
    col=EC[e]
    nodes+='<div style="position:absolute;left:150px;top:%dpx;width:132px;height:18px;border-radius:9px;border:1.5px solid %s;background:%s;display:flex;align-items:center;gap:5px;padding:0 7px;font-size:12px;font-weight:700;color:%s"><i style="width:9px;height:9px;border-radius:50%%;background:%s"></i>%s<span style="flex:1"></span><span style="font-size:11px;font-weight:400;color:%s">%s</span></div>'%(ys[n],col,'#fff1d0' if lit else CARD,INK if lit else MUTE,col,n,MUTE,('%.2f'%LIT[n])[1:] if lit else '')
for k in known:
    a=ACCS[k];y=kn_y[k]
    tag='<span style="font-size:10.5px;background:%s;color:#fff;border-radius:8px;padding:0 6px;margin-left:4px">의뢰</span>'%ACC if k=='치유약' else ''
    nodes+='<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:22px;border-radius:11px;border:1.5px solid %s;background:%s;display:flex;align-items:center;padding:0 8px;gap:6px;overflow:hidden"><div style="position:absolute;left:0;top:0;bottom:0;width:%d%%;background:#f3d9a0;opacity:.7"></div><b style="position:relative;font-size:12.5px">%s</b>%s<span style="flex:1;position:relative"></span><b style="position:relative;font-size:12px;color:%s">%s</b></div>'%(EX,y,EW,INK,CARD,a,k,tag,'#2f7a4a' if a>50 else MUTE,('%d%%'%a) if a else '')
for s in unk_slots:
    nodes+='<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:22px;border-radius:11px;border:1.5px dashed %s;display:flex;align-items:center;justify-content:center;color:%s;font-size:12px">?</div>'%(EX,s,EW,LINE,'#b8a67e')
title='<div style="position:absolute;left:18px;top:8px;font-family:Gaegu,cursive;font-size:18px;font-weight:700">근원</div><div style="position:absolute;left:150px;top:8px;font-family:Gaegu,cursive;font-size:18px;font-weight:700">성질</div><div style="position:absolute;left:%dpx;top:8px;font-family:Gaegu,cursive;font-size:18px;font-weight:700">효과</div>'%EX
panel='<div style="position:absolute;left:8px;top:36px;width:828px;height:308px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.45);overflow:hidden">%s%s%s<div style="position:absolute;right:14px;top:8px;display:flex;gap:6px"><span style="font-size:11.5px;border:1.5px solid %s;border-radius:12px;padding:1px 9px;background:#fff1d0">지금 약액</span></div></div>'%(PAPER,LINE,svg,title,nodes+el,ACC)
open('Map1.dc.html','w').write(wrap(top()+panel,'성질-효과 지도'))
# Bench4 : bench with approach chips
def donut():
    import math
    vals=[('L',.30),('P',.12),('T',.06),('W',.02),('F',0),('D',.33),('X',.17)]
    cols={**EC,'D':'#9a948a','X':'#d4b24a'}
    r=38;C=2*math.pi*r;o=0;s='<svg viewBox="0 0 100 100" width="92" height="92"><circle cx="50" cy="50" r="38" fill="none" stroke="#eadfc2" stroke-width="16"/>'
    for k,v in vals:
        l=v/1.0*C
        if l>.01:s+='<circle cx="50" cy="50" r="38" fill="none" stroke="%s" stroke-width="16" stroke-dasharray="%.2f %.2f" stroke-dashoffset="%.2f" transform="rotate(-90 50 50)"/>'%(cols[k],l,C-l,-o)
        o+=l
    return s+'</svg>'
props=''.join('<div style="display:flex;align-items:center;gap:6px;height:17px"><b style="width:34px;font-size:12px;color:%s">%s</b><div style="flex:1;height:8px;background:#eadfc2;border-radius:4px;overflow:hidden"><i style="display:block;height:100%%;width:%d%%;background:%s"></i></div><span style="width:28px;text-align:right;font-size:11.5px">%s</span></div>'%(EC[e],n,v*100,EC[e],('%.2f'%v)[1:]) for n,e,v in [('온화','L',.42),('응고','T',.12),('탁기','T',.20)])
def chip2(n,a,hot=False):
    return '<div style="position:relative;height:24px;border-radius:12px;border:1.5px solid %s;background:%s;overflow:hidden;display:flex;align-items:center;padding:0 9px;gap:6px"><div style="position:absolute;left:0;top:0;bottom:0;width:%d%%;background:%s;opacity:.7"></div><b style="position:relative;font-size:12.5px">%s</b><span style="flex:1"></span><b style="position:relative;font-size:12px;color:%s">%s</b></div>'%(ACC if hot else INK,CARD,a,'#f3d9a0',n,'#2f7a4a' if a>50 else MUTE,('%d%%'%a) if a else '')
chips=chip2('치유약',82,True)+chip2('경화약',28)+chip2('마비약',0)+chip2('마력 회복약',0)+'<div style="height:22px;border-radius:11px;border:1.5px dashed %s;color:#b8a67e;font-size:12px;display:flex;align-items:center;justify-content:center">? ×7</div>'%LINE
inner=('<div style="width:98px;flex:none;display:flex;flex-direction:column;align-items:center;gap:2px"><b style="font-family:Gaegu,cursive;font-size:16px;align-self:flex-start">근원</b>%s<span style="display:flex;gap:3px;flex-wrap:wrap;justify-content:center">%s</span></div>'%(donut(),''.join('<i style="width:9px;height:9px;border-radius:50%%;background:%s"></i>'%c for c in [EC["L"],EC["P"],EC["T"],EC["W"],EC["F"],"#9a948a","#d4b24a"]))
 +'<div style="width:118px;flex:none;display:flex;flex-direction:column;gap:4px"><div style="display:flex;gap:4px;align-items:center"><span style="font-size:11.5px;border:1.5px solid #2f9a5a;color:#2f9a5a;border-radius:9px;padding:0 7px;font-weight:700">식물</span></div><b style="font-family:Gaegu,cursive;font-size:16px;border-bottom:1.5px solid %s">성질</b>%s</div>'%(LINE,props)
 +'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:4px"><b style="font-family:Gaegu,cursive;font-size:16px;border-bottom:1.5px solid %s">효과 접근도</b>%s</div>'%(LINE,chips))
b4=top()+left()+mid_wrap(head(tab('청엽초 잎',True)+tab('청엽초 줄기',False))+strip(2)+detail(inner))+right()+dock()
open('Bench4.dc.html','w').write(wrap(b4,'작업대 · 효과 접근도'))
