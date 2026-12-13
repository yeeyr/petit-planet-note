import html, re, collections
E = html.escape
COLORS = {"하얀":"#ffffff","노란":"#f2cc00","푸른":"#1a86a8","파란":"#1f4fd1","분홍":"#ec5f9e","제비꽃":"#7b3fb5","보라":"#7b2fbf","주황":"#f07c00","빨간":"#d81e1e","붉은":"#d81e1e","초록":"#2a9a2a",
 "샛노란":"#ffd400","보랏빛 노을":"#9a6fb0","검은 벨벳":"#111111","연분홍":"#ffb3c7","푸른 여름":"#9acd32","제비꽃빛":"#8a2be2","크림 노랑":"#f3e3a0","오렌지":"#ff8c1a",
 "밀크 피치":"#f7c4a5","로즈 티":"#9b4a3a","붉은 노을빛":"#ff5e3a","참새빛":"#ffe14d","고운 보랏빛":"#b48ed8","연푸른":"#8cc8f0","진분홍":"#e0287a","별빛":"#6f78d8",
 "진홍빛":"#c8102e","연노랑":"#f4e88a","고운 밤빛":"#7a4a2a","안개 벨벳":"#6e6a8a","별무리":"#4a5ad0","불타는 금빛":"#e39b00","옥빛 금색":"#b2ad3a","샴페인":"#f0dcae",
 "진홍색":"#c8102e","노을빛 분홍":"#ff8484","고운 노을빛":"#ff9a63","블루화이트":"#cfe2ff","요람빛":"#d8c7ef","연한 하늘색":"#a8d8f5","서리빛":"#d6eef6","나팔꽃빛":"#6a4fd0",
 "연보라":"#c3a3e6","연한 파랑":"#7aaee8"}
