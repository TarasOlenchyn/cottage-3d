# окрема сторінка специфікації: один файл, працює і без інтернету
import html,re
from urllib.parse import urlparse
from spec import R
FX={'EUR':1,'UAH':48.02,'USD':1.0677,'GBP':.83538,'PLN':4.4430}  # НБУ 29.12.2026; ЄЦБ 28.12.2026
SY={'EUR':'€','UAH':'грн','GBP':'£','USD':'$','PLN':'zł'}
KU,VI,PE,S1,S2,KO,SP,DI,VP,GA,ZA,MA,PR,ZO='Кухня|Вітальня і їдальня|Передпокій|Санвузол з ванною|Санвузол з душем|Коридори й сходи|Спальня|Дитяча|Кімната відпочинку|Гардероб|Тренажерний зал|Майстерня|Пральня|Зовні'.split('|')
ROOMS=[KU,VI,PE,S1,S2,KO,SP,DI,VP,GA,ZA,MA,PR,ZO];ALL='Увесь дім'
SEC={'Кухня і техніка':[KU],'Вхід у підвал як у шафу':[KU],'Вітальня і їдальня':[VI],'Санвузли':[S1,S2],'Мансарда':[VP],'Підвал: зал, пральня, майстерня':[ZA]}
W={'Журнальний столик':[VI,VP],'Тумба під телевізор':[VI,VP],'Телевізор 65"':[VI,VP],'Килим великий':[VI,VP],'Шафи':[PE,SP,DI,GA],'Дзеркало':[PE,SP],'Лава для взуття':[PE],'Полиця':[PE,DI],
'Ліжко батьків':[SP],'Тумби біля ліжка':[SP],'Двоярусне ліжко':[DI],'Письмовий стіл':[DI,VP],'Робоче крісло':[DI,VP],'Скринька для іграшок':[DI],
'Накладний умивальник':[S1],'Високий змішувач':[S1],'Тумба під умивальник':[S1],'Умивальник 2 поверху':[S2],'Ванна':[S1],'Душова система для ванни':[S1],'Душова система для душу':[S2],'Скляна стінка душу':[S2],'Лінійний злив':[S2],
'Світильник над столом':[VI],'Стельовий світильник':[VI,PE,SP,DI,VP,GA],'Стельовий, санвузли й коридори':[S1,S2,KO],'Спот на шині':[KU,VP],'Шина':[KU,VP],'Світлодіодна стрічка':[KU,PE,VP],'Настінний світильник для читання':[SP,DI],'Настінний світильник острова':[KU],'Світло вгору-вниз':[ZO,KO],'Світильник підвалу':[ZA,MA,PR],'Розетки й вимикачі':[ALL],
'Пральна і сушильна машини':[PR],'Верстак':[MA],'Пом’якшувач води':[PR],
'Плитка 1 поверху':[KU,VI,PE,S1],'Ламінат':[SP,DI,VP,GA,KO],'Профіль на край сходинки':[KO],'Рейкова огорожа сходів':[KO,KU,VI,ZA],'Поручень на стіні':[KO,VI,ZA],'Акцентна стіна сходів':[KO],'Керамограніт':[S2,PR,ZO],'Міжкімнатні двері':[ALL],'Дверні ручки':[ALL],'Віконна ручка із замком':[SP,DI,VP],'Водостік':[ZO],'Радіатор':[ZA]}
X=lambda s:html.escape(str(s),quote=True)
def num(v,d=2):
    s=f'{v:,.{d}f}'.replace(',','\u202f').replace('.',',');return s[:-3] if s.endswith(',00') else s
gs=[]
for r in R:
    if r[0] not in gs:gs.append(r[0])
