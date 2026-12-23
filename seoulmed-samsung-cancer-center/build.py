import re
import os
D=os.path.dirname(os.path.abspath(__file__))+'/'; Z=D+'../seoulmed-zjch-heavy-ion/src.html'; N=D
css=re.search(r'<style>(.*?)@media screen',open(Z).read(),re.S).group(1)
css=css.replace('url(img/beam.webp) center/cover','url(img/building.webp) 72% 60%/cover').replace('url(img/lake.webp) center 60%','url(img/seoul.webp) center 55%')
css+='''
.hero{min-height:126mm;flex:none;background-color:#0e1e1d}
.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(9,22,21,.93) 0%,rgba(9,22,21,.8) 40%,rgba(9,22,21,.18) 72%,rgba(9,22,21,.05) 100%),linear-gradient(0deg,rgba(9,22,21,.75) 0%,rgba(9,22,21,0) 45%)}
.hero>*{position:relative}.hero h1{max-width:118mm}.hero .lead{max-width:92mm}
.glass div{background:rgba(9,22,21,.62)}
h2{font-size:25pt}
.tl{display:grid;grid-template-columns:repeat(6,1fr);margin-top:2.6mm}.tl div{border-top:2px solid var(--sage);padding:2mm 2.4mm 0 0;position:relative}.tl div:before{content:"";position:absolute;left:0;top:-5px;width:8px;height:8px;border-radius:50%;background:var(--ink)}
.tl b{display:block;font-family:var(--eng);font-weight:500;font-size:15pt;line-height:1}.tl span{display:block;font-size:7.8pt;line-height:1.25;margin-top:1mm}
.chips{display:flex;flex-wrap:wrap;gap:4px;margin-top:2.6mm}.chips span{background:var(--soft);border-radius:6px;padding:1.5mm 2.6mm;font-size:8.4pt;line-height:1.2}.chips .d{background:var(--ink);color:#fff}
.sv{display:grid;grid-template-columns:42mm 1fr 15mm 13mm 13mm;align-items:center;font-size:8.6pt}
.sv>div{border-top:1px solid var(--line);height:8.2mm;display:flex;align-items:center}
.sv .h{border-top:0;height:7mm;font-family:var(--mid);font-weight:500;font-size:7.4pt;text-transform:uppercase;color:var(--deep)}
.sv .n{justify-content:flex-end}.sv b{font-size:10pt}.sv .nm{font-family:var(--mid);font-weight:500}
.sv .tr{position:relative;margin:0 3mm}.sv .tr:before{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:var(--line)}
.sv .rg{position:absolute;top:50%;height:4px;margin-top:-2px;background:#c5d8d5;border-radius:2px}
.dot{width:3.4mm;height:3.4mm;border-radius:50%;box-shadow:0 0 0 1.5px #fff;display:inline-block;flex:none}.sv .dot{position:absolute;top:50%;transform:translate(-50%,-50%)}
.d1{background:var(--ink)}.d2{background:var(--sage)}.d3{background:#fff;border:1.6px solid var(--deep);box-sizing:border-box}
.lg{display:flex;gap:5mm;font-size:8.2pt;flex-wrap:wrap}.lg span{display:flex;gap:1.6mm;align-items:center}
.org{display:grid;grid-template-columns:1fr 1fr;gap:5px;flex:1}.org .card{padding:4.2mm 4.6mm;display:flex;flex-direction:column}
.org .top{display:flex;justify-content:space-between;gap:3mm;align-items:flex-start;margin-bottom:1.6mm}.org h3{font-size:16pt;margin:0}
.org .sr{text-align:right;flex:none;font-size:7.2pt;line-height:1.2;color:var(--deep)}.org .sr b{display:block;font-family:var(--eng);font-weight:500;font-size:18pt;line-height:.9;color:var(--ink)}
.org p{font-size:8.7pt;line-height:1.34}.org ul{list-style:none;margin-top:1.8mm}.org li{font-size:8.3pt;line-height:1.28;padding:1.15mm 0;border-top:1px solid var(--line);display:flex;gap:2.4mm}
.org li b{min-width:17mm;font-size:9.4pt;white-space:nowrap}
.cols{display:flex;align-items:flex-end;gap:2mm;height:30mm;margin-top:3mm}.cols div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;height:100%;text-align:center;font-size:7pt;line-height:1.25}.cols i{display:block;background:var(--sage);border-radius:4px 4px 0 0;margin:.6mm 0}.cols .l i{background:var(--ink)}.cols .l{font-family:var(--mid);font-weight:500}
.ph{border-radius:8px;overflow:hidden;position:relative}.ph img{width:100%;height:100%;object-fit:cover}.ph span{position:absolute;left:2mm;bottom:2mm;background:rgba(14,30,29,.74);color:#fff;font-size:6.8pt;padding:.8mm 2mm;border-radius:4px}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:5px}
.pr{display:grid;grid-template-columns:1fr 1fr;gap:2mm 5mm;margin-top:2.6mm;font-size:8.2pt}
.seq{list-style:none;counter-reset:s;margin-top:2mm}.seq li{counter-increment:s;display:flex;gap:2.4mm;font-size:8.4pt;line-height:1.3;padding:1.1mm 0;border-top:1px solid var(--line)}.seq li:first-child{border-top:0}.seq li:before{content:counter(s);font-family:var(--eng);font-weight:500;font-size:12pt;line-height:1;color:var(--sage);min-width:4mm}
.sheet .foot{margin-top:auto;font-size:7.2pt}
body{font-size:10.6pt}.small{font-size:9.5pt;line-height:1.36}.lbl{font-size:8.8pt}
ul.l li{padding:1.75mm 0}ul.l li i{min-width:16mm}
.stats span,.glass span{font-size:8.8pt}.stats b{font-size:23pt}
.tl b{font-size:17pt}.tl span{font-size:8.8pt}.chips span{font-size:9.4pt}
.steps h4{font-size:8.6pt}.steps p{font-size:9pt}.fx b{font-size:18pt}.fx span{font-size:9pt}
.org p{font-size:10pt;line-height:1.38}.org li{font-size:9.7pt;line-height:1.32;padding:1.75mm 0}.org li b{font-size:11.5pt;min-width:19mm}.org h3{font-size:18pt}.org .sr{font-size:8.2pt}.org .sr b{font-size:23pt}
.bars{font-size:9.2pt;gap:2.4mm 3mm}.bars .t{height:4.2mm}
table{font-size:9.8pt}th{font-size:8pt}td,th{padding:1.45mm 2mm}
.seq li{font-size:9.3pt}.cols{height:41mm}.cols div{font-size:8pt}
.hero h1 small{font-size:20pt}.hero .lead{font-size:11pt}
.sv .nm{font-size:9pt}
#s1 .card{padding:4.4mm 5mm}#s2 .card{padding:4.2mm 5mm}#s7 .card{padding:4mm 5mm}#s6 .card{padding:4mm 5mm}#s6 .cols{height:43mm}
.cta h2{font-size:22pt}
'''
mob='''
@media screen and (max-width:840px){
 body{font-size:15px}.tool{padding:0 10px;flex-wrap:wrap;gap:8px}
 .sheet .foot{margin-top:0}.sheet{width:auto;height:auto;margin:10px;padding:0;border-radius:0;overflow:visible;background:transparent}
 .card{padding:16px!important}.hero{min-height:0;padding:22px 16px 14px;background-position:62% 50%}
 .hero:before{background:linear-gradient(180deg,rgba(9,22,21,.72),rgba(9,22,21,.82))}
 .hero h1{font-size:44px}.hero h1 small{font-size:22px}
 .glass,.stats{grid-template-columns:repeat(2,1fr)}.glass b,.stats b{font-size:28px}.glass span,.stats span{font-size:12.5px}
 h2{font-size:34px}h3,.org h3{font-size:23px}.lbl{font-size:13px}.pill,.pg{font-size:11px}
 .row,.org,.g2,.cmp,.cta,.pr{grid-template-columns:1fr!important}
 .small,.org p,.org li,.seq li,.chips span,.lg,.pr{font-size:14px}.org .sr{font-size:12px}.org .sr b{font-size:28px}.org li b{min-width:74px;font-size:15px}
 .tl{grid-template-columns:1fr 1fr;gap:16px 0}.tl b{font-size:23px}.tl span{font-size:13px}
 .sv{grid-template-columns:112px 1fr 44px 38px 38px;font-size:12.5px}.sv>div{height:38px;line-height:1.15}.sv .h{font-size:9.5px;letter-spacing:0}.sv b{font-size:14px}.sv .tr{margin:0 8px}.dot{width:11px;height:11px}
 .fx{grid-template-columns:1fr 1fr;gap:14px 0}.fx div:nth-child(odd){border:0;padding-left:0}.fx b{font-size:23px}.fx span{font-size:13px}.bars{font-size:13.5px}ul.l li i{min-width:74px}
 .steps{grid-template-columns:1fr;gap:12px}.steps div{border-left:0;border-top:1px solid var(--line);padding:10px 0 0}.steps p,.steps h4{font-size:14px}
 table{font-size:13px}th{font-size:11px}.dz span{font-size:11.5px}.dz b{font-size:14px}.dz div{padding:8px}
 .cols{height:130px;gap:4px}.cols div{font-size:9.5px}.ph{height:190px!important}.ph span{font-size:11px}
 .foot{font-size:11.5px;padding:0 6px}.disc{font-size:11px}.bar img{height:24px}.bar .m .pill:not(.d){display:none}
 .cta h2{font-size:32px}.cta p{font-size:14px}.cta .btn{font-size:12.5px;padding:12px 14px}
}
@page{size:A4;margin:0}
@media print{html,body{background:#fff}.tool,.noprint{display:none!important}.sheet{margin:0;border-radius:0;break-after:page}.sheet:last-child{break-after:auto}.glass div{backdrop-filter:none;-webkit-backdrop-filter:none}}
'''
SV=[("Предстательная железа",103.8,96.9,97.9),("Молочная железа",97.6,94.7,91.7),("Почка",95.4,87.9,79.7),("Мочевой пузырь",89.6,78.2,79.0),("Желудок",89.5,78.6,37.9),("Тело матки",89.5,89.1,81.1),("Гортань",88.4,81.1,59.2),("Толстая и прямая кишка",85.4,75.6,65.4),("Полость рта и глотка",83.5,70.4,70.6),("Шейка матки",82.7,79.0,68.0),("Неходжкинские лимфомы",77.0,66.0,74.2),("Яичники",68.3,66.8,51.6),("Множественная миелома",67.5,50.8,62.4),("Лейкозы",67.0,55.7,67.8),("Лёгкое",65.7,42.5,28.1),("Печень",63.5,40.4,22.0),("Пищевод",62.5,43.5,21.9),("Желчный пузырь и протоки",39.9,29.0,21.2),("Мозг (злокачественные)",39.4,39.1,35.2),("Поджелудочная железа",24.6,17.0,13.3)]
f=lambda v:f"{v:.1f}".replace('.',',')
X=lambda v:v/105*100
rows='<div class="h">Вид рака</div><div class="h">0% → 100%</div><div class="h n">Samsung</div><div class="h n">Корея</div><div class="h n">США</div>'
for n,a,k,u in SV:
    lo,hi=min(a,k,u),max(a,k,u)
    rows+=f'<div class="nm">{n}</div><div class="tr" title="Samsung {f(a)}% · Корея {f(k)}% · США {f(u)}%"><i class="rg" style="left:{X(lo):.1f}%;width:{X(hi-lo):.1f}%"></i><i class="dot d3" style="left:{X(u):.1f}%"></i><i class="dot d2" style="left:{X(k):.1f}%"></i><i class="dot d1" style="left:{X(a):.1f}%"></i></div><div class="n"><b>{f(a)}{"*" if a>100 else ""}</b></div><div class="n">{f(k)}</div><div class="n">{f(u)}</div>'
