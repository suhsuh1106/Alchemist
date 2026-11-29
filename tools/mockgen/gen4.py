exec(open('base.py').read())
GREEN='#2f7a4a';RED='#b8452e'
def panel(x,y,w,h,inner,pad=9,gap=6):
    return '<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.45);padding:%dpx;display:flex;flex-direction:column;gap:%dpx;box-sizing:border-box">%s</div>'%(x,y,w,h,PAPER,LINE,pad,gap,inner)
H=lambda t:'<div style="font-family:Gaegu,cursive;font-size:19px;font-weight:700;line-height:1">%s</div>'%t
def tool(n,on=False,lock=False,ic=''):
    return '<span style="height:30px;padding:0 13px;border-radius:15px;border:%s;background:%s;font-size:12.5px;font-weight:700;display:flex;align-items:center;gap:5px;opacity:%s;color:%s">%s%s</span>'%('2px solid '+ACC if on else '1.5px solid '+LINE,'#fff1d0' if on else '#fff',.5 if lock else 1,INK,ic,n+(' 🔒' if lock else ''))
def dock2(sel):
    t=[('칼','✂'),('집게','🥢'),('흡입관','💧'),('톱','')]
    return '<div style="position:absolute;left:8px;top:352px;width:828px;height:30px;display:flex;gap:6px;align-items:center">'+''.join(tool(n,n==sel,n=='톱') for n,_ in t)+'<span style="flex:1"></span><span style="height:30px;padding:0 14px;border-radius:15px;border:1.5px solid %s;background:#fff;font-size:12.5px;font-weight:700;display:flex;align-items:center">그만두기</span></div>'%LINE
def check(t,state,sub=''):
    ic={'done':'<i style="width:15px;height:15px;border-radius:50%%;background:%s;color:#fff;font-size:10px;display:flex;align-items:center;justify-content:center;font-style:normal">✓</i>'%GREEN,'now':'<i style="width:15px;height:15px;border-radius:50%%;border:2.5px solid %s;background:#fff1d0"></i>'%ACC,'wait':'<i style="width:15px;height:15px;border-radius:50%%;border:1.5px dashed %s"></i>'%LINE}[state]
    return '<div style="display:flex;align-items:center;gap:7px;height:24px;font-size:13px;font-weight:%s;color:%s">%s%s<span style="flex:1"></span><span style="font-size:11px;font-weight:400;color:%s">%s</span></div>'%(700 if state=='now' else 400,INK if state!='wait' else MUTE,ic,t,MUTE,sub)
def slime(stage):
    # stage 1 : 진행중 (점액 제거, 막 열림, 연결선 1개 끊김)
    s='<svg width="440" height="300" viewBox="0 0 440 300" style="position:absolute;left:0;top:0">'
    s+='<ellipse cx="220" cy="268" rx="150" ry="14" fill="rgba(0,0,0,.12)"/>'
    # 점액 몸체 (남은 흔적)
    s+='<path d="M80 250 C60 170 110 70 220 62 C330 70 380 170 360 250 C330 268 110 268 80 250Z" fill="%s" stroke="#4aa388" stroke-width="3" opacity="%s"/>'%('rgba(120,200,170,.55)' if stage==0 else 'rgba(120,200,170,.16)',1)
    if stage==1:
        s+='<path d="M80 250 C60 170 110 70 220 62 C330 70 380 170 360 250 C330 268 110 268 80 250Z" fill="none" stroke="#4aa388" stroke-width="3" stroke-dasharray="8 6"/>'
    # 핵막
    s+='<circle cx="220" cy="170" r="62" fill="rgba(255,255,255,.55)" stroke="#8a6fb0" stroke-width="3" %s/>'%('stroke-dasharray="10 7"' if stage==1 else '')
    # 연결선 2개
    s+='<path d="M220 170 C 180 210 130 230 104 244" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>'%('#c9a0a0')
    s+='<path d="M220 170 C 262 208 310 226 338 242" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" %s/>'%('#a8503a','')
    # 끊긴 표시 (왼쪽 선)
    s+='<g><circle cx="152" cy="222" r="13" fill="#fff" stroke="%s" stroke-width="2"/><text x="152" y="227" text-anchor="middle" font-size="13" fill="%s">✓</text></g>'%(GREEN,GREEN)
    s+='<path d="M165 216 L 178 226" stroke="#fffaf0" stroke-width="7"/>'
    # 남은 선의 가위 지점
    s+='<g><circle cx="290" cy="216" r="15" fill="#fff1d0" stroke="%s" stroke-width="3"><animate attributeName="r" values="15;18;15" dur="1.4s" repeatCount="indefinite"/></circle><text x="290" y="221" text-anchor="middle" font-size="14">✂</text></g>'%ACC
    # 핵
    s+='<circle cx="220" cy="170" r="30" fill="#e0a437" stroke="#a8741b" stroke-width="3"/><circle cx="210" cy="160" r="9" fill="rgba(255,255,255,.55)"/>'
    s+='<text x="220" y="228" text-anchor="middle" font-size="12" fill="%s" font-weight="700">핵</text>'%MUTE
    s+='</svg>'
    return s