ID={g:f'r{i+1}' for i,g in enumerate(gs)}
used=set();o=[]
for g in gs:
    it=[r for r in R if r[0]==g];o.append(f'<section id="{ID[g]}"><h2>{X(g)} <span>{len(it)}</span></h2><ul>')
    for _,n,m,d,q,e,p,c,u,t in it:
        w=W.get(n) or SEC[g];used.add(n)
        if p:
            eu=p/FX[c];big=f'{num(eu)} €' if c=='EUR' else f'≈ {num(eu,0)} €'
            un=' за м²' if e=='м²' else ' за м' if e=='м' else ' за шт' if q and q>1 else ''
            pr=f'<b>{big}{un}</b>'
            if q and q>1:pr+=f'<small>{str(q).replace('.',',')} {X(e)}: {"" if c=="EUR" else "≈ "}{num(eu*q,2 if c=="EUR" else 0)} €</small>'
            if c!='EUR':pr+=f'<small>у магазині {num(p)} {SY[c]}</small>'
        else:
            pr=f'<i>{"уточнити марку" if "уточнити" in m else "ціну не перевірено" if "замовлення" not in m and "не вибрано" not in m else "ціна після прорахунку" if "замовлення" in m else "ще не вибрано"}</i>'
            if q and q>1:pr+=f'<small>{str(q).replace('.',',')} {X(e)}</small>'
        dom=urlparse(u).netloc.removeprefix('www.') if u else ''
        lk=f'<a href="{X(u)}" target="_blank" rel="noopener">{"Опис товару" if "pdf" in u or dom in("teletype.in","cdn.shopify.com") else "Відкрити товар"} <span>{X(dom)}</span></a>' if u else ''
        o.append(f'<li data-w="{X("|".join(w))}"><div class="m"><h3>{X(n)}</h3><p class="k">{X(m)}</p><p class="s">{X(d)+(" см" if re.fullmatch(r"[Ø0-9×,]+",d) else "") if d else ""}</p>{f"<p class=t>{X(t)}</p>" if t else ""}<p class="w">{X(", ".join(w))}</p></div><div class="p">{pr}{lk}</div></li>')
    o.append('</ul></section>')