PV=[(2016,4992),(2017,9478),(2018,11935),(2019,12052),(2020,12802),(2021,11535),(2022,12130),(2023,11876),(2024,12707),(2025,13219)]
cols=''.join(f'<div class="{"l" if y==2025 else ""}">{f"{v:,}".replace(","," ")}<i style="height:{v/13219*78:.0f}%"></i>{y}</div>' for y,v in PV)
def org(t,rate,cap,p,li):
    return f'<div class="card"><div class="top"><h3>{t}</h3><div class="sr"><b>{rate}</b>{cap}</div></div><p>{p}</p><ul>'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in li)+'</ul></div>'
def foot(i,t): return f'<div class="foot">{t} <span class="pg" style="float:right">0{i} / 08</span></div></section>'
O1=org('Лёгкое и пищевод','65,7%','рак лёгкого, 5 лет','Почти все операции делают через небольшие разрезы: торакоскопически или с роботом. Если операция невозможна, предлагают протонную терапию, точечное облучение, таргетные препараты и иммунотерапию.',[('1 387','операций при раке лёгкого за 2025 год, 98% малоинвазивные'),('245','операций при раке пищевода, 89% малоинвазивные'),('140','ранних опухолей пищевода удалили через эндоскоп'),('№ 1','в Корее по числу бронхоскопий')])
O1+=org('Печень','63,5%','5 лет; Корея 40,4%','Доступен полный набор методов: операция, пересадка печени, абляция, эмболизация, протонная терапия, таргетное лечение и иммунотерапия. План выбирает консилиум.',[('399','операций за 2025 год, 88% лапароскопические'),('0,24%','смертность после операции; в среднем по стране 0,96%'),('76','пересадок печени за год; можно и при разных группах крови'),('1 580','эмболизаций и 349 абляций за год')])
O1+=org('Желудок','89,5%','5 лет; Корея 78,6%','Ранний рак удаляют через эндоскоп без разрезов. При распространённом раке план строят на генетическом анализе опухоли; эффективность такого подхода центр показал в 2019 году.',[('723','эндоскопических удаления за 2025 год'),('1 174','операции за год, из них 256 с роботом'),('83%','операций лапароскопические или роботизированные')])
O1+=org('Толстая и прямая кишка','85,4%','5 лет; Корея 75,6%','Врачи стараются сохранить качество жизни: малые разрезы, программа реабилитации, консилиум при сложном или повторном раке. Метастазы в печени и рецидивы в тазу лечат в том числе протонами.',[('93%','операций малоинвазивные'),('1 337','операций за 2025 год'),('1 859','пациентов получили химиотерапию за 2025 год')])
O1+=org('Молочная железа','97,6%','5 лет; Корея 94,7%','Есть отдельные клиники для молодых женщин, наследственного рака и жизни после лечения. В первый визит можно пройти все основные обследования за один день.',[('2 412','операций за 2025 год'),('69%','операций с сохранением груди'),('61%','пациенток после полного удаления получили восстановление груди сразу'),('11','сеансов облучения в среднем вместо 28 в 2008 году')])
O1+=org('Поджелудочная и желчные пути','24,6%','поджелудочная, 5 лет','Один из самых трудных видов рака. Центр сочетает операцию с химио- и лучевой терапией, а при подозрении на рак быстро делает биопсию под контролем эндоскопического УЗИ.',[('254','операции на поджелудочной железе за 2025 год'),('239','пациентов получили протонную терапию'),('692','биопсии под контролем УЗИ за год')])
O2=org('Урология: простата, почка, мочевой пузырь','95,4%','рак почки, 5 лет','Операции делают в основном с роботом, чтобы сохранить качество жизни. При раке простаты есть фокусированный ультразвук (HIFU), протонная терапия и радиолигандный препарат «Плювикто».',[('1 271','роботизированная операция за 2025 год'),('> 7 000','роботизированных удалений простаты за всё время'),('3 дня','в клинике при абляции опухоли почки до 4 см, осложнений меньше 2%'),('89,6%','5-летняя выживаемость при раке мочевого пузыря')])
O2+=org('Гинекология: матка, шейка, яичники','89,5%','рак тела матки, 5 лет','Программа быстрого восстановления после операции (ERAS), консилиумы и международные исследования новых препаратов.',[('1 294','операции за 2025 год'),('82,7%','5-летняя выживаемость при раке шейки матки'),('68,3%','при раке яичников'),('ESGO','первый в Азии центр хирургии рака яичников с сертификатом Европейского общества онкогинекологии')])
O2+=org('Голова и шея','88,4%','рак гортани, 5 лет','Важно не только удалить опухоль, но и сохранить речь, глотание и внешность. Используют робот, эндоскоп, лазер, протонную терапию и восстановительную хирургию.',[('2 000','восстановительных операций к 2025 году'),('199','пациентов получили протонную терапию за 2025 год'),('365','пациентов в год обсуждают на консилиуме'),('83,5%','5-летняя выживаемость при раке полости рта и глотки')])
O2+=org('Опухоли мозга','39,4%','злокачественные, 5 лет','Операции с навигацией по МРТ и контролем нервов в реальном времени, эндоскопия через нос. Метастазы и небольшие опухоли лечат на «Гамма-ноже» без разреза.',[('1 442','операции за 2025 год, из них 218 при метастазах'),('1 935','процедур на «Гамма-ноже» за 2025 год'),('20 000','процедур на «Гамма-ноже» к 2023 году, первый такой результат в Корее')])
O2+=org('Рак крови','77,0%','неходжкинские лимфомы','Лечат лейкозы, лимфомы, миелому, апластическую анемию. Доступны пересадка стволовых клеток, CAR-T и препараты из международных исследований.',[('237','пересадок стволовых клеток за 2025 год'),('22,8 дня','в клинике при пересадке от донора, 14 дней при собственных клетках'),('67,5%','5-летняя выживаемость при миеломе, 67,0% при лейкозах')])
O2+=org('Редкие опухоли','80,0%','саркомы, после операции','Отдельные клиники для сарком, меланомы, нейроэндокринных опухолей и ГИСТ. Диагноз и план определяет команда врачей разных специальностей.',[('693','консилиума за 2025 год'),('68,1%','5-летняя выживаемость при забрюшинной саркоме после операции'),('99,1%','при пограничных опухолях после операции')])

