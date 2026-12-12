"""젤다식 원소×성분 규칙 자동 점검.
사용: python3 tools/check_model.py [data/model/draft.json]
- 효과마다 재료·공정 경로가 2개 이상인지
- 쓰이지 않는 성분/파생 성분/도구가 있는지
- 성분마다 관찰 단서가 있는지
"""
import json, sys, itertools
P = sys.argv[1] if len(sys.argv) > 1 else 'data/model/draft.json'
M = json.load(open(P, encoding='utf-8'))
TR, TOOLS, EFF, MAT = M['traits'], M['tools'], M['effects'], M['materials']
SCALE = 0.25  # 성분 1 = 0.25

def start(names):
    s = {}
    for n in names:
        for k, v in MAT[n].items():
            s[k] = s.get(k, 0) + v * SCALE / len(names)
    return {'state': '고체', 'c': s, 'exp': 0.4, 'used': set()}

def apply(x, tname):
    t = TOOLS[tname]
    if x['state'] not in t['in']:
        return None
    c, e = dict(x['c']), x['exp']
    used = set(x['used'])
    out = {}
    if tname == '맷돌':
        out = c; e = 1.0; used.add('금:노출')
    elif tname == '우림 솥':
        for k in ('당', '쓴맛', '독'):
            if c.get(k): out[k] = c[k] * e; used.add('수:' + k)
        out['수분'] = c.get('수분', 0) * e + 0.3
    elif tname == '압착기':
        for k in ('기름', '수분'):
            if c.get(k): out[k] = c[k] * e; used.add('토:' + k)
    elif tname == '가열':
        out = dict(c)
        if c.get('당'): out['온기'] = out.get('온기', 0) + c['당'] * .5; out['당'] = c['당'] * .5; used.add('화:당→온기')
        if c.get('기름'): out['가연'] = out.get('가연', 0) + c['기름'] * .6; out['기름'] = c['기름'] * .4; used.add('화:기름→가연')
        if c.get('섬유'): out['재'] = out.get('재', 0) + c['섬유'] * .5; used.add('화:섬유→재')
    elif tname == '증류기':
        for k in ('수분', '활성', '가연', '온기'):
            if c.get(k): out[k] = c[k] * (.5 if k != '수분' else .3); used.add('화:증류 ' + k)
        if c.get('수분'): out['증기'] = c['수분'] * .5
    elif tname == '화로':
        if c.get('수지'): out['연기'] = c['수지'] * e; used.add('화:수지→연기')
        if c.get('기름'): out['가연'] = c['기름'] * e * .6; used.add('화:기름→가연(기체)')
        if c.get('섬유'): used.add('화:섬유→재(잔여)')
    elif tname == '발효 항아리':
        out = dict(c)
        if c.get('당'): out['활성'] = out.get('활성', 0) + c['당'] * .6; out['당'] = c['당'] * .4; used.add('목:당→활성')
    return {'state': t['out'], 'c': out, 'exp': 1.0 if t['out'] != '고체' else e, 'used': used}

def effects_of(x):
    r = []
    for n, f in EFF.items():
        if x['state'] not in f['states']: continue
        if all(x['c'].get(k, 0) >= v for k, v in f['need'].items()) and all(x['c'].get(k, 0) < v for k, v in f.get('block', {}).items()):
            r.append(n)
    return r

paths = {n: [] for n in EFF}
rules_used = set()
combos = [(m,) for m in MAT] + list(itertools.combinations(MAT, 2))
for mats in combos:
    for L in (1, 2, 3):
        for seq in itertools.product(TOOLS, repeat=L):
            if len(set(seq)) < len(seq) and '가열' not in seq: continue
            x = start(mats)
            ok = True
            for t in seq:
                x = apply(x, t)
                if x is None: ok = False; break
            if not ok: continue
            rules_used |= x['used']
            for e in effects_of(x):
                paths[e].append((mats, seq))

print('# 자동 점검 결과:', P)
print('\n## 효과별 경로 수 (재료 조합 기준)')
bad = []
for e, ps in paths.items():
    matsets = sorted({' + '.join(p[0]) for p in ps})
    shortest = min(ps, key=lambda p: len(p[1]))[1] if ps else None
    flag = 'OK' if len(matsets) >= 2 else ('경로 1개' if matsets else '도달 불가')
    if flag != 'OK': bad.append(e)
    print(f'- {e}: 재료 조합 {len(matsets)}개 · 공정 경로 {len(ps)}개 · {flag}' + (f" · 예: {' → '.join(shortest)} ({matsets[0]})" if shortest else ''))
used_traits = {k for m in MAT.values() for k in m}
print('\n## 쓰이지 않는 성분:', sorted(set(TR) - used_traits) or '없음')
need_keys = {k for f in EFF.values() for k in list(f['need']) + list(f.get('block', {}))}
print('## 어떤 효과에도 안 쓰이는 성분/파생:', sorted((set(TR) | set(M['derived'])) - need_keys) or '없음')
used_tools = {t for ps in paths.values() for p in ps for t in p[1]}
print('## 효과 경로에 한 번도 안 쓰인 도구:', sorted(set(TOOLS) - used_tools) or '없음')
print('## 단서 없는 성분:', [k for k, v in TR.items() if not v.strip()] or '없음')
print('## 실행된 규칙 수:', len(rules_used))
print('\n## 판정:', '통과' if not bad else '확인 필요 → ' + ', '.join(bad))
