import math,json
INK='#3a3026';MUTE='#6b5a44';LINE='#cdbf9f';PAPER='#f4ecd8';CARD='#fffaf0';ACC='#d98a1c'
EC={'W':'#4a9ccf','L':'#2f9a5a','F':'#d9552b','T':'#9a6b3f','P':'#7a4fa8'}
EN={'W':'수','L':'목','F':'화','T':'토','P':'금'}
ORD=['W','L','F','T','P']
def pent(vals,prev=None,size=124,second=None,empty=False):
    cx=size/2;cy=size/2+4;r=size*.33
    def pt(i,k):
        a=-math.pi/2+i*2*math.pi/5;return cx+math.cos(a)*r*k,cy+math.sin(a)*r*k
    def poly(f):return ' '.join('%.1f,%.1f'%pt(i,f(e)) for i,e in enumerate(ORD))
    g='<polygon points="%s" fill="#fffdf7" stroke="%s" stroke-width="1.2"/>'%(poly(lambda e:1),LINE)
    g+='<polygon points="%s" fill="none" stroke="#e6d9b8" stroke-width="1"/>'%poly(lambda e:.5)
    for i in range(5):
        a=pt(i,1);b=pt((i+2)%5,1)
        g+='<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#efc9bc" stroke-width=".9"/>'%(a[0],a[1],b[0],b[1])
    for i in range(5):
        a=pt(i,1);g+='<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#e6d9b8" stroke-width=".8"/>'%(cx,cy,a[0],a[1])
    if prev:g+='<polygon points="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="4 3"/>'%(poly(lambda e:min(1,prev[e])),MUTE)
    if second:g+='<polygon points="%s" fill="rgba(74,156,207,.28)" stroke="#3f7fae" stroke-width="2"/>'%poly(lambda e:min(1,second[e]))
    if vals:
        g+='<polygon points="%s" fill="rgba(217,138,28,.34)" stroke="%s" stroke-width="2.2" stroke-linejoin="round"/>'%(poly(lambda e:min(1,vals[e])),ACC)
        for i,e in enumerate(ORD):
            x,y=pt(i,min(1,vals[e]));g+='<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s" stroke="#fff" stroke-width="1.2"/>'%(x,y,EC[e])
    for i,e in enumerate(ORD):
        x,y=pt(i,1.34);g+='<text x="%.1f" y="%.1f" text-anchor="middle" font-size="12" font-weight="700" fill="%s" font-family="Gowun Dodum">%s</text>'%(x,y+4,EC[e],EN[e])
    if empty:g+='<text x="%.1f" y="%.1f" text-anchor="middle" font-size="22" fill="%s" font-family="Gaegu">?</text>'%(cx,cy+7,LINE)
    return '<svg width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>'%(size,size+6,size,size+6,g)
def chip(t,bg=ACC,c='#fff',bd=None):
    return '<span style="display:inline-flex;align-items:center;height:20px;padding:0 8px;border-radius:10px;background:%s;color:%s;font-size:11px;font-weight:700;border:1.5px solid %s;white-space:nowrap">%s</span>'%(bg,c,bd or bg,t)
def bar(label,col,val,dl=None,w=None):
    d=''
    if dl is not None:
        d='<span style="font-size:11px;font-weight:700;color:%s;min-width:34px;text-align:right">%s%.2f</span>'%('#2f7a4a' if dl>0 else '#a8503a','▲' if dl>0 else '▼',abs(dl))
    return '<div style="display:flex;align-items:center;gap:6px;height:17px"><span style="width:32px;font-size:12px;font-weight:700;color:%s">%s</span><div style="flex:1;height:8px;border-radius:4px;background:#e6dabb;overflow:hidden"><div style="width:%d%%;height:100%%;background:%s"></div></div><span style="width:30px;text-align:right;font-size:11px;color:%s">%.2f</span>%s</div>'%(col,label,int(val*100),col,MUTE,val,d)
def unk(label,col,msg):
    return '<div style="display:flex;align-items:center;gap:6px;height:22px"><span style="width:32px;font-size:12px;font-weight:700;color:%s">%s</span><div style="flex:1;height:18px;border:1.5px dashed %s;border-radius:9px;font-size:11px;color:%s;display:flex;align-items:center;padding:0 8px">%s</div></div>'%(col,label,LINE,MUTE,msg)
