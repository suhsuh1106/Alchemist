src=open('gen4.py').read()
exec(src[:src.index("def slime(stage)")])
def goblin():
    s='<svg width="440" height="300" viewBox="0 0 440 300" style="position:absolute;left:0;top:0">'
    s+='<ellipse cx="220" cy="284" rx="120" ry="10" fill="rgba(0,0,0,.12)"/>'
    # legs
    s+='<path d="M190 200 L180 270 L204 270 L214 210Z M250 200 L260 270 L236 270 L226 210Z" fill="#c9d4a0" stroke="#7a8a50" stroke-width="3"/>'
    # arms
    s+='<path d="M170 108 L120 170 L136 182 L184 130Z M270 108 L320 170 L304 182 L256 130Z" fill="#c9d4a0" stroke="#7a8a50" stroke-width="3"/>'
    # torso (skin removed -> muscle layer, with open window)
    s+='<path d="M170 100 C160 150 168 200 190 214 L250 214 C272 200 280 150 270 100 C250 90 190 90 170 100Z" fill="#d98a7a" stroke="#a8503a" stroke-width="3"/>'
    for i in range(4):
        s+='<path d="M%d %d C %d %d %d %d %d %d" fill="none" stroke="#b8604f" stroke-width="2" opacity=".6"/>'%(180,112+i*24,205,104+i*24,235,104+i*24,260,112+i*24)
    # open window (장기)
    s+='<path d="M190 124 C196 112 244 112 250 124 C256 160 250 190 220 196 C190 190 184 160 190 124Z" fill="#fff5e6" stroke="#a8503a" stroke-width="3" stroke-dasharray="7 5"/>'
    # 간
    s+='<path d="M196 150 C206 138 240 140 246 156 C240 172 214 176 196 166Z" fill="#8a4a38" stroke="#5e2f22" stroke-width="2.5"/>'
    # 심장
    s+='<circle cx="226" cy="132" r="9" fill="#d9552b" stroke="#a3361a" stroke-width="2"/>'
    # 담낭 + 연결선 2개
    s+='<path d="M232 176 C 240 186 258 190 266 186" fill="none" stroke="#c9a0a0" stroke-width="3.5" stroke-linecap="round"/>'
    s+='<path d="M222 168 C 230 182 250 184 266 186" fill="none" stroke="#a8503a" stroke-width="3.5" stroke-linecap="round"/>'
    s+='<ellipse cx="276" cy="186" rx="13" ry="9" fill="#7fb36a" stroke="#4a7a3a" stroke-width="2.5"/>'
    s+='<g><circle cx="246" cy="190" r="12" fill="#fff" stroke="%s" stroke-width="2"/><text x="246" y="195" text-anchor="middle" font-size="12" fill="%s">✓</text></g>'%(GREEN,GREEN)
    s+='<g><circle cx="241" cy="170" r="14" fill="#fff1d0" stroke="%s" stroke-width="3"><animate attributeName="r" values="14;17;14" dur="1.4s" repeatCount="indefinite"/></circle><text x="241" y="175" text-anchor="middle" font-size="13">✂</text></g>'%ACC
    s+='<text x="276" y="212" text-anchor="middle" font-size="11.5" font-weight="700" fill="%s">담낭</text>'%MUTE
    # head
    s+='<path d="M180 60 L146 52 L172 78Z M260 60 L294 52 L268 78Z" fill="#c9d4a0" stroke="#7a8a50" stroke-width="3"/>'
    s+='<ellipse cx="220" cy="66" rx="48" ry="42" fill="#c9d4a0" stroke="#7a8a50" stroke-width="3"/>'
    s+='<circle cx="203" cy="58" r="5" fill="#3a3026"/><circle cx="237" cy="58" r="5" fill="#3a3026"/>'
    # teeth row
    s+='<path d="M196 84 C210 94 230 94 244 84" fill="none" stroke="#7a8a50" stroke-width="2.5"/>'
    for i in range(6):
        x=198+i*8.6
        s+='<rect x="%.1f" y="82" width="5" height="9" rx="1.5" fill="#fffaf0" stroke="#a09070" stroke-width="1.3"/>'%x
    s+='<text x="220" y="112" text-anchor="middle" font-size="11.5" font-weight="700" fill="%s">이빨</text>'%MUTE
    # skin flaps leaning
    s+='<path d="M338 190 C 372 176 400 200 392 246 C 366 254 340 240 338 190Z" fill="#b9c48a" stroke="#7a8a50" stroke-width="3"/><text x="366" y="226" text-anchor="middle" font-size="11.5" font-weight="700" fill="%s">가죽</text>'%MUTE
    s+='</svg>'
    return s
def layer_chips(cur):
    return '<div style="position:absolute;right:12px;top:8px;display:flex;gap:5px">'+''.join('<span style="font-size:11.5px;border:1.5px solid %s;border-radius:11px;padding:1px 9px;background:%s;font-weight:%s">%s%s</span>'%(ACC if n==cur else LINE,'#fff1d0' if n==cur else '#fff',700 if n==cur else 400,('✓ ' if i<ls.index(cur) else ''),n) for i,n in enumerate(ls)) +'</div>'
ls=['가죽','근육','장기']
def chk(t,state,sub=''):return check(t,state,sub)
left_p=panel(8,36,182,308,
  H('매입 의뢰')+
  '<div style="background:%s;border:1.5px solid %s;border-radius:10px;padding:8px 9px;display:flex;flex-direction:column;gap:3px"><b style="font-size:14px">고블린 이빨 ×6</b><div style="font-size:11.5px;color:%s">온전하게 · 알바비 <b style="color:%s">45</b></div></div>'%(CARD,LINE,MUTE,ACC)+
  H('기록')+chk('가죽 벗기기','done','칼')+chk('근육 열기','done','칼')+chk('?','now','')+chk('?','wait','')+chk('?','wait',''))
