exec(open('base.py').read())
RIGHT=right
GREEN='#2f7a4a';RED='#b8452e'
def top2(active):
    nav=''
    for n in ['공방','연구실','상점','농장','잠자기']:
        if n==active: st='background:%s;'%ACC
        elif n=='농장': st='border:1.5px solid #8a7b64;color:#8a7b64;'
        else: st='border:1.5px solid #f4ecd8;'
        nav+='<span style="height:26px;padding:0 11px;border-radius:13px;%sdisplay:flex;align-items:center;font-weight:700">%s</span>'%(st,n)
    return '<div style="position:absolute;left:0;top:0;width:844px;height:36px;display:flex;align-items:center;gap:7px;padding:0 10px;box-sizing:border-box;color:#f4ecd8;font-size:12px"><b style="font-family:Gaegu,cursive;font-size:19px">1일째</b>%s<span style="flex:1"></span><span>120 골드</span></div>'%nav
def pane(x,w,inner,h=340,y=40,pad='9px 11px'):
    return '<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.45);padding:%s;display:flex;flex-direction:column;gap:7px;box-sizing:border-box">%s</div>'%(x,y,w,h,PAPER,LINE,pad,inner)
ttl=lambda t:'<div style="font-family:Gaegu,cursive;font-size:20px;font-weight:700;height:24px;flex:none">%s</div>'%t
TOOLS=[('분쇄',72,None),('끓이기',90,('목','L')),('술 우림',55,None),('저온 우림',100,None),('압착',38,None),('증류',64,('화','F')),('거르기',81,None)]
def trow(n,dur,inf,sel=False):
    chip=''
    if inf:chip='<span style="font-size:10.5px;font-weight:700;color:#fff;background:%s;border-radius:8px;padding:0 6px">%s ▲</span>'%(EC[inf[1]],inf[0])
    bd='2px solid %s'%ACC if sel else '1.5px solid %s'%LINE
    return '<div style="height:34px;flex:none;display:flex;align-items:center;gap:6px;background:%s;border:%s;border-radius:9px;padding:0 8px"><b style="font-size:13px;width:58px">%s</b><div style="flex:1;height:7px;border-radius:4px;background:#e6dabb;overflow:hidden"><i style="display:block;width:%d%%;height:100%%;background:%s"></i></div>%s</div>'%('#fff1d0' if sel else CARD,bd,n,dur,'#c9741a' if dur<50 else '#5fbf7f',chip)
def tools_list(sel):
    return ttl('도구')+''.join(trow(n,d,i,n==sel) for n,d,i in TOOLS)
def exbar(k,base,bonus=0,w=210,show=True):
    col=EC[k]
    s='<div style="display:flex;align-items:center;gap:8px;height:24px"><span style="width:18px;font-weight:700;font-size:13px;color:%s">%s</span><div style="width:%dpx;height:12px;border-radius:6px;background:#e6dabb;position:relative;overflow:hidden"><i style="position:absolute;left:0;top:0;height:100%%;width:%d%%;background:%s"></i>'%(col,EN[k],w,int(base*100),col)
    if bonus:s+='<i style="position:absolute;left:%d%%;top:0;height:100%%;width:%d%%;background:repeating-linear-gradient(45deg,%s,%s 3px,#fff 3px,#fff 6px);opacity:.85"></i>'%(int(base*100),int(bonus*100),col,col)
    s+='</div><span style="font-size:12px;width:34px;color:%s">%s</span>'%(MUTE,('%.2f'%(base+bonus))[1:])
    if bonus:s+='<span style="font-size:11.5px;font-weight:700;color:%s">▲%s</span>'%(GREEN,('%.2f'%bonus)[1:])
    return s+'</div>'
def mini(t,bg='#fff',bd=LINE,c=INK,b=True):
    return '<span style="height:22px;padding:0 9px;border-radius:11px;border:1.5px solid %s;background:%s;color:%s;font-size:11.5px;%sdisplay:inline-flex;align-items:center;white-space:nowrap">%s</span>'%(bd,bg,c,'font-weight:700;' if b else '',t)