def pill(t,state='pri',w=None):
    if state=='pri':st='background:%s;border-color:%s;color:#fff'%(ACC,ACC)
    elif state=='done':st='background:#f1ead6;border-color:%s;color:%s'%(LINE,MUTE)
    else:st='background:#fff;border-color:%s;color:%s'%(LINE,INK)
    return '<div style="height:26px;padding:0 11px;border-radius:13px;border:1.5px solid;font-size:12px;white-space:nowrap;font-weight:700;display:flex;align-items:center;justify-content:center;%s;%s">%s</div>'%(st,('width:%dpx'%w) if w else '',t)
def sect(t,note,body):
    return '<div style="display:flex;flex-direction:column;gap:4px"><div style="display:flex;align-items:baseline;gap:6px;border-bottom:1.5px solid %s;padding-bottom:2px"><span style="font-family:Gaegu,cursive;font-size:16px;font-weight:700;white-space:nowrap">%s</span><span style="font-size:10.5px;color:%s;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">%s</span></div>%s</div>'%(LINE,t,MUTE,note,body)
def step(i,lab,state,tags,sel=False,ic=''):
    bd='2px solid %s'%ACC if sel else '1.5px solid %s'%LINE
    bg='#fff1d0' if sel else CARD
    return '<div style="width:100px;height:60px;flex:none;border:%s;background:%s;border-radius:11px;padding:6px 9px;display:flex;flex-direction:column;justify-content:space-between;%s"><div style="display:flex;align-items:center;gap:5px"><span style="font-size:11px;color:%s">%d</span><b style="font-size:14px">%s</b></div><div style="display:flex;align-items:center;gap:5px"><span style="font-size:12px;color:%s">%s</span>%s</div></div>'%(bd,bg,'box-shadow:0 2px 5px rgba(217,138,28,.35)' if sel else '',MUTE,i,lab,MUTE,state,tags)
def dots(k,d):
    f=lambda on,t:'<span style="font-size:10.5px;white-space:nowrap;font-weight:700;padding:0 5px;border-radius:7px;background:%s;color:%s;border:1px solid %s">%s</span>'%('#e4f3e8' if on else 'transparent','#2f7a4a' if on else MUTE,'#9bd1ab' if on else LINE,t)
    return f(k,'분광')+f(d,'감별')
def left():
    items=[('청엽초 잎','식물',3),('청엽초 줄기','식물',2),('가시열매','식물',2),('붉은뿌리','식물',1),('불돌','광물',2),('이끼바위','광물',2)]
    rows=''.join('<div style="height:30px;display:flex;align-items:center;gap:6px;background:%s;border:1.5px solid %s;border-radius:9px;padding:0 8px;flex:none"><b style="font-size:12.5px;flex:1">%s</b><span style="font-size:10.5px;color:%s">%s</span><b style="font-size:12px;color:%s">×%d</b></div>'%(CARD,LINE,n,MUTE,c,INK,q) for n,c,q in items)
    return '<div style="position:absolute;left:8px;top:36px;width:182px;height:308px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.45);padding:9px;display:flex;flex-direction:column;gap:5px;box-sizing:border-box"><div style="font-family:Gaegu,cursive;font-size:19px;font-weight:700;height:22px">보관함</div>%s<div style="font-size:10.5px;color:%s;line-height:1.35;margin-top:2px">눌러서 작업대에 올려요. 재료 1개가 약 1병 분량이에요.</div></div>'%(PAPER,LINE,rows,MUTE)