cen=('<div style="position:absolute;left:198px;top:36px;width:440px;height:308px;background:#efe6cf;border:2px solid %s;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.45);overflow:hidden">'%LINE
  +'<div style="position:absolute;left:12px;top:8px;font-family:Gaegu,cursive;font-size:19px;font-weight:700">고블린</div>'+layer_chips('장기')
  +'<div style="position:absolute;left:0;top:14px">'+goblin()+'</div>'
  +'<div style="position:absolute;left:12px;bottom:8px;display:flex;align-items:center;gap:6px;font-size:12px"><b>손상</b><div style="width:120px;height:9px;background:#e4d8b9;border-radius:5px;overflow:hidden"><i style="display:block;width:14%;height:100%;background:#c9741a"></i></div></div></div>')
def trow(c,n,sub,cnt,dash=False,tag=''):
    return '<div style="background:%s;border:1.5px %s %s;border-radius:10px;padding:6px 9px;display:flex;align-items:center;gap:8px"><i style="width:24px;height:24px;border-radius:7px;background:%s;border:2px %s %s"></i><div style="flex:1"><b style="font-size:12.5px">%s</b><div style="font-size:10.5px;color:%s">%s</div></div><b style="font-size:13px">%s</b></div>'%(CARD,'dashed' if dash else 'solid',LINE,c if not dash else 'transparent','dashed' if dash else 'solid',LINE if dash else 'rgba(0,0,0,.25)',n,MUTE,sub,cnt)
tray=panel(646,36,190,308,H('쟁반')+trow('#b9c48a','고블린 가죽','내 몫','×1')+trow('#d98a7a','고블린 근육','내 몫','×2')+trow('','고블린 이빨','','?',True)+trow('','고블린 담낭','','?',True)+'<div style="flex:1"></div>',gap=5)
def dock3(sel):
    t=['칼','집게','흡입관','톱']
    return '<div style="position:absolute;left:8px;top:352px;width:828px;height:30px;display:flex;gap:6px;align-items:center">'+''.join(tool(n,n==sel) for n in t)+'<span style="flex:1"></span><span style="height:30px;padding:0 14px;border-radius:15px;border:1.5px solid %s;background:#fff;font-size:12.5px;font-weight:700;display:flex;align-items:center">그만두기</span></div>'%LINE
open('Dissect3.dc.html','w').write(wrap(top()+left_p+cen+tray+dock3('칼'),'고블린 해체'))
# --- 정산(실수 변형)
def card(ic,n,sub,r,tag=''):
    return '<div style="background:%s;border:1.5px solid %s;border-radius:10px;padding:4px 11px;display:flex;align-items:center;gap:10px"><i style="width:28px;height:28px;border-radius:8px;background:%s;border:2px solid rgba(0,0,0,.25)"></i><div style="flex:1"><b style="font-size:13.5px">%s</b>%s<div style="font-size:11.5px;color:%s;margin-top:1px">%s</div></div>%s</div>'%(CARD,LINE,ic,n,tag,MUTE,sub,r)
badge=lambda t,c:'<span style="font-size:10.5px;color:#fff;background:%s;border-radius:8px;padding:0 6px;margin-left:6px">%s</span>'%(c,t)
res=('<div style="position:absolute;left:182px;top:30px;width:480px;height:326px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.6);padding:10px 18px;display:flex;flex-direction:column;gap:5px;box-sizing:border-box">'%(PAPER,ACC)
 +'<span style="font-family:Gaegu,cursive;font-size:23px;font-weight:700">해체 완료 · 고블린</span>'
 +card('#fffaf0','고블린 이빨 ×6','상태 <b style="color:%s">온전</b>'%GREEN,'<div style="text-align:right"><div style="font-size:11px;color:%s">알바비</div><b style="font-size:17px;color:%s">+45</b></div>'%(MUTE,ACC))
 +card('#d98a7a','고블린 근육 ×2','보관함으로','',badge('담즙 오염','#7a8a50'))
 +card('#b9c48a','고블린 가죽 ×1','보관함으로','')
 +card('#7fb36a','고블린 담낭','연결선을 끊지 않고 꺼냄','<b style="font-size:13px;color:%s">터짐</b>'%RED)
 +'<div style="display:flex;gap:8px;align-items:center;font-size:12px"><b>손상</b><div style="width:110px;height:9px;background:#e4d8b9;border-radius:5px;overflow:hidden"><i style="display:block;width:46%%;height:100%%;background:#c9741a"></i></div><span style="color:%s">보통</span></div>'%MUTE
 +'<div style="flex:1"></div><div style="display:flex;justify-content:flex-end;gap:8px"><span style="height:32px;padding:0 16px;border-radius:16px;border:1.5px solid %s;background:#fff;font-size:13px;font-weight:700;display:flex;align-items:center">해부도 기록</span><span style="height:32px;padding:0 20px;border-radius:16px;background:%s;color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center">다음 사체</span></div></div>'%(LINE,ACC))
open('Dissect4.dc.html','w').write(wrap(top()+left_p+cen+tray+dock3('칼')+'<div style="position:absolute;inset:0;background:rgba(10,6,3,.55)"></div>'+res,'고블린 정산'))