H=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Онкоцентр Samsung Medical Center — Seoul Medical Center</title>
<meta name="description" content="Лечение рака в онкоцентре Samsung Medical Center, Сеул: результаты по видам рака, протонная терапия, CAR-T, роботизированная хирургия и порядок лечения для пациентов из Казахстана.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans+Condensed:wght@300;400;500&family=Fira+Sans+Extra+Condensed:wght@500&display=swap" rel="stylesheet">
<style>{css}{mob}</style></head><body>
<div class="tool noprint"><span class="t">Брошюра · 8 листов · A4</span><div><a class="btn l" href="samsung-cancer-center-brochure.pdf" download>Скачать PDF ↓</a><button class="btn" onclick="window.print()">Печать</button></div></div>

<section class="sheet" id="s1">
 <div class="bar"><img src="img/logo.svg" alt="Seoul Medical Center"><div class="m"><span class="pill">Медтуризм</span><span class="pill d">Корея · Сеул</span></div></div>
 <div class="hero"><div><span class="lbl">Лечение рака в Корее</span>
  <h1>Онкоцентр Samsung<small>Samsung Medical Center, Сеул</small></h1>
  <p class="lead">Один из сильнейших онкологических центров мира. Здесь под одной крышей работают хирурги, химиотерапевты, протонная установка и лаборатория клеточной терапии. Seoul Medical Center помогает пациентам из Казахстана получить мнение корейских врачей и организовать лечение.</p></div>
  <div class="glass"><div><b>5-е место</b><span>в мире по онкологии, 1-е в Корее*</span></div><div><b>≈ 27 000</b><span>новых пациентов с раком за 2023 год, 9,4% от всех в Корее</span></div><div><b>75,4%</b><span>пациентов живы через 5 лет после диагноза</span></div><div><b>с 2008</b><span>года работает как отдельный онкоцентр</span></div></div></div>
 <div class="card"><span class="lbl">О клинике</span><h2>Samsung Medical Center</h2>
  <p>Многопрофильная клиника в районе Каннам, основана в 1994 году. Онкоцентр открылся в 2008 году как крупнейший в Азии. Рядом с ним работают кардиологический институт, центр трансплантации и отделение для иностранных пациентов, поэтому людей с сопутствующими болезнями лечат в одном месте.</p>
  <div class="stats"><div><b>1 766</b><span>коек, из них 203 в реанимации</span></div><div><b>1 232</b><span>врача и 3 431 медсестра</span></div><div><b>36 600</b><span>операций в год, 56 операционных</span></div><div><b>8</b><span>роботов da Vinci для операций</span></div></div></div>
 <div class="row" style="grid-template-columns:1fr 1.15fr;flex:1">
  <div class="card"><span class="lbl">Место в мире по онкологии</span>
   <ul class="l small" style="margin-top:2mm"><li><i>2027</i><span><b>5-е</b> место, первое в Азиатско-Тихоокеанском регионе</span></li><li><i>2026</i><span><b>3-е</b> место</span></li><li><i>2025</i><span><b>3-е</b> место</span></li><li><i>2024</i><span><b>5-е</b> место</span></li></ul>
   <p class="small mute" style="margin-top:1.6mm">Рейтинг Newsweek World’s Best Specialized Hospitals, по году выпуска. Последний вышел 17.09.2026. В нём же клиника 9-я по урологии и 12-я по болезням лёгких.</p></div>
  <div class="card"><span class="lbl">Что в брошюре</span>
   <ul class="l small" style="margin-top:2mm"><li><i>Лист 2</i>Как устроен онкоцентр</li><li><i>Лист 3</i>Результаты лечения по 20 видам рака</li><li><i>Листы 4–5</i>Направления: как лечат и сколько операций делают</li><li><i>Лист 6</i>Протонная терапия</li><li><i>Лист 7</i>CAR-T, генетика опухоли, роботы, поддержка</li><li><i>Лист 8</i>Порядок лечения для пациентов из Казахстана</li></ul></div>
 </div>
 {foot(1,"* Newsweek World’s Best Specialized Hospitals 2027 (сентябрь 2026). Остальные цифры: SCCC Outcomes Book 2026 и брошюра клиники 2026. Фото: Samsung Medical Center.")}

