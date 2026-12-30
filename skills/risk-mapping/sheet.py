"""python3 sheet.py < state.json   (only predefined codes, no free text)"""
import json,sys
from pathlib import Path
groups=['התנהגויות מחנכת','התנהגויות ילדים','תוכנית חינוכית','מרכיבים מבניים']
items={f'{g}{i}':label for g,line in zip('אבגד',Path(__file__).with_name('references').joinpath('items.txt').read_text().splitlines()) for i,label in enumerate(line.split('|'),1)}
freq=['לא נצפה','לעיתים רחוקות','לעיתים קרובות','תמיד או כמעט תמיד']
def render(s):
    todo=[]; new=[]; done=[]
    if type(s)!=dict or set(s)-items.keys(): raise ValueError('invalid keys')
    for k,v in items.items():
        if k not in s:
            new.append(k+' · '+v); continue
        a=s[k]
        if type(a)!=list or len(a)!=2 or any(x is not None and type(x)!=int for x in a): raise ValueError('invalid data')
        f,p=a
        if f not in (None,-3,-2,-1,0,1,2,3) or p not in (None,1,2,3,4,5) or (p and (k[0] in 'גד' or f in (0,-2,-3))): raise ValueError('invalid rating')
        if f is not None and f>=0 and (not f or p or k[0] in 'גד'):
            done.append(k); continue
        prompt={-3:'מידע עקיף בלבד. מה ניתן לתעד מתצפית ישירה?',-2:'לא ניתן היה להעריך. באיזה מצב אפשר להתבונן?',-1:'מה ראית או שמעת בפועל? מה קרה מיד אחר כך?',None:'כבר נצפה. מה הייתה התדירות?'}.get(f,'כבר נצפה. איזו עוצמה מתארת את ההתנהגות?')
        scales=('תדירות  □ לא נצפה  □ לעיתים רחוקות  □ לעיתים קרובות  □ תמיד או כמעט תמיד' if f in (-3,-2,-1,None) else '')
        if k[0] in 'אב' and not p: scales+='<br>רק אם נצפה · עוצמה  □ 1  □ 2  □ 3  □ 4  □ 5'
        todo.append(f'<section><b>□ {k} · {v}</b><div>{prompt}</div><small>{scales}</small><hr><hr></section>')
    return """<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><title>דף המשך למיפוי</title>
<style>@page{size:A4;margin:16mm}body{font:16px/1.55 Arial,sans-serif;color:#153c50;max-width:690px;margin:auto}h1{margin:8px 0}h2,b{color:#07665e}aside{border-right:4px solid #c55036;padding:8px 14px;background:#fff5ee}section{break-inside:avoid;padding:14px 0}hr{border:0;border-bottom:1px solid #91aaa9;margin:26px 0 0}small{font-size:14px}h2{break-after:avoid}li{break-inside:avoid}header{border-bottom:2px solid #158579;padding:8px 0}</style>
<header>המדריכה הדיגיטלית  /  מיפוי מצבי סיכון</header><h1>מה נשאר לי לבדוק?</h1>
<aside>סכנה מיידית? פעלי מיד להגנת הילדים והזעיקי עזרה לפי נוהל החירום. מתלבטת? אפשר להתייעץ עכשיו עם הסופרוויזרית, מנהלת הרשות, גורם מקצועי מוסמך שאת סומכת עליו או עו״ס לחוק הנוער (פקידת סעד) במחלקת הרווחה, כדי לבחון יחד אם חלה חובת דיווח. כשחלה חובת דיווח, התייעצות אינה מחליפה או מעכבת דיווח למשטרה או לעו״ס שמונתה לפי חוק.</aside>
<p>כתבי רק פעולות שראית ושמעת, ללא פרטים מזהים. אם לא הייתה הזדמנות לבדוק, השאירי פתוח.</p>"""+f'<b>הושלמו {len(done)} מתוך 45 · להשלמה {len(todo)} · טרם עברנו על {len(new)}</b><h2>להשלמה מהשיחה</h2>'+(''.join(todo) or 'אין סעיפים שנדחו.')+'<p>כשתחזרי לאותה שיחה כתבי ״חזרתי למיפוי״ ואת מספרי הסעיפים שבדקת. שמרי את כרטיס ההמשך בנפרד.</p>'+(''.join('<h2>'+g+' · טרם עברנו</h2><ul>'+''.join('<li>□ '+x+'</li>' for x in new if x.startswith(c))+'</ul>' for c,g in zip('אבגד',groups) if any(x.startswith(c) for x in new)))+'</html>'
if __name__=='__main__':
    Path('follow-up.html').write_text(render(json.load(sys.stdin)),encoding='utf8')
