// спільна верхня панель, підсвітка поточного розділу й кнопка «вгору»
(()=>{const me=document.currentScript,page=me.dataset.page,H='https://tarasolenchyn.github.io/',B=H+'budynok-3d/',C=H+'cottage-3d/';
const house=[['dim','Будинок',B],['mebli','Меблі й ціни',B+'osnovnyi/'],['teplo','Тепло й вода',B+'uteplennia/'],['novyi','Новий 2 поверх',B+'novyi-poverkh/'],['foto','Усі зображення',B+'galereia.html']],
cot=[['kot','Котедж',C+'kotedzh/'],['kspec','Специфікація',C+'kotedzh/spetsyfikatsiia.html'],['dim','Мій будинок',B]],
hub=[['hub','Усі проєкти',C],['kot','Котедж',C+'kotedzh/'],['dim','Будинок',B]];
const L=page==='hub'?hub:page[0]==='k'?cot:house;
const bar=document.createElement('div');bar.className='ub';bar.setAttribute('role','navigation');bar.setAttribute('aria-label','Сайт');
bar.innerHTML=`<a class="home" href="${C}">3D-проєкти</a><button class="mb" aria-expanded="false">☰ Меню</button><div class="ls">${L.map(([k,n,u])=>`<a href="${u}"${k===page?' aria-current="page"':''}>${n}</a>`).join('')}</div>`;
document.body.prepend(bar);
const mb=bar.querySelector('.mb'),set=o=>{bar.classList.toggle('open',o);mb.setAttribute('aria-expanded',o)};
mb.onclick=()=>set(!bar.classList.contains('open'));addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
document.addEventListener('click',e=>{if(!bar.contains(e.target)||e.target.closest('.ls a'))set(false)});
const up=document.createElement('button');up.className='ub-top';up.textContent='↑';up.setAttribute('aria-label','Вгору');up.onclick=()=>scrollTo({top:0});document.body.append(up);
// посилання на PDF та Excel: окремий рядок кнопок під текстом (речення в тексті лишається)
for(const head of document.querySelectorAll('.head, header>div')){const l=[...head.querySelectorAll('p a[href$=".pdf"],p a[href$=".xlsx"]')];if(!l.length)continue;
const row=document.createElement('div');row.className='dlr';
for(const a of l){const c=a.cloneNode(true),x=/\.xlsx$/.test(a.getAttribute('href'));const h=a.getAttribute('href');c.textContent=x?'↓ Таблиця Excel':/kreslen/.test(h)?'↓ Креслення PDF':/elektr/.test(h)?'↓ Електрика PDF':'↓ Звіт PDF';row.append(c);a.classList.add('plain')}
head.append(row)}
// поточний розділ у вкладках
const links=[...document.querySelectorAll('body>nav a[href^="#"]')],spy=()=>{up.classList.toggle('on',scrollY>600);let c;for(const a of links){const s=document.getElementById(a.hash.slice(1));if(s&&s.getBoundingClientRect().top<220)c=a}
for(const a of links){if(a===c){if(!a.hasAttribute('aria-current')){a.setAttribute('aria-current','true');const box=a.parentElement;box.scrollTo({left:a.offsetLeft-box.clientWidth/2+a.clientWidth/2})}}else a.removeAttribute('aria-current')}};
addEventListener('scroll',spy,{passive:true});spy();
})();