btn=lambda t,pri=True:'<span style="height:30px;padding:0 16px;border-radius:15px;%sfont-size:13px;font-weight:700;display:flex;align-items:center">%s</span>'%('background:%s;color:#fff;'%ACC if pri else 'border:1.5px solid %s;background:#fff;'%LINE,t)
# 부여액 보관
def ench(n,chips,q,sel=False):
    bd='2px solid %s'%ACC if sel else '1.5px solid %s'%LINE
    return '<div style="flex:none;background:%s;border:%s;border-radius:10px;padding:6px 9px;display:flex;flex-direction:column;gap:4px"><div style="display:flex;align-items:center"><b style="font-size:13px;flex:1">%s</b><b style="font-size:12px">×%d</b></div><div style="display:flex;gap:4px">%s</div></div>'%('#fff1d0' if sel else CARD,bd,n,q,chips)
def kc(k,t):return '<span style="font-size:10.5px;font-weight:700;color:#fff;background:%s;border-radius:8px;padding:0 6px;height:16px;display:inline-flex;align-items:center">%s</span>'%(EC[k],t)
# ---------- Tool1: 공방
mid=(ttl('끓이기 · 솥')
 +'<div style="display:flex;gap:16px;flex:1;min-height:0">'
 +'<div style="flex:1;display:flex;flex-direction:column;gap:3px"><div style="font-family:Gaegu,cursive;font-size:16px;border-bottom:1.5px solid %s;margin-bottom:2px">뽑는 몫</div>%s%s%s%s%s</div>'%(LINE,exbar('L',.90),exbar('P',.20),exbar('T',.10),exbar('W',.60),exbar('F',.0))
 +'<div style="width:170px;display:flex;flex-direction:column;gap:7px"><div style="font-family:Gaegu,cursive;font-size:16px;border-bottom:1.5px solid %s">부여</div>'%LINE
 +'<div style="height:64px;border:1.5px dashed %s;border-radius:10px;display:flex;align-items:center;justify-content:center;color:#b8a67e;font-size:22px">+</div>'%LINE
 +'<div style="font-family:Gaegu,cursive;font-size:16px;border-bottom:1.5px solid %s">내구</div><div style="height:12px;border-radius:6px;background:#e6dabb;overflow:hidden"><i style="display:block;width:90%%;height:100%%;background:#5fbf7f"></i></div><div style="font-size:12px;display:flex;justify-content:space-between"><b>90 / 100</b><span style="color:%s">쓸 때마다 −1</span></div></div>'%(LINE,MUTE)
 +'</div><div style="display:flex;justify-content:flex-end;gap:8px;flex:none">%s%s</div>'%(btn('수리',False),btn('부여')))
rpane=pane(656,180,ttl('부여액')+ench('불꽃 부여액',kc('F','화 .62'),2)+ench('봄 부여액',kc('L','목 .55'),1)+ench('서리 부여액',kc('W','수 .48'),1)+'<div style="flex:1"></div>',pad='9px')
t1=top2('공방')+pane(8,190,tools_list('끓이기'),pad='9px')+pane(204,446,mid)+rpane
open('Tool1.dc.html','w').write(wrap(t1,'공방 · 도구'))
# ---------- Tool2: 부여 미리보기 모달
mid2=(ttl('끓이기 · 솥')
 +'<div style="display:flex;gap:16px;flex:1;min-height:0"><div style="flex:1;display:flex;flex-direction:column;gap:3px"><div style="font-family:Gaegu,cursive;font-size:16px;border-bottom:1.5px solid %s;margin-bottom:2px">뽑는 몫</div>%s%s%s%s%s</div><div style="width:170px"></div></div>'%(LINE,exbar('L',.90),exbar('P',.20),exbar('T',.10),exbar('W',.60),exbar('F',.0)))