assert set(W)<=used,set(W)-used
ok=sum(1 for r in R if r[6])
H=f'''<!DOCTYPE html>
<html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Котедж: специфікація</title><meta name="description" content="Меблі, техніка, світильники, двері й матеріали котеджу з розмірами, цінами та посиланнями">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;500;700&display=swap">
<style>
:root{{--bg:#f6f3ed;--ink:#23201d;--dim:#675f56;--oak:#2f2822;--line:#cbc3b7;--acc:#9c4f2b}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:136px}}
body{{margin:0;background:var(--bg);color:var(--ink);color-scheme:light;font:17px/1.5 "Golos Text",system-ui,"Segoe UI",sans-serif}}
.w1{{max-width:1040px;margin:auto;padding:0 20px}}
header{{background:var(--oak);color:#f3eee6;padding:20px 0 30px}}header a{{color:#f3eee6}}
h1{{font-size:clamp(34px,5vw,54px);line-height:1.05;letter-spacing:-.02em;margin:18px 0 12px}}header p{{margin:0;max-width:64ch;color:#d4c9bb}}
.b{{display:inline-block;margin-top:20px;background:#f3eee6;color:var(--ink)!important;text-decoration:none;font-weight:500;padding:12px 18px;border-radius:4px}}.b:hover{{text-decoration:underline}}
#bar{{position:sticky;top:0;z-index:3;background:var(--bg);border-bottom:1px solid var(--line);padding:12px 0}}
#bar input{{font:inherit;width:100%;min-height:46px;border:1px solid #8d8479;background:#fff;color:var(--ink);padding:8px 14px;border-radius:4px}}
#ch{{display:flex;gap:8px;overflow-x:auto;padding:10px 20px 2px;margin:0 -20px;scrollbar-width:none}}
#ch::-webkit-scrollbar{{display:none}}
#ch button{{flex:none;font:inherit;font-size:16px;min-height:44px;padding:8px 14px;border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:4px;cursor:pointer}}
#ch button:hover{{border-color:var(--ink)}}#ch button[aria-pressed=true]{{background:var(--oak);color:#fff;border-color:var(--oak)}}
:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
#n{{margin:18px 0 0;color:var(--dim)}}
section{{padding-top:30px}}h2{{font-size:28px;line-height:1.15;letter-spacing:-.01em;margin:0 0 8px}}h2 span{{color:var(--dim);font-weight:400;font-size:20px}}
ul{{list-style:none;margin:0;padding:0}}li{{display:grid;grid-template-columns:1fr 250px;gap:6px 32px;padding:18px 0;border-top:1px solid var(--line)}}
h3{{font-size:19px;line-height:1.3;margin:0}}li p{{margin:3px 0 0}}.k{{font-weight:500}}.s,.t,.w{{color:var(--dim);font-size:16px}}.s:empty{{display:none}}
.w::before{{content:"Де: "}}
.p{{text-align:right}}.p b{{display:block;font-size:20px}}.p small{{display:block;font-size:15px;color:var(--dim)}}.p i{{display:block;font-style:normal;color:var(--dim)}}
.p a{{display:inline-block;margin-top:8px;padding:8px 0;color:var(--acc);font-weight:500}}.p a span{{display:block;font-weight:400;font-size:14px;color:var(--dim);overflow-wrap:anywhere}}
[hidden]{{display:none!important}}footer{{padding:40px 0 60px;color:var(--dim);font-size:15px}}
@media(min-width:701px){{#ch{{flex-wrap:wrap}}html{{scroll-padding-top:190px}}}}
@media(max-width:700px){{li{{grid-template-columns:1fr}}.p{{text-align:left}}.p a{{margin-top:4px}}}}
</style></head><body>
<header><div class="w1"><a href="./">До сторінки котеджу</a><h1>Специфікація котеджу</h1><p>Позицій у списку: {len(R)}. Тут меблі, техніка, світильники, двері та матеріали. Ціни з інтернет-магазинів на 29.12.2026, без доставки й монтажу. Де стоїть «ціну не перевірено», дивись її за посиланням.</p><a class="b" href="spetsyfikatsiia.xlsx" download>Завантажити таблицю Excel</a></div></header>
<div id="bar"><div class="w1"><input id="q" type="search" placeholder="Пошук: Bosch, лампа, IKEA" aria-label="Пошук у специфікації"><div id="ch" role="group" aria-label="Кімната"><button data-r="" aria-pressed="true">Усі кімнати</button>{"".join(f'<button data-r="{X(r)}" aria-pressed="false">{X(r)}</button>' for r in ROOMS)}</div></div></div>
<main class="w1"><p id="n" aria-live="polite"></p>
{"".join(o)}
</main><footer><div class="w1"><p style="font-size:17px;color:var(--ink);margin:0 0 10px">Автори: <a style="color:var(--acc)" href="https://www.linkedin.com/in/tarasolenchyn/" target="_blank" rel="noopener">Taras Olenchyn</a> + Claude + Blender</p>Ціни в інших валютах перераховано в євро приблизно: 1 € = 48,02 грн (НБУ, 29.12.2026), 4,44 zł, 0,835 £, 1,068 $ (ЄЦБ, 28.12.2026). Перед купівлею звір наявність, артикул і розміри. Меблі та двері замовляй лише після обміру на місці.</div></footer>
<script>{{const q=document.getElementById('q'),L=[...document.querySelectorAll('li')],S=[...document.querySelectorAll('section')],n=document.getElementById('n'),B=document.getElementById('ch');let r='';
const T=L.map(l=>(l.textContent+' '+l.closest('section').querySelector('h2').textContent).toLowerCase().replace(/['’`]/g,''));
const go=()=>{{const w=q.value.toLowerCase().replace(/['’`]/g,'').split(/\\s+/).filter(Boolean);let c=0;L.forEach((l,i)=>{{const d=l.dataset.w.split('|'),ok=(!r||d.includes(r)||d.includes('{ALL}'))&&w.every(x=>T[i].includes(x));l.hidden=!ok;c+=ok}});
S.forEach(s=>{{const k=s.querySelectorAll('li:not([hidden])').length;s.hidden=!k;s.querySelector('h2 span').textContent=k}});n.textContent=c?`Показано позицій: ${{c}} з ${{L.length}}`:'Нічого не знайдено. Спробуй інше слово або обери «Усі кімнати».'}};
const up=()=>{{const y=document.querySelector('main').offsetTop-document.getElementById('bar').offsetHeight;if(scrollY>y)scrollTo(0,y)}};
q.oninput=()=>{{go();up()}};B.onclick=e=>{{const b=e.target.closest('button');if(!b)return;r=b.dataset.r;for(const x of B.children)x.setAttribute('aria-pressed',x===b);go();up()}};go()}}</script></body></html>'''
open('site/spetsyfikatsiia.html','w').write(H)
SECS=[(g,ID[g],sum(1 for r in R if r[0]==g)) for g in gs]
if __name__=='__main__':print(len(H),ok,len(R))