def _lum(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    r,g,b=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return .2126*r+.7152*g+.0722*b
def cspan(t):
    h=COLORS[t]; L=_lum(h)
    fg="#000" if (L+0.05)/0.05 >= 1.05/(L+0.05) else "#fff"
    bd=";outline:1px solid #bbb" if L>0.85 else ""
    return f'<span class="c" style="background:{h};color:{fg}{bd}">{E(t)}</span>'
_TOK=sorted(COLORS,key=len,reverse=True)
_RX=re.compile("(?<![^ ·(])("+"|".join(map(re.escape,_TOK))+")(?=[ ·만])")
def colorize(t):
    out=[];i=0
    for m in _RX.finditer(t):
        out.append(E(t[i:m.start()])); out.append(cspan(m.group(1))); i=m.end()
    out.append(E(t[i:])); return "".join(out)
# zone, island, hidden(*), puzzle(◆), materials/crops/trees, flowers, creatures, single-source flag
ZONES = [
 ("헤샤 H83", "헤샤 시작 구역. 대부분 섬에 자두·사과나무.", [
  ("잿빛 광산섬","","","자갈 석영 철광석 유금석","하얀·노란·푸른 초롱꽃","곤충12"),
  ("대나무 밤섬","","","대나무(한정) 진달래 덤불","","민물10 곤충12"),
  ("마늘밭 섬","","","마늘(한정) 특이한/풍성한 마늘","하얀·노란·푸른 초롱꽃","민물9"),
  ("모닥불 밤섬","","","","제비꽃 분홍·파란 제비꽃","바다12"),
  ("호심도","","","","파란 미니 달리아","민물9"),
  ("해변 섬","","","","노란·주황·파란 미니 달리아","곤충12"),
  ("가을바람 섬","","","은행나무(한정) 치자나무 덤불","","곤충12"),
  ("쌍여울섬","","","","노란·주황·파란 미니 달리아","해안9"),
  ("정원의 섬","*","◆","치자나무 덤불 진달래 덤불","","곤충12"),
  ("물레방아섬","*","","","하얀·노란·푸른 초롱꽃","민물+바다19"),
  ("오두막섬","*","","","제비꽃 분홍·파란 제비꽃","곤충12"),
  ("암초섬","*","","","제비꽃 분홍·파란 제비꽃","해안10"),
 ]),
 ("타파 T31", "타파 시작 구역(헤샤 지도에선 잠김). 대부분 섬에 망고·아보카도나무.", [
  ("광산 계곡 섬","","","석영 철광석 유금석","하얀·노란·보라 채송화","곤충10"),
  ("야안도","","","용혈수(한정)","하얀·노란·보라 채송화","곤충12 민물10"),
  ("과수원섬","","","용과(한정) 특이한/풍성한 용과 사막 장미 덤불","","곤충10 민물10"),
  ("항구 해안 섬","","","","파란·보라·하얀 아가판서스","바다10"),
  ("울타리섬","","","극락조화 덤불","","곤충10"),
  ("높은폭포섬","","","","주황·노란·빨간 칸나","민물10"),
  ("가시손바닥 섬","","","선인장(한정)","주황·노란·빨간 칸나","곤충10 민물10"),
  ("작은 항아리 섬","","","","하얀·노란·보라 채송화","민물10 바다11"),
  ("야시장 섬","*","","","주황·노란·빨간 칸나","해안10"),
  ("푸른 동굴 섬","*","","","파란·보라·하얀 아가판서스","해안11"),
  ("밤벌레 섬","*","","","파란·보라·하얀 아가판서스","곤충12"),
  ("항아리의 섬","*","◆","","주황 칸나 · 보라 채송화 · 파란·하얀 아가판서스","민물10"),
 ]),
 ("헤샤 H84 눈맞이†", "H83 별의 문으로 이동. 12/11 개방, 눈맞이 시즌.", [
  ("눈광산 섬","","","석영 철광석 유금석 남천 덤불","제비꽃 분홍·파란 제비꽃","곤충18"),
  ("눈베리 섬","","","블루베리(한정) 특이한/풍성한 블루베리 남천 덤불","하얀·붉은·주황 얼음꽃","물고기16 곤충18"),
  ("눈샘섬","","","영객송(한정)","하얀·푸른·노란 초롱꽃","물고기16 곤충18"),
  ("길의 섬","","","","하얀·붉은·주황 얼음꽃","물고기17"),
  ("전원섬","","","남천 덤불","하얀·푸른·노란 초롱꽃","곤충18"),
  ("소호도","","","","노란·주황·파란 미니 달리아","물고기16"),
  ("송천도","","","영객송(한정)","하얀·붉은·주황 얼음꽃","물고기16 곤충18"),
  ("해변섬","","","남천 덤불","하얀·붉은·주황 얼음꽃","해안"),
  ("눈파도 섬","*","","남천 덤불","하얀·붉은·주황 얼음꽃","물고기34"),
  ("눈의 산장 섬","*","◆","남천 덤불","노란 미니 달리아","물고기16 곤충18"),
  ("설원 섬","*","","남천 덤불","하얀·붉은·주황 얼음꽃","곤충18"),
  ("랍스터 섬","*","","","제비꽃 분홍·파란 제비꽃","해안"),
 ]),
]
# breeding: species label, base-source override, pairs (a,b,result,final?,note)
BREED = [
 ("백합","헤샤 상점",[("노란","하얀","샛노란",0),("푸른","푸른","보랏빛 노을",0),("보랏빛 노을","보랏빛 노을","검은 벨벳",1)]),
 ("데이지","헤샤 상점",[("노란","하얀","연분홍",0),("파란","파란","푸른 여름",0),("연분홍","푸른 여름","제비꽃빛",1)]),
 ("월계화(장미)","헤샤 상점",[("분홍","푸른","보랏빛 노을",0),("푸른","푸른","크림 노랑",0),("보랏빛 노을","보랏빛 노을","검은 벨벳",1)]),
 ("해바라기","타파 상점",[("노란","붉은","오렌지",0),("초록","초록","크림 노랑",0),("오렌지","크림 노랑","연분홍",1)]),
 ("제왕화(킹프로테아)","타파 상점",[("보라","하얀","밀크 피치",0),("붉은","붉은","로즈 티",0),("로즈 티","로즈 티","붉은 노을빛",1)]),
 ("아마릴리스","타파 상점",[("붉은","하얀","밀크 피치",1),("주황","주황","참새빛",0,"주황+하얀이라는 표도 있음"),("참새빛","참새빛","푸른 여름",1)]),
 ("미니 달리아†",None,[("노란","주황","연분홍",0),("노란","파란","크림 노랑",0),("연분홍","연분홍","고운 보랏빛",1),("크림 노랑","연분홍","밀크 피치",1)]),
 ("초롱꽃(풍령초)†",None,[("하얀","하얀","연분홍",0),("노란","푸른","연푸른",0),("노란","연분홍","진분홍",0),("연푸른","진분홍","별빛",1)]),
 ("제비꽃(스톡)†",None,[("제비꽃","분홍","진홍빛",0),("파란","분홍","연노랑",0),("제비꽃","진홍빛","고운 밤빛",0),("고운 밤빛","고운 밤빛","안개 벨벳",1),("연노랑","고운 밤빛","별무리",1)]),
 ("칸나†",None,[("노란","노란","불타는 금빛",0),("빨간","주황","밀크 피치",0),("불타는 금빛","불타는 금빛","옥빛 금색",0),("옥빛 금색","밀크 피치","샴페인",1)]),
 ("채송화†",None,[("보라","하얀","진홍색",0),("보라","노란","오렌지",0),("하얀","진홍색","밀크 피치",0),("밀크 피치","밀크 피치","노을빛 분홍",1),("노란","밀크 피치","고운 노을빛",1)]),
 ("아가판서스†",None,[("파란","하얀","블루화이트",0),("보라","하얀","밀크 피치",0),("하얀","블루화이트","요람빛",1),("보라","밀크 피치","검은 벨벳",1)]),
 ("얼음꽃(복수초)†",None,[("주황","하얀","크림 노랑",0),("붉은","하얀","밀크 피치",0),("하얀","크림 노랑","연한 하늘색",0),("하얀","연한 하늘색","서리빛",1)]),
 ("페튜니아†","얻는 곳 미확인",[("하얀","붉은","나팔꽃빛",0),("보라","보라","연보라",0),("나팔꽃빛","연보라","연한 파랑",1)]),
]
KEY = {"초롱꽃":"초롱꽃(풍령초)†","제비꽃":"제비꽃(스톡)†","미니 달리아":"미니 달리아†","채송화":"채송화†","아가판서스":"아가판서스†","칸나":"칸나†","얼음꽃":"얼음꽃(복수초)†"}
PART={("호심도","미니 달리아"):"파란",("눈의 산장 섬","미니 달리아"):"노란",("항아리의 섬","칸나"):"주황",("항아리의 섬","채송화"):"보라",("항아리의 섬","아가판서스"):"파란·하얀"}
where = collections.defaultdict(list)
for z,_,isl in ZONES:
    for n,h,p,mat,fl,cr in isl:
        for k in KEY:
            if k in fl:
                part=PART.get((n,k),"")
                where[KEY[k]].append(n+("*" if h else "")+(f"({part}만)" if part else ""))
        for b in re.findall(r"(\S+ \S*덤불)",mat): pass
bush = collections.defaultdict(list)
for z,_,isl in ZONES:
    for n,h,p,mat,fl,cr in isl:
        for b in ["진달래 덤불","치자나무 덤불","사막 장미 덤불","극락조화 덤불","남천 덤불"]:
            if b in mat: bush[b].append(n+("*" if h else ""))

o=[]
w=o.append
w("""<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>쁘띠플래닛 노트</title>
<meta name="claude:search" content="쁘띠플래닛(Petit Planet) 게임의 한 페이지 치트시트. 별바다 여행 섬별로 얻는 재료·꽃 씨앗·생물 수, 꽃 기본색을 얻는 곳, 꽃 교배 조합 결과를 흰 바탕의 고정폭 텍스트 표로 정리했다. 디아블로2 치트시트처럼 장식 없이 Ctrl+F로 찾는 용도.">
<style>
html{color-scheme:light}*{box-sizing:border-box}body{background:#fff;color:#111;font:15px/1.35 Consolas,Menlo,"D2Coding","Malgun Gothic",monospace;margin:8px;max-width:1100px}
h2{color:#000;font-size:15px;margin:18px 0 4px;border-bottom:2px solid #000}
table{border-collapse:collapse;width:100%}
th{color:#555;text-align:left;font-weight:normal;border-bottom:1px solid #999}
td,th{padding:1px 6px;vertical-align:top}
tr:nth-child(even) td{background:#f3f3f3}
tr.z td{color:#003a70;background:#e3eef8;font-weight:bold;padding-top:6px}
tr.z.s td{color:#6a3d00;background:#fdf0d8}.sl{color:#b35a00}
a{color:#0645ad}.d{color:#666;font-weight:normal}.f{color:#b0157a;font-weight:bold}.c{padding:0 3px;border-radius:2px}.m{color:#7a4b00}.n{white-space:nowrap}
</style></head><body>
<b>쁘띠플래닛 노트</b> <span class="d">v1.0 기준 · 갱신 2026-12-13 ·</span> <a href="#isl">섬</a> · <a href="#where">꽃 어디서</a> · <a href="#breed">교배</a>
<div class="d">* 숨은 섬(서로 다른 섬 8곳 방문 후) · ◆ 수수께끼 섬(표류별 3) · <b>★ 최종 색</b> · † 출처 1곳만 확인 · <span class="sl">[시즌 한정]</span> 기간에만 열림 · 숫자=생물 종 수</div>
""")
w('<h2 id="isl">별바다 여행 — 섬별 획득</h2><table><tr><th>섬</th><th>재료·작물·나무</th><th>꽃 씨앗</th><th>생물</th></tr>')
SEASON={"헤샤 H84 눈맞이†"}
for z,note,isl in ZONES:
    if z in SEASON:
        w(f'<tr class="z s"><td colspan="4">{E(z)} <span class="sl">[시즌 한정]</span> <span class="d">{E(note)}</span></td></tr>')
    else:
        w(f'<tr class="z"><td colspan="4">{E(z)} <span class="d">{E(note)}</span></td></tr>')
    for n,h,p,mat,fl,cr in isl:
        w(f'<tr><td class="n">{E(n)}{h}{p}</td><td class="m">{E(mat)}</td><td>{colorize(fl)}</td><td class="d n">{E(cr)}</td></tr>')
w('</table><div class="d">특이한/풍성한 작물은 "풍부한 섬"일 때만. 한정 채집물은 같은 섬도 출현이 다를 수 있음 → 섬 상세 정보 확인.</div>')
w('<h2 id="where">꽃 기본색 어디서</h2><table><tr><th>꽃</th><th>얻는 곳</th></tr>')
for sp,src,_ in BREED:
    s = src or " · ".join(dict.fromkeys(where.get(sp,[])))
    w(f'<tr><td class="n">{E(sp.rstrip("†"))}</td><td>{colorize(s)}</td></tr>')
for b,l in bush.items():
    w(f'<tr><td class="n">{E(b)}</td><td>{E(" · ".join(l))}</td></tr>')
w('</table><div class="d">상점 꽃은 다른 은하 것도 별바다·친구 행성 방문으로 얻음.</div>')
w('<h2 id="breed">꽃 교배</h2><div class="d">같은 종 2개를 붙여(대각선 OK) 심고 옆에 빈 칸 · 매일 물 · 확률이라 며칠 걸림 · 이웃·방문객이 물 주면 확률↑ · 결과 꽃도 부모로 사용 · 봉오리 이름으로 색 미리 확인</div>')
w('<table><tr><th>꽃</th><th>부모 A</th><th></th><th>부모 B</th><th></th><th>결과</th></tr>')
for sp,src,pairs in BREED:
    for i,p in enumerate(pairs):
        a,b,r,fin=p[:4]; nt=p[4] if len(p)>4 else ""
        first = f'<td class="n" rowspan="{len(pairs)}">{E(sp)}</td>' if i==0 else ""
        rr = f'<b>{cspan(r)} ★</b>' if fin else cspan(r)
        if nt: rr += f' <span class="d">({E(nt)})</span>'
        w(f'<tr>{first}<td>{cspan(a)}</td><td class="d">+</td><td>{cspan(b)}</td><td class="d">→</td><td>{rr}</td></tr>')
w('</table>')
w('''<p class="d">Copyright © COGNOSPHERE. All Rights Reserved.</p>
</body></html>''')
open("index.html","w").write("\n".join(o))
print(len("\n".join(o)))
