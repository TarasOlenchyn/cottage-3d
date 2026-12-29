from spec import *;from openpyxl import Workbook
from openpyxl.styles import *;from openpyxl.utils import get_column_letter as gl
import json
w=Workbook();s=w.active;s.title='Специфікація'
s['A1']='Котедж: специфікація меблів, техніки, світла й матеріалів';s['A1'].font=Font(bold=True,size=14)
s['A2']='Ціни з інтернет-магазинів на 29.12.2026, без доставки й монтажу. Порожня ціна означає, що її не вдалося перевірити: дивись за посиланням. Перед купівлею звір наявність, артикул і розміри.'
s.merge_cells('A2:J2');s['A2'].alignment=Alignment(wrap_text=True,vertical='top');s.row_dimensions[2].height=34
H=['Розділ','Що','Модель, артикул','Габарит, см','К-сть','Од.','Ціна за од.','Валюта','Сума','Примітка','Посилання'];r0=4
for i,h in enumerate(H,1):
    c=s.cell(r0,i,h);c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='2B2A28')
for i,(g,n,m,d,q,e,p,c,u,t) in enumerate(R):
    r=r0+1+i
    for k,v in enumerate((g,n,m,d,q,e,p,c,f'=IF(OR(E{r}="",G{r}=""),"",E{r}*G{r})',t,u),1):
        x=s.cell(r,k,v);x.alignment=Alignment(wrap_text=True,vertical='top');x.border=Border(bottom=Side(style='hair',color='AAAAAA'))
        if k in(7,9):x.number_format='#,##0.00'
    if u:s.cell(r,11,'відкрити').hyperlink=u;s.cell(r,11).font=Font(color='1F5C8A',underline='single')
e=r0+len(R)
for k,v in enumerate((26,30,38,28,7,8,12,9,13,50,12),1):s.column_dimensions[gl(k)].width=v
s.freeze_panes='C5';s.auto_filter.ref=f'A4:K{e}';s.page_setup.orientation='landscape';s.page_setup.fitToWidth=1;s.page_setup.fitToHeight=0;s.sheet_properties.pageSetUpPr.fitToPage=True
b=w.create_sheet('Підсумок');b.append(['Валюта','Сума позицій із перевіреною ціною']);
for c in('EUR','UAH','GBP','USD'):b.append([c,f"=SUMIF('Специфікація'!H5:H{e},\"{c}\",'Специфікація'!I5:I{e})"])
b.append([]);b.append(['Позицій без ціни',f"=COUNTA('Специфікація'!B5:B{e})-COUNT('Специфікація'!G5:G{e})"])
b.append([]);b.append(['Це не повний кошторис: немає кухонних меблів, робіт, доставки та позицій без ціни.'])
b.column_dimensions['A'].width=26;b.column_dimensions['B'].width=36
for c in b[1]:c.font=Font(bold=True)
for r in range(2,6):b.cell(r,2).number_format='#,##0.00'
i=w.create_sheet('Ідеї на погодження');i.append(['№','Ідея','Чому','Приблизно','Є в моделі','Так / ні'])
for k,(n,y,p,m) in enumerate(IDEAS,1):i.append([k,n,y,p,'так' if m else 'ні',''])
for k,v in zip('ABCDEF',(5,48,70,22,12,12)):i.column_dimensions[k].width=v
for c in i[1]:c.font=Font(bold=True)
w.properties.creator='cottage-3d';w.save('pub/spetsyfikatsiia.xlsx')
json.dump({'spec':R,'ideas':IDEAS},open('site/data.json','w'),ensure_ascii=False,indent=0)
t={}
for x in R:
    if x[4] and x[6]:t[x[7]]=t.get(x[7],0)+x[4]*x[6]
print(len(R),t,sum(1 for x in R if not x[6]))
