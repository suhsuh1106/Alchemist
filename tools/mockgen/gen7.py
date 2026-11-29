exec(open('gen6.py').read().split('# ---------- Tool1')[0])
RIGHT=right
def efrow(n,v,col='#6fb77f'):
    return '<div style="display:flex;align-items:center;gap:8px;height:22px"><b style="font-size:13px;width:84px;white-space:nowrap">%s</b><div style="flex:1;height:9px;border-radius:5px;background:#e6dabb;overflow:hidden"><i style="display:block;width:%d%%;height:100%%;background:%s"></i></div><span style="font-size:12px;width:32px;text-align:right">%d%%</span></div>'%(n,v,col,v)
SCOL={'s':'#9a6b3f','l':'#4a9ccf','g':'#a04a9a'}
def spill(key,n,form,sel,ok=True):
    bd='2.5px solid %s'%ACC if sel else '1.5px solid %s'%LINE
    return '<div style="height:62px;flex:none;border:%s;background:%s;border-radius:11px;padding:6px 10px;display:flex;flex-direction:column;justify-content:center;gap:2px;opacity:%s"><div style="display:flex;align-items:center;gap:6px"><i style="width:10px;height:10px;border-radius:50%%;background:%s"></i><b style="font-size:15px">%s</b></div><div style="font-size:12px;color:%s">%s</div></div>'%(bd,'#fff1d0' if sel else CARD,1 if ok else .45,SCOL[key],n,MUTE,form)
def shell(sel,left_note,body,btnt,title='완성'):
    st=spill('s','고체','→ 합금',sel=='s',sel=='s')+spill('l','액체','→ 포션',sel=='l',sel=='l')+spill('g','기체','→ 부적',sel=='g',sel=='g')
    m=('<div style="position:absolute;left:92px;top:38px;width:660px;height:324px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.6);padding:12px 18px;display:flex;flex-direction:column;gap:9px;box-sizing:border-box">'%(PAPER,ACC)
     +'<div style="display:flex;align-items:center;gap:10px"><span style="font-family:Gaegu,cursive;font-size:22px;font-weight:700;flex:1">%s</span><span style="font-size:12px;color:%s">%s</span><span style="font-size:18px">×</span></div>'%(title,MUTE,left_note)
     +'<div style="display:flex;gap:14px;flex:1;min-height:0"><div style="width:130px;display:flex;flex-direction:column;gap:8px;flex:none">%s</div>'%st
     +'<div style="flex:1;background:%s;border:1.5px solid %s;border-radius:12px;padding:8px 14px;display:flex;flex-direction:column;gap:5px">%s</div></div>'%(CARD,LINE,body)
     +'<div style="display:flex;justify-content:flex-end;gap:8px">%s%s</div></div>'%(btn('취소',False),btn(btnt)))
    return top()+left()+mid_wrap('')+RIGHT()+dock()+'<div style="position:absolute;inset:0;background:rgba(10,6,3,.5)"></div>'+m
def hd(t,sub):return '<div style="display:flex;align-items:baseline;gap:8px"><b style="font-family:Gaegu,cursive;font-size:24px">%s</b><span style="font-size:12px;color:%s">%s</span></div>'%(t,MUTE,sub)
def stat(n,col,v,src):
    return '<div style="display:flex;align-items:center;gap:8px;height:24px"><b style="width:56px;font-size:13px">%s</b><div style="flex:1;height:10px;border-radius:5px;background:#e6dabb;overflow:hidden"><i style="display:block;width:%d%%;height:100%%;background:%s"></i></div><span style="width:30px;text-align:right;font-size:12px">%s</span><span style="width:46px;font-size:10.5px;color:%s">%s</span></div>'%(n,int(v*100),col,('%.2f'%v)[1:],MUTE,src)
use=lambda *t:'<div style="display:flex;gap:5px;flex-wrap:wrap">'+''.join(mini(x) for x in t)+'</div>'
lab=lambda t:'<div style="font-family:Gaegu,cursive;font-size:16px;border-bottom:1.5px solid %s;margin-top:2px">%s</div>'%(LINE,t)
# 1. 액체 -> 포션
b1=hd('포션','액체')+efrow('치유약',50)+efrow('따뜻한 치유약',45)+efrow('마취약',28,'#d9c9a0')+'<div style="flex:1"></div>'+'<div style="display:flex;align-items:center;gap:8px"><span style="font-size:12px;color:%s">품질</span><div style="width:140px;height:10px;border-radius:5px;background:#e6dabb;overflow:hidden"><i style="display:block;width:78%%;height:100%%;background:#4fbf72"></i></div><b style="font-size:13px">78%%</b><span style="flex:1"></span><span style="font-size:12px;color:%s">병 1개</span></div>'%(MUTE,MUTE)
open('Final1.dc.html','w').write(wrap(shell('l','청엽초 끓임액',b1,'병 담기'),'완성 · 포션'))
# 2. 고체 -> 합금
b2=hd('합금','고체')+stat('경도','#9a6b3f',.62,'응고')+stat('날카로움','#7a4fa8',.48,'자극')+stat('인성','#2f9a5a',.30,'온화')+'<div style="display:flex;align-items:center;gap:6px;margin-top:4px"><span style="font-size:12px;color:%s;width:24px">쓰임</span>%s%s%s</div>'%(MUTE,mini('칼날'),mini('솥 몸체'),mini('판매'))+'<div style="flex:1"></div>'+'<div style="display:flex;align-items:center;gap:8px"><span style="font-size:12px;color:%s">틀</span>%s%s%s<span style="flex:1"></span><span style="font-size:12px;color:%s">주괴 1개</span></div>'%(MUTE,mini('주괴','#fff1d0',ACC),mini('판'),mini('막대'),MUTE)
open('Final2.dc.html','w').write(wrap(shell('s','불돌 · 이끼바위 반죽',b2,'굳히기'),'완성 · 합금'))
# 3. 기체 -> 부적
b3=hd('부적','기체')+efrow('치유',64,'#a04a9a')+efrow('온기',38,'#d9552b')+'<div style="display:flex;gap:10px;align-items:center;margin-top:6px"><div style="width:52px;height:52px;border:2px dashed %s;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:11px;color:%s;text-align:center;line-height:1.3">포집<br>플라스크</div><div style="flex:1;display:flex;flex-direction:column;gap:5px;font-size:12.5px"><div style="display:flex;justify-content:space-between"><span style="color:%s">횟수</span><b>3회</b></div><div style="display:flex;justify-content:space-between"><span style="color:%s">종이</span><b>보통 부적지</b></div></div></div>'%(LINE,MUTE,MUTE,MUTE)+'<div style="flex:1"></div>'
open('Final3.dc.html','w').write(wrap(shell('g','증류 증기',b3,'봉인'),'완성 · 부적'))
