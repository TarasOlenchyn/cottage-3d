// спільна верхня панель, підсвітка поточного розділу й кнопка «вгору»
(()=>{const me=document.currentScript,page=me.dataset.page,H='https://tarasolenchyn.github.io/',B=H+'budynok-3d/',C=H+'cottage-3d/';
// МЕНЮ БУДИНКУ: чотири групи. Нова сторінка = новий рядок у відповідній групі: [data-page, назва, адреса]
const house=[
['Дизайн будинку',[['dim','Кімнати',B+'#baza'],['mebli','Меблі, креслення, ціни',B+'osnovnyi/'],['o360','Огляд 360°',B+'360/'],['video','Відео',B+'#video'],['foto','Усі зображення',B+'galereia.html']]],
['Новий дизайн',[['nd','Будинок, двір і сад',B+'#novyi'],['novyi','Новий 2 поверх і дах',B+'novyi-poverkh/'],['maist','Майстерня над гаражами',B+'galereia.html#s20']]],
['Тепло й вода',[['opal','План опалення',B+'opalennia/'],['kotel','Газовий котел',B+'kotel/'],['teplo','Утеплення, вода, безпека',B+'uteplennia/']]],
['Роботи й документи',[['plan','План робіт і покупок',B+'plan/'],['normy','Норми й дозволи',B+'normy/'],['doc','Технічна документація',B+'dokumentatsiia/']]]],
cot=[['kot','Котедж',C+'kotedzh/'],['k360','Огляд 360°',C+'kotedzh/360/'],['kspec','Специфікація',C+'kotedzh/spetsyfikatsiia.html'],['dim','Мій будинок',B]],
hub=[['hub','Усі проєкти',C],['kot','Котедж',C+'kotedzh/'],['dim','Будинок',B]];
const isH=page!=='hub'&&page[0]!=='k'||page==='kotel',L=page==='hub'?hub:cot;
const lnk=([k,n,u])=>`<a href="${u}"${k===page&&page!=='dim'?' aria-current="page"':''}>${n}</a>`;
const bar=document.createElement('div');bar.className='ub';bar.setAttribute('role','navigation');bar.setAttribute('aria-label','Сайт');
bar.innerHTML=`<span class="home"><a href="${C}">3D-проєкти</a>${isH?`<i>/</i><a href="${B}">Мій будинок</a>`:''}</span><button class="mb" aria-expanded="false">☰ Меню</button><div class="ls">${isH?house.map(([g,l],i)=>`<div class="gr${l.some(x=>x[0]===page)&&page!=='dim'?' cur':''}"><button class="gb" aria-expanded="false" aria-controls="g${i}">${g}<span aria-hidden="true">▾</span></button><div class="gl" id="g${i}">${l.map(lnk).join('')}</div></div>`).join(''):L.map(lnk).join('')}</div>`;
document.body.prepend(bar);
const gs=[...bar.querySelectorAll('.gr')],og=g=>gs.forEach(x=>{const o=x===g&&!x.classList.contains('on');x.classList.toggle('on',o);x.querySelector('.gb').setAttribute('aria-expanded',o)});
for(const g of gs)g.querySelector('.gb').onclick=()=>og(g);
const mb=bar.querySelector('.mb'),set=o=>{bar.classList.toggle('open',o);mb.setAttribute('aria-expanded',o)};
mb.onclick=()=>set(!bar.classList.contains('open'));addEventListener('keydown',e=>{if(e.key==='Escape'){set(false);og()}});
document.addEventListener('click',e=>{if(!bar.contains(e.target)||e.target.closest('.ls a')){set(false);og()}});
const up=document.createElement('button');up.className='ub-top';up.textContent='↑';up.setAttribute('aria-label','Вгору');up.onclick=()=>scrollTo({top:0});document.body.append(up);
// посилання на PDF та Excel: окремий рядок кнопок під текстом (речення в тексті лишається)
for(const head of document.querySelectorAll('.head, header>div')){const l=[...head.querySelectorAll('p a[href$=".pdf"],p a[href$=".xlsx"]')];if(!l.length)continue;
const row=document.createElement('div');row.className='dlr';
for(const a of l){const c=a.cloneNode(true),x=/\.xlsx$/.test(a.getAttribute('href'));const h=a.getAttribute('href');c.textContent=x?'↓ Таблиця Excel':/kreslen/.test(h)?'↓ Креслення PDF':/elektr/.test(h)?'↓ Електрика PDF':'↓ Звіт PDF';row.append(c);a.classList.add('plain')}
head.append(row)}
// понад 7 розділів на сторінці: замість довгого ряду кнопок один список «Зміст»
const nv=document.querySelector('body>nav');let toc;
if(nv&&nv.querySelectorAll('a[href^="#"]').length>7){nv.classList.add('toc');if(!nv.querySelector('.w')){const w=document.createElement('div');w.className='w';w.append(...nv.childNodes);nv.append(w)}toc=document.createElement('button');toc.className='tb';toc.setAttribute('aria-expanded','false');toc.innerHTML='<b>Зміст</b><span></span><i aria-hidden="true">▾</i>';nv.prepend(toc);
const st=o=>{nv.classList.toggle('on',o);toc.setAttribute('aria-expanded',o)};toc.onclick=()=>st(!nv.classList.contains('on'));
document.addEventListener('click',e=>{if(!nv.contains(e.target)||e.target.closest('a'))st(false)});addEventListener('keydown',e=>{if(e.key==='Escape')st(false)})}
// поточний розділ у вкладках
const links=[...document.querySelectorAll('body>nav a[href^="#"]')],spy=()=>{up.classList.toggle('on',scrollY>600);let c;for(const a of links){const s=document.getElementById(a.hash.slice(1));if(s&&s.getBoundingClientRect().top<220)c=a}
for(const a of links){if(a===c){if(!a.hasAttribute('aria-current')){a.setAttribute('aria-current','true');if(toc)toc.querySelector('span').textContent=a.textContent;const box=a.parentElement;box.scrollTo({left:a.offsetLeft-box.clientWidth/2+a.clientWidth/2})}}else a.removeAttribute('aria-current')}};
addEventListener('scroll',spy,{passive:true});spy();
})();