def right(tab='의뢰'):
    tabs='<div style="display:flex;gap:6px"><span style="padding:3px 10px;border-radius:12px;border:1.5px solid %s;background:#fff;font-size:12px">선반</span><span style="padding:3px 10px;border-radius:12px;border:1.5px solid %s;background:#fff1d0;font-size:12px;font-weight:700">의뢰</span></div>'%(LINE,ACC)
    card='<div style="background:%s;border:1.5px solid %s;border-radius:10px;padding:8px 9px;display:flex;flex-direction:column;gap:4px"><div style="display:flex;align-items:baseline;gap:6px"><b style="font-size:14px">강토</b><span style="font-size:11px;color:%s">전사</span></div><div style="font-size:11px;color:%s;line-height:1.4">첫 모험에서 다쳐 왔다. 돈이 없어 시중보다 싸게 부탁함.</div><div style="font-size:12.5px"><b>치유약</b> · 하 이상</div><div style="font-size:11px;color:%s">시중가 25 → 보수 <b style="color:%s">20</b></div><div style="display:flex;justify-content:flex-end"><div style="height:24px;padding:0 12px;border-radius:12px;background:%s;color:#fff;font-size:12px;font-weight:700;display:flex;align-items:center">납품</div></div></div>'%(CARD,LINE,MUTE,INK,MUTE,INK,ACC)
    return '<div style="position:absolute;left:656px;top:36px;width:180px;height:308px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.45);padding:9px;display:flex;flex-direction:column;gap:8px;box-sizing:border-box">%s%s<div style="font-size:11px;color:%s;line-height:1.35">병에 담은 포션은 선반에 쌓여요.</div></div>'%(PAPER,LINE,tabs,card,MUTE)
def top():
    return '<div style="position:absolute;left:0;top:0;width:844px;height:36px;display:flex;align-items:center;gap:7px;padding:0 10px;box-sizing:border-box;color:#f4ecd8;font-size:12px"><b style="font-family:Gaegu,cursive;font-size:19px">1일째</b>%s%s%s%s<span style="flex:1"></span><span>마력 8/12</span><span>120 골드</span>%s</div>'%tuple(['<span style="height:26px;padding:0 11px;border-radius:13px;border:1.5px solid #f4ecd8;display:flex;align-items:center;font-weight:700">공방</span>','<span style="height:26px;padding:0 11px;border-radius:13px;background:%s;display:flex;align-items:center;font-weight:700">연구실</span>'%ACC,'<span style="height:26px;padding:0 11px;border-radius:13px;border:1.5px solid #f4ecd8;display:flex;align-items:center;font-weight:700">상점</span>','<span style="height:26px;padding:0 11px;border-radius:13px;border:1.5px solid #8a7b64;color:#8a7b64;display:flex;align-items:center;font-weight:700">농장</span>','<span style="height:26px;padding:0 11px;border-radius:13px;border:1.5px solid #f4ecd8;display:flex;align-items:center;font-weight:700">잠자기</span>'])
def dock():
    t=lambda n,c,dis=False:'<span style="height:28px;padding:0 11px;border-radius:14px;border:1.5px solid %s;background:#fff;font-size:12px;font-weight:700;display:flex;align-items:center;gap:5px;%s"><i style="width:9px;height:9px;border-radius:50%%;background:%s;display:inline-block"></i>%s</span>'%(LINE,'opacity:.4' if dis else '',c,n)
    r=lambda n:'<span style="height:28px;padding:0 12px;border-radius:14px;border:1.5px solid %s;background:#fff;font-size:12px;font-weight:700;display:flex;align-items:center">%s</span>'%(LINE,n)
    return '<div style="position:absolute;left:8px;top:352px;width:828px;height:28px;display:flex;gap:6px;align-items:center">%s<span style="flex:1"></span>%s%s%s</div>'%(''.join([t('분쇄','#6b5a44',True),t('끓이기','#3f6aa0'),t('술 우림','#a04a9a'),t('저온 우림','#2f9a7a'),t('압착','#9a6b3f'),t('증류','#d98a1c',True),t('거르기','#6b8fa0',True)]),r('도감'),r('가마'),r('병 담기'))
def mid_wrap(inner,w=450):
    return '<div style="position:absolute;left:198px;top:36px;width:450px;height:308px;background:%s;border:2px solid %s;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.45);padding:9px 11px;display:flex;flex-direction:column;gap:7px;box-sizing:border-box">%s</div>'%(PAPER,LINE,inner)
def head(tabs_html):
    return '<div style="display:flex;align-items:center;gap:7px;height:28px;flex:none"><span style="font-family:Gaegu,cursive;font-size:20px;font-weight:700">작업대</span>%s<span style="flex:1"></span>%s%s</div>'%(tabs_html,pill('되돌리기','plain'),pill('버리기','plain'))
def tab(t,on):
    return '<span style="padding:3px 10px;border-radius:12px;border:1.5px solid %s;background:%s;font-size:12px;%s">%s</span>'%(ACC if on else LINE,'#fff1d0' if on else '#fff','font-weight:700' if on else '',t)
