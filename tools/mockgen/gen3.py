import math
exec(open('base.py').read())
ORD=['W','L','F','T','P']
SH={'W':'L','L':'F','F':'T','T':'P','P':'W'};KE={'P':'L','L':'T','T':'W','W':'F','F':'P'}
A={'L':.30,'P':.12,'T':.06,'W':.02,'F':0};B={'L':.08,'P':.04,'T':.22,'W':.03,'F':.10}
ROWS=['L','P','T','W','F']
# ---- Cauldron1
GREEN='#2f7a4a';RED='#b8452e'
X0,X1=186,418;rowy={e:96+i*34 for i,e in enumerate(ROWS)}
svg='<svg width="604" height="310" style="position:absolute;left:0;top:0;pointer-events:none">'
pairs=[]
for a in ROWS:
    for b in ROWS:
        if a==b or A[a]<.05 or B[b]<.05:continue
        if SH[a]==b or SH[b]==a: pairs.append((a,b,'+'))
        elif KE[a]==b or KE[b]==a: pairs.append((a,b,'-'))
for a,b,sg in pairs:
    y1=rowy[a]+13;y2=rowy[b]+13
    col=GREEN if sg=='+' else RED
    svg+='<path d="M%d %d C %d %d %d %d %d %d" fill="none" stroke="%s" stroke-width="2.4" %s/>'%(X0,y1,X0+90,y1,X1-90,y2,X1,y2,col,'' if sg=='+' else 'stroke-dasharray="6 4"')
svg+='</svg>'
def pillrow(e,v,x,dim):
    return '<div style="position:absolute;left:%dpx;top:%dpx;width:96px;height:26px;border-radius:13px;border:2px solid %s;background:%s;display:flex;align-items:center;gap:5px;padding:0 9px;font-size:13px;font-weight:700;opacity:%s"><i style="width:10px;height:10px;border-radius:50%%;background:%s"></i>%s<span style="flex:1"></span><span style="font-size:11.5px;font-weight:400;color:%s">%s</span></div>'%(x,rowy[e],EC[e],'#fff1d0' if v>=.05 else CARD,.45 if dim else 1,EC[e],EN[e],MUTE,('%.2f'%v)[1:])
nodes=''.join(pillrow(e,A[e],X0-96,A[e]<.05) for e in ROWS)+''.join(pillrow(e,B[e],X1,B[e]<.05) for e in ROWS)
chipc=lambda t,on:'<span style="height:26px;padding:0 12px;border-radius:13px;border:1.5px solid %s;background:%s;font-size:12.5px;font-weight:700;display:flex;align-items:center;gap:4px">%s%s</span>'%(ACC if on else LINE,'#fff1d0' if on else '#fff','✓ ' if on else '',t)
modal=('<div style="position:absolute;left:120px;top:38px;width:604px;height:310px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.6)">'%(PAPER,ACC)
 +svg
 +'<div style="position:absolute;left:18px;top:10px;font-family:Gaegu,cursive;font-size:21px;font-weight:700">가마 · 약액 섞기</div><div style="position:absolute;right:16px;top:10px;font-size:18px">×</div>'
 +'<div style="position:absolute;left:18px;top:42px;display:flex;gap:6px">%s%s%s</div>'%(chipc('청엽초 잎 · 가득',True),chipc('청엽초 줄기 · 가득',True),'<span style="height:26px;padding:0 14px;border-radius:13px;border:1.5px dashed %s;color:#b8a67e;font-size:13px;display:flex;align-items:center">+</span>'%LINE)
 +'<div style="position:absolute;left:%dpx;top:78px;width:96px;text-align:center;font-size:11.5px;color:%s">청엽초 잎</div><div style="position:absolute;left:%dpx;top:78px;width:96px;text-align:center;font-size:11.5px;color:%s">청엽초 줄기</div>'%(X0-96,MUTE,X1,MUTE)
 +nodes
 +'<div style="position:absolute;left:20px;bottom:14px;display:flex;gap:14px;font-size:11.5px;color:%s;align-items:center"><span style="display:flex;gap:5px;align-items:center"><i style="width:22px;border-top:2.4px solid %s"></i>상생</span><span style="display:flex;gap:5px;align-items:center"><i style="width:22px;border-top:2.4px dashed %s"></i>상극</span></div>'%(MUTE,GREEN,RED)
 +'<div style="position:absolute;left:20px;right:20px;bottom:44px;height:0"></div>'
 +'<div style="position:absolute;right:18px;bottom:12px;height:32px;padding:0 22px;border-radius:16px;background:%s;color:#fff;font-size:14px;font-weight:700;display:flex;align-items:center">섞기</div>'%ACC
 +'</div>')
under=top()+left()+mid_wrap('')+right()+dock()
board='<div style="position:absolute;inset:0;background:rgba(10,6,3,.5)"></div>'
open('Cauldron1.dc.html','w').write(wrap(under+board+modal,'가마 · 관계선'))
# ---- Dex2 : 도감 가마 규칙 페이지
cx,cy,R=105,138,86
pos={e:(cx+R*math.cos(math.radians(-90+72*i)),cy+R*math.sin(math.radians(-90+72*i))) for i,e in enumerate(ORD)}
psvg='<svg width="230" height="280" viewBox="0 0 230 280" style="position:absolute;left:30px;top:56px">'
# KE star dashed (inner)
for a,b in KE.items():
    x1,y1=pos[a];x2,y2=pos[b];psvg+='<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.8" stroke-dasharray="5 4"/>'%(x1,y1,x2,y2,RED)