<section class="sheet" id="s2">
 <div class="card"><span class="lbl">Как устроен центр</span><h2>Всё лечение строится вокруг пациента</h2>
  <p>В обычной больнице пациент сам ходит от врача к врачу. Здесь врачи разных специальностей собираются вокруг одного диагноза и вместе выбирают план.</p>
  <div class="chips"><span>Лёгкое и пищевод</span><span>Печень</span><span>Желудок</span><span>Толстая кишка</span><span>Молочная железа</span><span>Поджелудочная железа и желчные пути</span><span>Урология</span><span>Гинекология</span><span>Голова и шея</span><span>Мозг</span><span>Рак крови</span><span>Редкие опухоли</span><span class="d">Протонная терапия</span><span class="d">CAR-T</span><span class="d">Прецизионная онкология</span><span class="d">Поддерживающая помощь</span></div>
  <p class="small mute" style="margin-top:2mm">Светлым отмечены 12 центров по видам рака, тёмным — центры, которые работают со всеми направлениями.</p></div>
 <div class="row" style="grid-template-columns:repeat(3,1fr)">
  <div class="card"><span class="lbl">Fast Track</span><h3 style="margin-top:2mm">Быстрый старт</h3><p class="small">Обследование, результаты и план лечения можно получить в один день. От обращения до приёма обычно проходит 1–3 дня. За 2025 год так приняли 4 535 пациентов.</p></div>
  <div class="card"><span class="lbl">Консилиум</span><h3 style="margin-top:2mm">Три врача сразу</h3><p class="small">На очном консилиуме пациент и семья встречаются сразу с тремя и более специалистами. Ещё 5 404 обсуждения за 2025 год врачи провели без пациента, по документам.</p></div>
  <div class="card"><span class="lbl">Стандарты</span><h3 style="margin-top:2mm">200 протоколов</h3><p class="small">Для 11 видов рака есть пошаговые схемы лечения для разных ситуаций. По ним в 2025 году прошло 79% лечения.</p></div>
 </div>
 <div class="row" style="grid-template-columns:1.05fr 1fr">
  <div class="ph" style="height:58mm"><img src="img/surgery.webp" alt="Операция в Samsung Medical Center"><span>Операционная. Фото: Samsung Medical Center</span></div>
  <div class="card"><span class="lbl">Один день онкоцентра, 2025 год</span>
   <ul class="l small" style="margin-top:2mm"><li><i>2 637</i>пациентов на приёме, из них 172 новых</li><li><i>66</i>операций, из них 16 с роботом</li><li><i>625</i>пациентов на амбулаторной химиотерапии</li><li><i>389</i>пациентов на обычной лучевой терапии</li><li><i>54</i>пациента на протонной терапии</li></ul></div>
 </div>
 <div class="card"><span class="lbl">Главные события</span>
  <div class="tl"><div><b>2008</b><span>Открыт онкоцентр, первая операция через один прокол в Корее</span></div><div><b>2013</b><span>Центр получил статус комплексного онкоцентра</span></div><div><b>2016</b><span>Открыт Центр протонной терапии</span></div><div><b>2021</b><span>Открыт первый в Корее центр CAR-T</span></div><div><b>2022</b><span>Открыт центр прецизионной онкологии</span></div><div><b>2025</b><span>200 пациентов прошли CAR-T, проведено 100 000 сеансов протонной терапии</span></div></div></div>
 <div class="row" style="grid-template-columns:1fr 1fr;flex:1">
  <div class="card dk"><span class="lbl">Оценка пациентов</span><h3 style="font-size:30pt;margin:3mm 0 1.5mm">92 из 100</h3><p class="small" style="color:#e3eeec">Так пациенты оценили клинику в государственном опросе 2024 года. Средний балл крупных больниц Кореи — 83,8. Опрос проводит HIRA, агентство по оценке медицинского страхования.</p></div>
  <div class="card"><span class="lbl">Партнёры и наука</span><ul class="l small" style="margin-top:2mm"><li><i>Франция</i>Gustave Roussy: соглашение с 2023 года, совместный симпозиум</li><li><i>Германия</i>Charité, онкологический центр в Берлине, с 2023 года</li><li><i>США</i>TGen: генетика опухолей, с 2015 года</li></ul></div>
 </div>
 {foot(2,"Источники: SCCC Outcomes Book 2026, брошюра клиники 2026 (CAR-T, 2021).")}