def wrap(body,title):
    return '''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Gaegu:wght@400;700&amp;family=Gowun+Dodum&amp;display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
body{margin:0}
button{font-family:inherit}
</style>
</helmet>
<div style="width:844px;height:390px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 50%% 40%%,#4a3624 0%%,#1e1610 100%%);font-family:'Gowun Dodum',sans-serif;color:%s">
%s
</div>
</x-dc>
</body>
</html>
'''%(title,INK,body)
RAW={'L':.70,'P':.20,'T':.07,'W':.03,'F':0}
POW={'L':.70,'P':.20,'T':.08,'W':.03,'F':0}
BOIL={'L':.38,'P':.18,'T':.11,'W':.02,'F':0}
def detail(inner):
    return '<div style="flex:1;background:%s;border:1.5px solid %s;border-radius:11px;padding:6px 10px;display:flex;gap:12px;overflow:hidden;box-sizing:border-box;min-height:0">%s</div>'%(CARD,LINE,inner)
def strip(sel):
    cards=[('원료','고체',dots(True,False)),('분쇄','가루',dots(True,False)),('끓이기','액체',dots(True,True))]
    out=''
    for i,(l,s,tg) in enumerate(cards):
        out+=step(i+1,l,s,tg,sel==i)
        if i<2:out+='<span style="color:%s;font-size:16px;align-self:center">→</span>'%MUTE
    out+='<span style="color:%s;font-size:16px;align-self:center">→</span><div style="width:54px;height:60px;border:1.5px dashed %s;border-radius:11px;font-size:11px;color:%s;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.3">다음<br>가공</div>'%(MUTE,LINE,MUTE)
    return '<div style="display:flex;align-items:stretch;gap:6px;height:60px;flex:none">%s</div>'%out
# board 1: 끓이기 선택
col_l='<div style="width:120px;flex:none;display:flex;flex-direction:column;align-items:center;gap:2px"><div style="display:flex;align-items:center;gap:6px;align-self:stretch;justify-content:space-between"><b style="font-family:Gaegu,cursive;font-size:16px">근원 모양</b></div>%s<div style="font-size:10.5px;color:%s;display:flex;gap:8px;align-items:center"><span style="width:14px;border-top:2px solid %s"></span>지금<span style="width:14px;border-top:2px dashed %s"></span>이전</div></div>'%(pent(BOIL,POW,116),MUTE,ACC,MUTE)
col_m='<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:8px">%s%s</div>'%(
 sect('카테고리','분광 ✓',bar('식물',"#3fa86a",1.0,0.0)+bar('광물','#9a6b3f',0.0)),
 sect('성질','감별 ✓',bar('온화','#2f9a5a',.63,.63)+unk('?','#6b5a44','더 있을 수 있음')))
col_r='<div style="width:122px;flex:none;display:flex;flex-direction:column;gap:7px">%s<div style="display:flex;flex-direction:column;gap:5px">%s%s</div></div>'%(
 sect('불순물','늘 보임',bar('찌꺼','#a8794a',.29,-.04)+bar('진액','#c9a14a',.21,-.02)),
 '<div style="display:flex;gap:4px">'+pill('분광 ✓','done',54)+pill('감별 ✓','done',54)+'</div>',pill('시험 병입 · 마력 1','pri'))