# SH outer arrows
for a,b in SH.items():
    x1,y1=pos[a];x2,y2=pos[b];dx,dy=x2-x1,y2-y1;L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
    sx,sy=x1+ux*18,y1+uy*18;ex,ey=x2-ux*18,y2-uy*18
    psvg+='<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/><polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>'%(sx,sy,ex,ey,GREEN,ex,ey,ex-ux*9-uy*5,ey-uy*9+ux*5,ex-ux*9+uy*5,ey-uy*9-ux*5,GREEN)
for e,(x,y) in pos.items():
    psvg+='<circle cx="%.1f" cy="%.1f" r="17" fill="#fffaf0" stroke="%s" stroke-width="2.5"/><text x="%.1f" y="%.1f" text-anchor="middle" font-size="14" font-weight="700" fill="%s">%s</text>'%(x,y,EC[e],x,y+5,EC[e],EN[e])
psvg+='</svg>'
def pg(l,inner):return '<div style="width:390px;height:350px;box-sizing:border-box;padding:16px 18px 12px 20px;position:relative;background:linear-gradient(90deg,%s 0%%,%s 90%%,#e3d6b5 100%%);border-radius:%s">%s</div>'%(PAPER,PAPER,'7px 0 0 7px' if l else '0 7px 7px 0',inner)
tt=lambda t:'<div style="display:flex;align-items:center;gap:8px;height:32px"><span style="font-size:11px;font-weight:700;color:#fff;background:#3f6aa0;border-radius:9px;padding:1px 8px">도구</span><span style="font-family:Gaegu,cursive;font-size:25px;font-weight:700">%s</span></div>'%t
left_pg=pg(True,tt('가마')+psvg+'<div style="position:absolute;left:250px;top:84px;font-size:12.5px;line-height:1.9"><div style="display:flex;align-items:center;gap:6px"><i style="width:22px;border-top:3px solid %s"></i><b style="color:%s">상생</b></div><div style="color:%s;margin-left:28px">성질이 커져요</div><div style="display:flex;align-items:center;gap:6px;margin-top:8px"><i style="width:22px;border-top:3px dashed %s"></i><b style="color:%s">상극</b></div><div style="color:%s;margin-left:28px">성질이 줄어요</div></div>'%(GREEN,GREEN,MUTE,RED,RED,MUTE))
def rec(a,b,res):
    return '<div style="background:%s;border:1.5px solid %s;border-radius:9px;padding:6px 10px;display:flex;flex-direction:column;gap:3px"><div style="font-size:12.5px;font-weight:700">%s <span style="color:%s">+</span> %s</div><div style="font-size:12px;display:flex;gap:10px">%s</div></div>'%(CARD,LINE,a,MUTE,b,res)
up=lambda n:'<span style="color:%s">%s ▲</span>'%(GREEN,n);dn=lambda n:'<span style="color:%s">%s ▼</span>'%(RED,n)
empty='<div style="height:44px;border:1.5px dashed %s;border-radius:9px;color:#b8a67e;font-size:12px;display:flex;align-items:center;justify-content:center">?</div>'%LINE
right_pg=pg(False,'<div style="display:flex;align-items:center;height:32px"><span style="font-family:Gaegu,cursive;font-size:22px;font-weight:700">내 섞기 기록</span><span style="flex:1"></span><span style="font-size:11px;color:%s">3 / ?</span></div>'%MUTE+'<div style="display:flex;flex-direction:column;gap:6px">'+rec('청엽초 잎','청엽초 줄기',up('온기')+up('응고')+dn('온화'))+rec('청엽초 잎','불돌',up('온기')+up('가연')+dn('둔화'))+rec('가시열매','붉은뿌리',up('자극')+dn('생장'))+empty+'</div>')
tabs=''.join('<div style="width:%dpx;height:54px;border-radius:0 9px 9px 0;background:%s;color:#fff;font-size:12px;font-weight:700;writing-mode:vertical-rl;letter-spacing:2px;display:flex;align-items:center;justify-content:center;opacity:%s">%s</div>'%(36 if on else 30,c,1 if on else .85,t) for t,c,on in [('물품','#3f7a5a',False),('도구','#3f6aa0',True),('효과','#a8503a',False),('지도','#7a4fa8',False)])
dex='<div style="position:absolute;left:14px;top:27px;width:780px;height:350px;display:flex;border-radius:8px;box-shadow:0 8px 24px rgba(0,0,0,.6),0 0 0 3px #5a3f28">%s%s</div><div style="position:absolute;left:794px;top:44px;display:flex;flex-direction:column;gap:6px">%s</div>'%(left_pg,right_pg,tabs)
open('Dex2.dc.html','w').write(wrap(dex,'도감 · 가마'))