# ---- Dissect1
left_p=panel(8,36,182,308,
  H('매입 의뢰')+
  '<div style="background:%s;border:1.5px solid %s;border-radius:10px;padding:8px 9px;display:flex;flex-direction:column;gap:3px"><div style="display:flex;align-items:center;gap:6px"><b style="font-size:14px">슬라임 핵</b></div><div style="font-size:11.5px;color:%s">온전하게 · 알바비 <b style="color:%s">30</b></div></div>'%(CARD,LINE,MUTE,ACC)+
  H('순서')+check('점액질 빼기','done','흡입관')+check('핵막 열기','done','칼')+check('연결선 끊기','now','1 / 2')+check('핵 꺼내기','wait','집게'))
cen=('<div style="position:absolute;left:198px;top:36px;width:440px;height:308px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.45);overflow:hidden">'%('#efe6cf',LINE)
  +'<div style="position:absolute;left:12px;top:8px;font-family:Gaegu,cursive;font-size:19px;font-weight:700">슬라임</div>'
  +'<div style="position:absolute;right:12px;top:8px;display:flex;gap:6px"><span style="font-size:11.5px;border:1.5px solid %s;border-radius:11px;padding:1px 9px;background:#fff">해부도</span></div>'%LINE
  +'<div style="position:absolute;left:0;top:10px">'+slime(1)+'</div>'
  +'<div style="position:absolute;left:12px;bottom:8px;display:flex;align-items:center;gap:6px;font-size:12px"><b>손상</b><div style="width:120px;height:9px;background:#e4d8b9;border-radius:5px;overflow:hidden"><i style="display:block;width:8%;height:100%;background:#c9741a"></i></div></div></div>')
tray=panel(646,36,190,308,
  H('쟁반')+
  '<div style="background:%s;border:1.5px solid %s;border-radius:10px;padding:7px 9px;display:flex;align-items:center;gap:8px"><i style="width:26px;height:26px;border-radius:8px;background:rgba(120,200,170,.7);border:2px solid #4aa388"></i><div style="flex:1"><b style="font-size:13px">슬라임 점액질</b><div style="font-size:11px;color:%s">내 몫</div></div><b style="font-size:13px">×3</b></div>'%(CARD,LINE,MUTE)+
  '<div style="background:%s;border:1.5px dashed %s;border-radius:10px;padding:7px 9px;display:flex;align-items:center;gap:8px;color:%s"><i style="width:26px;height:26px;border-radius:50%%;border:2px dashed %s"></i><div style="flex:1;font-size:13px">슬라임 핵</div><b style="font-size:13px">?</b></div>'%(CARD,LINE,MUTE,LINE)+
  '<div style="flex:1"></div>')
open('Dissect1.dc.html','w').write(wrap(top()+left_p+cen+tray+dock2('집게'),'슬라임 해체'))
# ---- Dissect2 : 정산
res=('<div style="position:absolute;left:222px;top:50px;width:400px;height:290px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.6);padding:14px 18px;display:flex;flex-direction:column;gap:9px;box-sizing:border-box">'%(PAPER,ACC)
 +'<div style="display:flex;align-items:center"><span style="font-family:Gaegu,cursive;font-size:23px;font-weight:700">해체 완료 · 슬라임</span></div>'
 +'<div style="background:%s;border:1.5px solid %s;border-radius:10px;padding:9px 11px;display:flex;align-items:center;gap:10px"><i style="width:34px;height:34px;border-radius:50%%;background:#e0a437;border:3px solid #a8741b"></i><div style="flex:1"><b style="font-size:14px">슬라임 핵</b><div style="font-size:12px;color:%s;margin-top:2px">상태 <b style="color:%s">온전</b></div></div><div style="text-align:right"><div style="font-size:11px;color:%s">알바비</div><b style="font-size:18px;color:%s">+30</b></div></div>'%(CARD,LINE,MUTE,GREEN,MUTE,ACC)
 +'<div style="background:%s;border:1.5px solid %s;border-radius:10px;padding:9px 11px;display:flex;align-items:center;gap:10px"><i style="width:34px;height:34px;border-radius:9px;background:rgba(120,200,170,.7);border:2px solid #4aa388"></i><div style="flex:1"><b style="font-size:14px">슬라임 점액질</b><div style="font-size:12px;color:%s;margin-top:2px">보관함으로</div></div><b style="font-size:18px">×3</b></div>'%(CARD,LINE,MUTE)
 +'<div style="display:flex;gap:8px;align-items:center;font-size:12px"><b>손상</b><div style="width:110px;height:9px;background:#e4d8b9;border-radius:5px;overflow:hidden"><i style="display:block;width:8%%;height:100%%;background:#c9741a"></i></div><span style="color:%s">낮음</span></div>'%MUTE
 +'<div style="flex:1"></div><div style="display:flex;justify-content:flex-end;gap:8px"><span style="height:32px;padding:0 16px;border-radius:16px;border:1.5px solid %s;background:#fff;font-size:13px;font-weight:700;display:flex;align-items:center">해부도 기록</span><span style="height:32px;padding:0 20px;border-radius:16px;background:%s;color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center">다음 사체</span></div></div>'%(LINE,ACC))
open('Dissect2.dc.html','w').write(wrap(top()+left_p+cen+tray+dock2('집게')+'<div style="position:absolute;inset:0;background:rgba(10,6,3,.55)"></div>'+res,'해체 정산'))