b1=top()+left()+mid_wrap(head(tab('청엽초 잎',True)+tab('청엽초 줄기',False))+strip(2)+detail(col_l+col_m+col_r)+'<div style="font-size:10.5px;color:%s;flex:none;white-space:nowrap">카드를 눌러 단계를 바꿔요. 점선은 이전 단계, ▲▼는 이전 대비 변화예요.</div>'%MUTE)+right()+dock()
# board 2: 원료 선택 미측정
col_l2='<div style="width:120px;flex:none;display:flex;flex-direction:column;align-items:center;gap:2px"><b style="font-family:Gaegu,cursive;font-size:16px;align-self:flex-start">근원 모양</b>%s<div style="font-size:10.5px;color:%s">분광기로 읽으면 나타나요</div></div>'%(pent(None,None,116,empty=True),MUTE)
col_m2='<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:8px">%s%s</div>'%(sect('카테고리','분광 필요',unk('?','#6b5a44','식물 · 광물 · 동물')+''),sect('성질','원료엔 없음','<div style="font-size:11px;color:%s;line-height:1.45;border:1.5px dashed %s;border-radius:9px;padding:6px 9px">도구를 거치면 성질이 생겨요.<br>끓이기, 우림 같은 가공을 해 보세요.</div>'%(MUTE,LINE)))
col_r2='<div style="width:122px;flex:none;display:flex;flex-direction:column;gap:7px">%s<div style="display:flex;flex-direction:column;gap:5px">%s%s</div></div>'%(sect('불순물','늘 보임',bar('찌꺼','#a8794a',.0)+bar('진액','#c9a14a',.0)),'<div style="display:flex;gap:4px">'+pill('분광 · 마력 1','pri',112)+'</div>',pill('감별 (성질 없음)','done'))
strip2='<div style="display:flex;align-items:stretch;gap:6px;height:60px;flex:none">%s<span style="color:%s;font-size:16px;align-self:center">→</span><div style="width:54px;height:60px;border:1.5px dashed %s;border-radius:11px;font-size:11px;color:%s;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.3">다음<br>가공</div></div>'%(step(1,'원료','고체',dots(False,False),True),MUTE,LINE,MUTE)
b2=top()+left()+mid_wrap(head(tab('청엽초 줄기',True)+tab('청엽초 잎',False))+strip2+detail(col_l2+col_m2+col_r2)+'<div style="font-size:10.5px;color:%s;flex:none">아직 아무것도 재지 않은 상태예요. 마력을 써서 하나씩 알아가요.</div>'%MUTE)+right()+dock()
# board 3: 비교
LEAF={'L':.38,'P':.18,'T':.11,'W':.02,'F':0};STEM={'L':.20,'P':.10,'T':.30,'W':.05,'F':.12}
def row(lab,col,a,b):
    d=a-b
    return '<div style="display:flex;align-items:center;gap:6px;height:18px;border-bottom:1px solid #eadfc2"><span style="width:34px;font-size:12px;font-weight:700;color:%s">%s</span><span style="width:48px;text-align:right;font-size:12px;color:%s;font-weight:700">%.2f</span><span style="width:48px;text-align:right;font-size:12px;color:#3f7fae;font-weight:700">%.2f</span><span style="flex:1;text-align:right;font-size:11px;color:%s">%s%.2f</span></div>'%(col,lab,ACC,a,b,'#2f7a4a' if d>0 else '#a8503a','▲' if d>0 else '▼',abs(d))
rows=''.join(row(EN[e],EC[e],LEAF[e],STEM[e]) for e in ['L','P','T','W','F'])
cmp_l='<div style="width:130px;flex:none;display:flex;flex-direction:column;align-items:center;gap:2px"><b style="font-family:Gaegu,cursive;font-size:16px;align-self:flex-start">겹쳐 보기</b>%s<div style="font-size:11px;display:flex;gap:10px"><span style="color:%s;font-weight:700">■ 청엽초 잎</span><span style="color:#3f7fae;font-weight:700">■ 줄기</span></div></div>'%(pent(LEAF,None,126,second=STEM),ACC)
cmp_r='<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:7px">%s<div style="display:flex;flex-direction:column"><div style="display:flex;gap:6px;font-size:11px;color:%s;height:18px;align-items:center"><span style="width:34px"></span><span style="width:48px;text-align:right;color:%s;font-weight:700">잎</span><span style="width:48px;text-align:right;color:#3f7fae;font-weight:700">줄기</span><span style="flex:1;text-align:right">차이</span></div>%s</div>%s</div>'%(
 sect('근원 비교','잎은 목↑ · 줄기는 토·화↑',''),MUTE,ACC,rows,
 '')
b3=top()+left()+mid_wrap(head(tab('청엽초 잎',True)+tab('청엽초 줄기',False))+strip(2)+detail(cmp_l+cmp_r)+'<div style="font-size:10.5px;color:%s;flex:none">비교 모드 · 같은 단계끼리 모양과 값을 나란히 봐요.</div>'%MUTE)+right()+dock()
for n,b,t in [('Bench1',b1,'작업대 · 끓이기 단계 선택'),('Bench2',b2,'작업대 · 아직 안 잰 원료'),('Bench3',b3,'작업대 · 두 재료 비교')]:
    open('/tmp/benchmock/%s.dc.html'%n,'w').write(wrap(b,t))