<section class="sheet" id="s3">
 <div class="card"><span class="lbl">Результаты лечения</span><h2>5-летняя выживаемость по видам рака</h2>
  <p style="margin-bottom:2.6mm">Показатель сравнивает пациентов с людьми того же возраста и пола без рака. Чем ближе к 100%, тем меньше болезнь сокращает жизнь.</p>
  <div class="lg"><span><i class="dot d1"></i>Samsung, 2019–2023</span><span><i class="dot d2"></i>Корея в среднем, 2019–2023</span><span><i class="dot d3"></i>США в среднем, 2015–2021</span></div>
  <div class="sv" style="margin-top:1mm">{rows}</div>
  <p class="small mute" style="margin-top:2mm">Все значения в процентах. * Больше 100% означает, что пациенты живут не меньше, чем их ровесники без рака.</p></div>
 <div class="row" style="grid-template-columns:1.1fr 1fr;flex:1">
  <div class="card"><span class="lbl">Почему важно прийти рано</span>
   <div class="bars" style="margin-top:3.4mm;grid-template-columns:auto 1fr auto"><span>Опухоль в одном органе</span><div class="t"><i class="top" style="width:91.7%"></i></div><em>91,7%</em><span>Рядом с органом, лимфоузлы</span><div class="t"><i class="top" style="width:76.1%"></i></div><em>76,1%</em><span>Отдалённые метастазы</span><div class="t"><i class="top" style="width:30.2%"></i></div><em>30,2%</em></div>
   <p class="small mute" style="margin-top:2mm">Доля живых через 5 лет, все виды рака, данные Samsung.</p></div>
  <div class="card dk"><span class="lbl">Как читать эти цифры</span><ul class="l small no" style="margin-top:1.6mm"><li>Это средние данные по всем стадиям, а не прогноз для одного человека.</li><li>Сравнение неполное: у клиник и стран разные пациенты, а у США другие годы.</li><li>Личный прогноз врач даёт после изучения документов.</li></ul></div>
 </div>
 {foot(3,"Источник: SCCC Outcomes Book 2026 (Samsung Medical Center; Корейский онкорегистр, 2026; SEER, 2024).")}

