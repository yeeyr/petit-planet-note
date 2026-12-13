# note 시리즈 공통 틀. 게임별 gen.py가 THEME과 범례 항목만 넘김.
import html
E = html.escape

COMMON_LEGEND = [("?", "출시 전·바뀔 수 있음"), ("†", "출처 1곳만"), ("⋯", "미기입"), ("★", "핵심")]

def css(t):
    return f"""html{{color-scheme:light}}*{{box-sizing:border-box}}
body{{background:#fff;color:#111;font:15px/1.35 Consolas,Menlo,"D2Coding","Malgun Gothic",monospace;margin:8px;max-width:1100px}}
h2{{color:{t['ac']};font-size:15px;margin:18px 0 4px;border-bottom:2px solid {t['ac']}}}
table{{border-collapse:collapse;width:100%}}
th{{color:#555;text-align:left;font-weight:normal;border-bottom:1px solid #999}}
td,th{{padding:1px 6px;vertical-align:top}}
tr:nth-child(even) td{{background:#f3f3f3}}
tr.z td{{color:{t['zt']};background:{t['zb']};font-weight:bold;padding-top:6px}}
a{{color:{t['ln']}}}
.d{{color:#666;font-size:13px;font-weight:normal}}
.f{{color:{t['hi']};font-weight:bold}}.m{{color:{t['mk']}}}.n{{white-space:nowrap}}
.lg{{font-size:12px;color:#555;border-left:3px solid {t['zb']};padding:2px 0 2px 6px;margin:4px 0 6px;line-height:1.8}}
.lg b{{color:#333;margin-right:6px}}.li{{white-space:nowrap;margin-right:10px}}
.k{{display:inline-block;width:16px;height:16px;line-height:14px;text-align:center;border:1px solid #bbb;background:#f3f3f3;color:#111;font-weight:bold;margin-right:3px;vertical-align:middle}}"""

def legend(items, label="범례"):
    s = "".join(f'<span class="li"><span class="k"{st}>{E(k)}</span>{E(v)}</span>'
                for k, v, *x in items for st in [f' style="{x[0]}"' if x else ""])
    return f'<div class="lg"><b>{E(label)}</b>{s}</div>'

def head(lang, title, desc, theme, extra_css=""):
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(desc)}">
<style>
{css(theme)}
{extra_css}
</style></head><body>"""

def foot(copyright):
    return f'<p class="d">{E(copyright)}</p>\n</body></html>'