base=top2('공방')+pane(8,190,tools_list('끓이기'),pad='9px')+pane(204,446,mid2)+rpane
modal=('<div style="position:absolute;left:170px;top:50px;width:504px;height:300px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.6);padding:12px 18px;display:flex;flex-direction:column;gap:8px;box-sizing:border-box">'%(PAPER,ACC)
 +'<div style="display:flex;align-items:center"><span style="font-family:Gaegu,cursive;font-size:22px;font-weight:700;flex:1">끓이기 · 불꽃 부여</span><span style="font-size:18px">×</span></div>'
 +'<div style="display:flex;gap:18px;flex:1;min-height:0"><div style="flex:1;display:flex;flex-direction:column;gap:3px"><div style="font-family:Gaegu,cursive;font-size:16px;border-bottom:1.5px solid %s;margin-bottom:2px">뽑는 몫 변화</div>%s%s%s%s%s</div>'%(LINE,exbar('L',.90),exbar('P',.20),exbar('T',.10),exbar('W',.60),exbar('F',.0,.40))
 +'<div style="width:150px;display:flex;flex-direction:column;gap:7px"><div style="background:%s;border:1.5px solid %s;border-radius:10px;padding:7px 9px;display:flex;flex-direction:column;gap:4px"><b style="font-size:13px">불꽃 부여액</b><div>%s</div><div style="display:flex;justify-content:space-between;font-size:12px"><span style="color:%s">지속</span><b>10회</b></div></div><div style="display:flex;justify-content:space-between;font-size:12px;padding:0 4px"><span style="color:%s">소모</span><b>부여액 ×1</b></div></div></div>'%(CARD,LINE,kc('F','화 .62'),MUTE,MUTE)
 +'<div style="display:flex;justify-content:flex-end;gap:8px">%s%s</div></div>'%(btn('취소',False),btn('부여')))
t2=base+'<div style="position:absolute;inset:0;background:rgba(10,6,3,.5)"></div>'+modal
open('Tool2.dc.html','w').write(wrap(t2,'부여 미리보기'))
# ---------- Bottle1: 병 담기 선택
def opt(sel,title,sub,body):
    bd='2.5px solid %s'%ACC if sel else '1.5px solid %s'%LINE
    return '<div style="flex:1;background:%s;border:%s;border-radius:12px;padding:10px 12px;display:flex;flex-direction:column;gap:7px"><div style="display:flex;align-items:center;gap:6px"><b style="font-family:Gaegu,cursive;font-size:21px">%s</b><span style="font-size:11.5px;color:%s">%s</span></div>%s</div>'%('#fff1d0' if sel else CARD,bd,title,MUTE,sub,body)
def efrow(n,v,col='#6fb77f'):
    return '<div style="display:flex;align-items:center;gap:8px;height:22px"><b style="font-size:13px;width:84px;white-space:nowrap">%s</b><div style="flex:1;height:9px;border-radius:5px;background:#e6dabb;overflow:hidden"><i style="display:block;width:%d%%;height:100%%;background:%s"></i></div><span style="font-size:12px;width:32px;text-align:right">%d%%</span></div>'%(n,v,col,v)
pot=opt(True,'포션','판매 · 납품',efrow('치유약',50)+efrow('따뜻한 치유약',45)+efrow('마취약',28,'#d9c9a0'))
enc=opt(False,'부여액','내 도구에',
 '<div style="display:flex;gap:4px;height:22px;align-items:center">%s%s</div>'%(kc('F','온기 → 화 ▲'),kc('L','온화 → 목 ▲'))
 +'<div style="display:flex;flex-direction:column;gap:5px;font-size:12.5px"><div style="display:flex;justify-content:space-between"><span style="color:%s">지속</span><b>8회</b></div><div style="display:flex;justify-content:space-between"><span style="color:%s">붙일 수 있는 도구</span><b>끓이기 · 증류</b></div></div>'%(MUTE,MUTE))
m3=('<div style="position:absolute;left:112px;top:46px;width:620px;height:290px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.6);padding:12px 18px;display:flex;flex-direction:column;gap:9px;box-sizing:border-box">'%(PAPER,ACC)
 +'<div style="display:flex;align-items:center;gap:10px"><span style="font-family:Gaegu,cursive;font-size:22px;font-weight:700;flex:1">병 담기</span><span style="font-size:12px;color:%s">청엽초 끓임액 · 1병</span><span style="font-size:18px">×</span></div>'%MUTE
 +'<div style="display:flex;gap:12px;flex:1">%s%s</div>'%(pot,enc)
 +'<div style="display:flex;justify-content:flex-end;gap:8px">%s%s</div></div>'%(btn('취소',False),btn('병 담기')))
t3=top()+left()+mid_wrap('')+RIGHT()+dock()+'<div style="position:absolute;inset:0;background:rgba(10,6,3,.5)"></div>'+m3
open('Bottle1.dc.html','w').write(wrap(t3,'병 담기 · 포션 / 부여액'))
