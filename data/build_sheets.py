import json,csv
EL=['L','P','T','W','F'];EN={'L':'목','P':'금','T':'토','W':'수','F':'화'}
MATS=[('청엽초 잎','식물',False,{'L':.7,'P':.2,'T':.07,'W':.03,'F':0},.5,.25,5),
('청엽초 줄기','식물',False,{'L':.03,'P':.1,'T':.02,'W':0,'F':0},1,.5,2),
('가시열매','식물',True,{'L':1,'P':.04,'T':.45,'W':.1,'F':0},.25,.15,8),
('붉은뿌리','식물',True,{'L':.1,'P':.55,'T':.15,'W':.05,'F':0},.3,.2,10),
('불돌','광물',True,{'L':.02,'P':.08,'T':.3,'W':0,'F':.6},.6,.05,12),
('이끼바위','광물(식물 .4)',True,{'L':.3,'P':.05,'T':.4,'W':.05,'F':.15},.5,.1,9)]
mat=[['재료','분류','목','금','토','수','화','근원 합','앙금','진액','가격','단단함']]
for i,(n,c,h,v,D,X,p) in enumerate(MATS):
    r=i+2;mat.append([n,c]+[v[k] for k in EL]+[f'=SUM(C{r}:G{r})',D,X,p,'단단함' if h else '무름'])
ATT=[('온화','L'),('생장','L'),('활성','L'),('둔화','P'),('자극','P'),('응고','T'),('침전','T'),('묽음','W'),('온기','F'),('가연','F'),('탁기','T')]
TOOLS=[('분쇄','crush','고체','가루','',0.02,1,{},''),
('끓이기','boil','고체·가루','액체','가열',0.05,1,{'L':{'온화':.9},'P':{'둔화':.2},'W':{'묽음':.6}},'광물: 토→응고 +.3'),
('술 우림','alc','고체·가루','액체','가열',0.06,1,{'L':{'온화':.5},'P':{'둔화':1},'T':{'응고':.3},'F':{'온기':.9}},'광물: 토→응고 +.3'),
('저온 우림','cold','고체·가루','액체','',0.03,1,{'L':{'생장':.5,'온화':.3},'W':{'생장':.4}},''),
('압착','press','고체·가루','액체','',0.07,1,{'T':{'응고':.7,'침전':.3}},''),
('증류','dist','액체','액체','가열',0.08,.5,{'L':{'활성':.5},'P':{'자극':.35},'F':{'가연':.7}},'광물: 토→가연 +.2 · 온화 30%→활성 ×1.2 · 둔화 20%→자극 ×1.2 · 온기 30%→가연 ×1.2 · 수·묽음 증발 · 전체 ×1.5 농축'),
('거르기','filter','액체','액체','',0,.95,{},'앙금 ×0.2')]
tag={'crush':'','boil':'추출액','alc':'추출액','cold':'추출액','press':'즙','dist':'농축액','filter':''}
tool=[['도구','입력','출력','가열','탁기 +','부피 ×','흔적 태그','특수']]
for n,i,a,b,h,tk,vf,W,sp in TOOLS: tool.append([n,a,b,h or '-',tk,vf,tag[i] or '-',sp or '-'])
# matrix 성질 x 도구
ex=[['성질','근원']+[t[0] for t in TOOLS]]
for an,ak in ATT:
    row=[an,EN[ak]]
    for n,i,a,b,h,tk,vf,W,sp in TOOLS:
        parts=[f'{EN[k]} {W[k][an]:.2f}'.replace('0.','.') for k in EL if k in W and an in W[k]]
        if an=='탁기' and tk: parts.append(f'+{tk:.2f}'.replace('0.','.'))
        row.append(' · '.join(parts) if parts else None)
    ex.append(row)
EFF=[('치유약',['온화'],{'둔화':.25},'온화 주 · 활성 보조 · 둔화 방해'),('마취약',['둔화'],{},'둔화 주 · 온화 보조'),('독약',['자극'],{},'자극 주'),('경화약',['온화','응고'],{},'온화 + 응고'),('따뜻한 치유약',['온화','온기'],{'둔화':.8},'온화 + 온기 · 둔화 방해'),('장기 회복약',['생장','응고'],{},'생장 + 응고'),('강화약',['활성','온기'],{},'활성 + 온기'),('화상독',['자극','가연'],{},'자극 + 가연'),('화염약',['가연'],{},'가연 주'),('마비약',['둔화','응고'],{},'둔화 + 응고'),('마력 회복약',['생장'],{},'생장 주')]
eff=[['효과','필요 성질 1','필요 성질 2','방해 성질','방해 강도','규칙']]
for n,req,bad,r in EFF:
    b=list(bad.items());eff.append([n,req[0],req[1] if len(req)>1 else None,b[0][0] if b else None,b[0][1] if b else None,r])
pm=[['성질','근원']+[e[0] for e in EFF]+['쓰이는 효과 수']]
cells_need=[];cells_bad=[]
cols='CDEFGHIJKLM'
for ri,(an,ak) in enumerate(ATT):
    r=ri+2;row=[an,EN[ak]]
    for ci,(n,req,bad,_) in enumerate(EFF):
        if an in req:row.append('필요');cells_need.append(f'{cols[ci]}{r}')
        elif an in bad:row.append('방해');cells_bad.append(f'{cols[ci]}{r}')
        else:row.append(None)
    row.append(f'=COUNTIF(C{r}:M{r},"필요")');pm.append(row)
json.dump({'mat':mat,'tool':tool,'ex':ex,'eff':eff,'pm':pm,'need':cells_need,'bad':cells_bad},open('/tmp/sheets.json','w'),ensure_ascii=False)
for nm,t in [('materials',mat),('tools',tool),('extraction',ex),('effects',eff),('property_effect',pm)]:
    with open(f'{nm}.csv','w',newline='') as f:csv.writer(f).writerows(t)
print(json.dumps(ex,ensure_ascii=False)[:900]);print(cells_need,cells_bad)
