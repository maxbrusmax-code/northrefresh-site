from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
fonts='/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('NR',fonts+'DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('NRB',fonts+'DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('NRSerif',fonts+'DejaVuSerif.ttf'))
pdfmetrics.registerFontFamily('NR',normal='NR',bold='NRB')
ink=colors.HexColor('#19392f')
muted=colors.HexColor('#43554b')
paper=colors.HexColor('#f6f3eb')
green=colors.HexColor('#e8eee6')
line=colors.HexColor('#cdd7cb')
o=Path(__file__).resolve().parent.parent/'materials'/'north-refresh-plan-90-days.pdf'
o.parent.mkdir(parents=True,exist_ok=True)
c=canvas.Canvas(str(o),pagesize=A4,invariant=1)
c.setTitle('North Refresh | Образец итогов стратегической сессии')
c.setAuthor('North Refresh')
w,h=A4
def para(t,x,y,width=495,font='NR',size=10,leading=15,color=ink):
 p=Paragraph(t,ParagraphStyle('x',fontName=font,fontSize=size,leading=leading,textColor=color,splitLongWords=False))
 _, ph=p.wrap(width,730)
 p.drawOn(c,x,y-ph)
 return y-ph
def band(x,top,width,height,fill):
 c.setFillColor(fill);c.roundRect(x,top-height,width,height,7,fill=1,stroke=0)
c.setFillColor(paper);c.rect(0,0,w,h,fill=1,stroke=0)
c.setFillColor(ink);c.rect(0,h-178,w,178,fill=1,stroke=0)
para('NORTH REFRESH   /   ОБРАЗЕЦ',45,h-41,500,'NRB',10,14,colors.white)
para('Решения и план на 90 дней',45,h-71,510,'NRSerif',27,33,colors.white)
para('Учебный пример для управленческой команды.<br/>Не отчёт о клиентском проекте.',46,h-121,500,'NR',11,17,colors.HexColor('#dce5da'))
y=para('<b>Задача сессии.</b> Руководители согласуют, какие решения принимают сами, какие остаются у собственника и как быстро отделы передают общие задачи.',45,h-201,505,'NR',11,17)
items=[
 ('01   /   КТО ПРИНИМАЕТ РЕШЕНИЯ','Согласовать полномочия по типовым решениям',
  'Операционный директор',
  'К 15-му дню согласовать с собственником список решений и правила эскалации.',
  'На 30-й день сравнить число эскалаций за неделю с исходным уровнем.'),
 ('02   /   ЗАДАЧИ МЕЖДУ ОТДЕЛАМИ','За каждой общей задачей закрепить одного ответственного',
  'Руководитель проектного офиса',
  'К 30-му дню применить порядок на трёх текущих задачах.',
  'На 60-й день проверить, что у каждой из трёх задач есть владелец, срок и статус.'),
 ('03   /   КОНТРОЛЬ ИСПОЛНЕНИЯ','Оставить один список решений для всей команды',
  'Генеральный директор',
  'С первой недели сверять решения на короткой еженедельной встрече.',
  'На 90-й день проверить, сколько решений выполнено в срок, и определить, что оставить в работе.'),
]
y-=21
for tag,title,owner,action,check in items:
 band(45,y,w-90,131,colors.white)
 a=para(tag,60,y-13,470,'NRB',8,11,muted)
 a=para(title,60,a-5,470,'NRB',11,14)
 a=para('<b>Ответственный:</b> '+owner,60,a-8,470,'NR',9,13)
 a=para('<b>Действие:</b> '+action,60,a-4,470,'NR',9,13)
 a=para('<b>Проверка:</b> '+check,60,a-4,470,'NR',9,13)
 assert a>=y-124,(a,y)
 y-=144
band(45,y,w-90,50,green)
para('<b>Контрольная встреча через 30 дней:</b> сверяем первые действия, разбираем препятствия и уточняем следующие шаги.',60,y-12,470,'NR',9,14)
assert y-50>52
c.setStrokeColor(line);c.line(45,50,w-45,50)
para('northrefresh.ru',45,37,240,'NRB',8,12,muted)
para('ОБРАЗЕЦ   /   01',w-129,37,86,'NR',8,12,muted)
c.showPage();c.save()