<section class="sheet" id="s4">
 <div class="card" style="padding-bottom:3.6mm"><span class="lbl">Направления · часть 1</span><h2 style="margin-bottom:0">Как лечат и сколько оперируют</h2></div>
 <div class="org">{O1}</div>
 {foot(4,"Источник: SCCC Outcomes Book 2026. Проценты справа вверху — 5-летняя относительная выживаемость, 2019–2023. Малоинвазивные операции — через проколы и небольшие разрезы, в том числе с роботом.")}

<section class="sheet" id="s5">
 <div class="card" style="padding-bottom:3.6mm"><span class="lbl">Направления · часть 2</span><h2 style="margin-bottom:0">Урология, гинекология, мозг, рак крови</h2></div>
 <div class="org">{O2}</div>
 {foot(5,"Источник: SCCC Outcomes Book 2026. Проценты справа вверху — 5-летняя относительная выживаемость, 2019–2023; для сарком — доля живых через 5 лет после операции. ГИСТ — гастроинтестинальная стромальная опухоль.")}

<section class="sheet" id="s6">
 <div class="card" style="padding:4.4mm 5.2mm"><span class="lbl">Протонная терапия</span><h2>Облучение, которое останавливается в опухоли</h2>
  <div class="cmp" style="margin-top:1mm"><div><h3>Обычная лучевая терапия</h3><div class="pic"><img src="img/body.webp" alt=""><svg viewBox="0 0 720 420" role="img" aria-label="Рентгеновские лучи проходят через тело насквозь"><defs><linearGradient id="gp" x1="0" x2="1"><stop offset="0" stop-color="#f3c48a"/><stop offset=".55" stop-color="#f3c48a" stop-opacity=".72"/><stop offset="1" stop-color="#f3c48a" stop-opacity=".38"/></linearGradient><linearGradient id="gc" x1="0" x2="1"><stop offset="0" stop-color="#bfe9e3" stop-opacity=".45"/><stop offset="1" stop-color="#e9fffb"/></linearGradient><radialGradient id="gg"><stop offset="0" stop-color="#f4fffd"/><stop offset=".35" stop-color="#9fe3d8" stop-opacity=".75"/><stop offset="1" stop-color="#9fe3d8" stop-opacity="0"/></radialGradient></defs><rect x="0" y="222" width="720" height="16" fill="url(#gp)"/><circle cx="345" cy="230" r="20" fill="#d9705f" stroke="#fff" stroke-width="2.5"/><path d="M331 214L196 116H186" fill="none" stroke="#fff" stroke-width="1.6"/><text x="178" y="124" text-anchor="end" class="tx">опухоль</text><text x="22" y="204" class="tx">лучи</text><text x="698" y="204" text-anchor="end" class="tx">выходят наружу</text></svg></div></div>
  <div><h3>Протоны</h3><div class="pic"><img src="img/body.webp" alt=""><svg viewBox="0 0 720 420" role="img" aria-label="Пучок протонов останавливается в опухоли"><rect x="0" y="225" width="345" height="10" fill="url(#gc)"/><circle cx="345" cy="230" r="66" fill="url(#gg)"/><circle cx="345" cy="230" r="20" fill="#d9705f" stroke="#fff" stroke-width="2.5"/><path d="M331 214L196 116H186" fill="none" stroke="#fff" stroke-width="1.6"/><text x="178" y="124" text-anchor="end" class="tx">опухоль</text><text x="22" y="204" class="tx">пучок протонов</text><text x="698" y="238" text-anchor="end" class="tx">пучок остановился</text></svg></div></div></div>
  <p class="small" style="margin-top:2.4mm">Протоны отдают основную энергию в опухоли и дальше почти не идут. Сердце, лёгкие, кишечник и мозг получают меньше лишнего облучения. Это особенно важно для детей и для повторного облучения.</p></div>
 <div class="row" style="grid-template-columns:1.25fr 1fr">
  <div class="card"><span class="lbl">Что лечат и сколько сеансов нужно</span>
   <table style="margin-top:1.6mm"><tr><th>Опухоль</th><th class="hi">Сеансов в курсе</th><th>Доля, 2025</th></tr><tr><td style="width:44%">Печень</td><td class="hi"><b>4–10</b></td><td>21,4%</td></tr><tr><td>Лёгкое</td><td class="hi"><b>8–30</b></td><td>17,5%</td></tr><tr><td>Голова и шея</td><td class="hi"><b>10–30</b></td><td>19,4%</td></tr><tr><td>Мозг</td><td class="hi"><b>20–30</b></td><td>19,4%</td></tr><tr><td>Урология</td><td class="hi"><b>20–28</b></td><td>6,6%</td></tr></table>
   <p class="small mute" style="margin-top:1.6mm">Также лечат опухоли у детей, саркомы, опухоли позвоночника, метастазы рака кишечника в печени. Число сеансов врач уточняет для каждого пациента.</p></div>
  <div class="card"><span class="lbl">Меньше побочных действий</span><p class="small" style="margin-top:2mm">Рак ротоглотки: томотерапия и томотерапия вместе с протонами</p>
   <div class="bars" style="grid-template-columns:auto 1fr auto"><span style="grid-column:1/-1"><b>Воспаление слизистой</b></span><span>без протонов</span><div class="t"><i style="width:83.4%"></i></div><em>41,7%</em><span>с протонами</span><div class="t"><i class="top" style="width:27.8%"></i></div><em>13,9%</em><span style="grid-column:1/-1"><b>Нужны сильные обезболивающие</b></span><span>без протонов</span><div class="t"><i style="width:100%"></i></div><em>50,0%</em><span>с протонами</span><div class="t"><i class="top" style="width:50%"></i></div><em>25,0%</em></div></div>
 </div>
 <div class="g2"><div class="ph" style="height:34mm"><img src="img/proton-room.webp" alt="Зал протонной терапии"><span>Зал облучения. Фото: Samsung Medical Center</span></div><div class="ph" style="height:34mm"><img src="img/gantry.webp" alt="Схема: две поворотные установки гантри"><span>Два гантри, вращение 360°. Иллюстрация: ИИ по схеме клиники</span></div></div>
 <div class="row" style="grid-template-columns:1.25fr 1fr;flex:1">
  <div class="card"><span class="lbl">Сеансов протонной терапии в год</span><div class="cols">{cols}</div></div>
  <div class="card"><span class="lbl">Оборудование</span><ul class="l small" style="margin-top:1.6mm"><li><i>360°</i>гантри с конусно-лучевой КТ, первая в Корее</li><li><i>Дыхание</i>пучок включается в нужный момент вдоха и выдоха</li><li><i>2 режима</i>широкий пучок или точное сканирование</li><li><i>&gt; 7 000</i>пациентов с декабря 2015 года</li></ul></div>
 </div>
 {foot(6,"Источники: SCCC Outcomes Book 2026; брошюра клиники 2026 (число сеансов, данные 2024); Kim et al., Cancers 2021; сайт клиники. Рисунки: ИИ.")}

<section class="sheet" id="s7">
 <div class="card" style="padding-bottom:3.8mm"><span class="lbl">Новые методы</span><h2 style="margin-bottom:1mm">Когда обычного лечения недостаточно</h2><p>Эти методы предлагают прежде всего пациентам, у которых болезнь вернулась или не ответила на стандартную терапию.</p></div>
 <div class="row" style="grid-template-columns:1fr 1.2fr">
  <div class="ph"><img src="img/cart.webp" alt="Иммунные клетки атакуют опухолевую клетку" style="object-position:75% 50%"><span>Т-клетки атакуют опухолевую клетку. Иллюстрация: ИИ</span></div>
  <div class="card"><span class="lbl">CAR-T</span><h3 style="font-size:18pt;margin:1.6mm 0 1.6mm">Собственные клетки против рака крови</h3><p class="small">У пациента берут иммунные Т-клетки, в лаборатории учат их узнавать опухоль, размножают и возвращают обратно. Подходит при В-клеточной лимфоме, лимфобластном лейкозе у детей и миеломе, если болезнь вернулась или не отвечает на лечение.</p>
   <ol class="seq"><li>Консультация и проверка показаний</li><li>Забор Т-клеток из крови, в среднем через 11 дней после визита</li><li>Изготовление CAR-T-клеток</li><li>Подготовительная химиотерапия и введение клеток</li><li>Наблюдение; 82% пациентов выписывают в течение 2 недель</li></ol></div></div>
 <div class="card"><div class="fx"><div><b>269</b><span>пациентов получили CAR-T с 2021 по 2025 год</span></div><div><b>40–60%</b><span>полная ремиссия при крупноклеточной В-лимфоме</span></div><div><b>70–90%</b><span>полная ремиссия при фолликулярной лимфоме</span></div><div><b>≈ 70%</b><span>полная ремиссия при остром лимфобластном лейкозе</span></div></div><p class="small mute" style="margin-top:2mm">Ремиссия — обобщённые данные о методе из книги клиники, не гарантия результата. Около 13% пациентов после введения клеток нужна реанимация.</p></div>
 <div class="row" style="grid-template-columns:1.2fr 1fr">
  <div class="card"><span class="lbl">Прецизионная онкология</span><h3 style="font-size:18pt;margin:1.6mm 0 1.6mm">Лечение по генам опухоли</h3><p class="small">Лаборатория читает гены опухоли (NGS) и ищет мутации, против которых уже есть препараты. Сложные результаты разбирает молекулярный консилиум: онкологи, генетики, патологи.</p>
   <ul class="l small" style="margin-top:1.4mm"><li><i>6 411</i>пациентов прошли генетический анализ за 2025 год</li><li><i>Подбор</i>таргетных препаратов и иммунотерапии</li><li><i>Доступ</i>к клиническим исследованиям новых лекарств, если пациент подходит по условиям</li></ul></div>
  <div class="ph"><img src="img/dna.webp" alt="ДНК с отмеченными мутациями"><span>Мутации в ДНК опухоли. Иллюстрация: ИИ</span></div></div>
 <div class="row" style="grid-template-columns:repeat(3,1fr);flex:1">
  <div class="card"><span class="lbl">Роботы</span><h3 style="margin-top:2mm">8 систем da Vinci</h3><p class="small">Меньше разрезы и кровопотеря, быстрее восстановление. С 2024 года работает новая модель da Vinci 5. Чаще всего робот используют в урологии (41%), общей хирургии (30%), гинекологии и торакальной хирургии (по 14%).</p></div>
  <div class="card"><span class="lbl">«Гамма-нож»</span><h3 style="margin-top:2mm">Без разреза</h3><p class="small">Точное облучение опухолей и метастазов в мозге. В клинике две установки ICON. За 2025 год провели 1 935 процедур, 53% из них при метастазах.</p></div>
  <div class="card"><span class="lbl">Поддержка</span><h3 style="margin-top:2mm">До, во время и после</h3><p class="small">Отдельный центр помогает с болью, питанием, бессонницей и тревогой, реабилитацией, кожей и рубцами, проверяет наследственный риск у родственников. 29 456 визитов за 2025 год.</p></div></div>
 {foot(7,"Источники: SCCC Outcomes Book 2026; брошюра клиники 2026.")}

<section class="sheet" id="s8">
 <div class="card"><span class="lbl">Для пациентов из Казахстана</span><h2>Как проходит лечение</h2>
  <div class="steps" style="margin-top:1mm"><div><b>01</b><h4>Документы</h4><p>Вы передаёте выписки, гистологию, КТ, МРТ, ПЭТ-КТ. SMC переводит их и отправляет в клинику.</p></div><div><b>02</b><h4>Мнение врача</h4><p>Профессор изучает документы и отвечает, какое лечение возможно.</p></div><div><b>03</b><h4>План и смета</h4><p>Клиника сообщает план, сроки и предварительную стоимость. Вы решаете, ехать или нет.</p></div><div><b>04</b><h4>Лечение</h4><p>Приём, обследование, консилиум и лечение в Сеуле. На месте есть переводчик на русский.</p></div><div><b>05</b><h4>Дома</h4><p>Перевод выписки, контрольные МРТ и КТ в Seoul Medical Center в Алматы.</p></div></div></div>
 <div class="row" style="grid-template-columns:1fr 1.1fr">
  <div class="g2" style="grid-template-columns:1fr;gap:5px"><div class="ph" style="height:46mm"><img src="img/lounge.webp" alt="Зал Международного медицинского центра"><span>Международный центр. Фото: Samsung Medical Center</span></div><div class="ph" style="height:46mm"><img src="img/room.webp" alt="Палата с гостевой зоной"><span>Диагностический центр. Фото: Samsung Medical Center</span></div></div>
  <div class="card"><span class="lbl">Международный медицинский центр</span><p class="small" style="margin-top:2mm">Работает с 1995 года, принимал пациентов более чем из 120 стран. Казахстан — 7% иностранных пациентов (2018–2023).</p>
   <ul class="l small" style="margin-top:1.6mm"><li><i>Врач</i>За каждым пациентом закреплён профессор, который ведёт его до конца лечения</li><li><i>Язык</i>Переводчики: русский, арабский, монгольский, китайский, вьетнамский</li><li><i>Еда</i>Русская, халяль, западная и монгольская кухня при госпитализации</li><li><i>Жильё</i>Партнёрские отели рядом с клиникой</li><li><i>Дорога</i>Трансфер по запросу</li><li><i>24 часа</i>Экстренная помощь круглосуточно</li></ul></div></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><span class="lbl">Что подготовить</span><ul class="l small" style="margin-top:2mm"><li>Выписку с диагнозом и списком пройденного лечения</li><li>Заключение гистологии и иммуногистохимии; стёкла и блоки, если они есть</li><li>КТ, МРТ, ПЭТ-КТ на диске, в формате DICOM</li><li>Анализы крови и онкомаркеры за последний месяц</li><li>Список лекарств, аллергий и других болезней</li></ul></div>
  <div class="card"><span class="lbl">Въезд в Корею</span><ul class="l small" style="margin-top:2mm"><li><i>30 дней</i>без визы для граждан Казахстана, не больше 60 дней за 180</li><li><i>K-ETA</i>электронное разрешение нужно оформить до вылета</li><li><i>Дольше</i>если лечение займёт больше 30 дней, нужна виза</li></ul><p class="small mute" style="margin-top:1.6mm">Данные на декабрь 2026 года. Перед покупкой билетов проверьте правила в консульстве Кореи.</p></div></div>
 <div class="card cta" style="flex:1"><div><span class="lbl" style="color:#cfe3df">Seoul Medical Center</span><h2>Узнайте, что предложат врачи в Сеуле</h2><p>Отправьте документы и снимки, мы ответим, какие данные ещё нужны.<br>Алматы: ул. Сатпаева, 90/26 · пр. Гагарина, 93</p></div>
  <div class="c"><a class="btn l" href="https://wa.me/77717999526">WhatsApp +7 771 799 95 26 <span>↗</span></a><a class="btn l" href="tel:+77719333939">Телефон +7 771 933 39 39 <span>↗</span></a></div></div>
 <div class="disc">Имеются противопоказания. Необходима консультация специалиста.</div>
 {foot(8,"<b>Samsung Medical Center</b> (삼성서울병원): 81 Irwon-ro, Gangnam-gu, Seoul 06351. Источники: брошюра клиники 2026, SCCC Outcomes Book 2026. Проверено 23.12.2026. Иллюстрации на листах 6 и 7 и фон на листе 8 созданы с помощью ИИ.")}
</body></html>'''
h0,b0=H.split('</head>'); H=h0+'</head>'+re.sub(r'(<[^>]*>)|(?<=\d) (?=\d{3}(?!\d))',lambda m:m.group(1) or '\u00a0',b0)
open(N+'index.html','w').write(H)
