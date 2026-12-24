import re,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
css=re.search(r'<style>(.*?)</style>',open(D+'../seoulmed-samsung-cancer-center/index.html').read(),re.S).group(1)
own='''
.hero{background-position:100% 50%!important;background-size:cover!important}
.ops{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:2.6mm}.ops svg{display:block;width:100%;border-radius:8px;background:#04100f}.ops h3{font-size:14pt;margin:2mm 0 .8mm}.ops text{font-family:var(--mid),"Fira Sans Condensed";font-weight:500;font-size:20px;fill:#fff;paint-order:stroke;stroke:#04100f;stroke-width:5px;stroke-linejoin:round}
#s1 ul.l{font-size:10.4pt}#s1 ul.l li{padding:2.1mm 0}#s1 ul.l li i{min-width:27mm}#s3 ul.l li i,#s4 .l li i{min-width:20mm}#s2 ul.l li i{min-width:20mm}.hero h1 small{font-size:17pt!important}
.res{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:3.4mm}.res div{border-top:1px solid rgba(255,255,255,.25);padding-top:2.4mm}.res b{display:block;font-family:var(--eng);font-weight:500;font-size:15pt;line-height:1.05;text-transform:uppercase;color:#9fd0cb}.res span{font-size:9.4pt;line-height:1.35;display:block;margin-top:1mm}
.doc{display:grid;grid-template-columns:1fr 1fr;gap:5px}.doc .card{padding:3.8mm 5mm}.doc h3{font-size:16pt;margin:0 0 .4mm}.doc .ro{font-size:9pt;color:var(--deep);font-family:var(--mid);font-weight:500}.doc ul{list-style:none;margin-top:1.4mm}.doc li{font-size:9.3pt;line-height:1.32;padding:1.2mm 0;border-top:1px solid var(--line)}
.sheet .card{padding:4.4mm 5mm}
'''
k=css.find('@media screen'); css=css[:k]+own+css[k:]
css=css.replace('@page{',"@media screen and (max-width:840px){.ops,.doc,.res{grid-template-columns:1fr!important}.ops h3{font-size:21px}.doc h3{font-size:22px}.doc li,.doc .ro{font-size:14px}.hero{background-position:72% 50%!important}}\n@page{",1)
def panel(mark): return f'<svg viewBox="318 385 390 345" role="img"><image href="img/spine.webp" x="0" y="0" width="1024" height="755" preserveAspectRatio="none"/>{mark}</svg>'
C='#e2705c'
P1=panel(f'<line x1="512" y1="480" x2="512" y2="630" stroke="{C}" stroke-width="9" stroke-linecap="round"/><line x1="526" y1="500" x2="585" y2="470" stroke="#fff" stroke-width="1.5"/><text x="590" y="474">разрез</text>')
P2=panel(f'<circle cx="544" cy="556" r="10" fill="{C}" stroke="#fff" stroke-width="2.5"/><line x1="556" y1="549" x2="590" y2="520" stroke="#fff" stroke-width="1.5"/><text x="592" y="496">камера и</text><text x="592" y="518">инструмент</text>')
P3=panel(f'<circle cx="544" cy="528" r="8" fill="{C}" stroke="#fff" stroke-width="2.5"/><circle cx="544" cy="584" r="8" fill="{C}" stroke="#fff" stroke-width="2.5"/><line x1="554" y1="523" x2="596" y2="498" stroke="#fff" stroke-width="1.5"/><text x="600" y="502">камера</text><line x1="554" y1="588" x2="592" y2="606" stroke="#fff" stroke-width="1.5"/><text x="570" y="632">инструмент</text>')
ph=lambda f,a,c,h,s='':f'<div class="ph" style="height:{h}"><img src="img/{f}.webp" alt="{a}" style="{s}"><span>{c}. Фото: Cheongdam Harrison Hospital</span></div>'
ul=lambda xs:'<ul class="l small" style="margin-top:2mm">'+''.join(f'<li><i>{a}</i><span>{b}</span></li>' if a else f'<li>{b}</li>' for a,b in xs)+'</ul>'
foot=lambda n,t:f'<div class="foot">{t} <span class="pg" style="float:right">0{n} / 04</span></div></section>'
doc=lambda n,r,xs:f'<div class="card"><h3>{n}</h3><div class="ro">{r}</div><ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul></div>'
T='Клиника Чхондам Харрисон, Сеул — Seoul Medical Center'
H=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T}</title>
<meta name="description" content="Лечение позвоночника и суставов в клинике Cheongdam Harrison Hospital, Сеул: эндоскопические операции, роботическое эндопротезирование, реабилитация и порядок лечения для пациентов из Казахстана.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans+Condensed:wght@300;400;500&family=Fira+Sans+Extra+Condensed:wght@500&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<div class="tool noprint"><span class="t">Брошюра · 4 листа · A4</span><div><a class="btn l" href="harrison-hospital-brochure.pdf" download>Скачать PDF ↓</a><button class="btn" onclick="window.print()">Печать</button></div></div>

<section class="sheet" id="s1">
 <div class="bar"><img src="img/logo.svg" alt="Seoul Medical Center"><div class="m"><span class="pill">Медтуризм</span><span class="pill d">Корея · Сеул</span></div></div>
 <div class="hero"><div><span class="lbl">Позвоночник и суставы</span>
  <h1>Чхондам Харрисон<small>Cheongdam Harrison Hospital, Сеул</small></h1>
  <p class="lead">Клиника в районе Каннам, где позвоночник оперируют через проколы, под контролем эндоскопа. Seoul Medical Center помогает пациентам из Казахстана получить мнение корейских врачей и организовать лечение.</p></div>
  <div class="glass"><div><b>1 000+</b><span>эндоскопических операций на позвоночнике за первые 9 месяцев*</span></div><div><b>8</b><span>врачей-специалистов ведут пациентов совместно</span></div><div><b>51</b><span>койка в стационаре</span></div><div><b>с 2023</b><span>года принимает пациентов</span></div></div></div>
 <div class="card"><span class="lbl">О клинике</span><h2>Одна специализация, полный цикл</h2>
  <p>Здесь занимаются позвоночником и суставами: от диагностики и лечения боли без операции до сложной хирургии и восстановления. Врачи каждое утро вместе обсуждают планы операций и состояние пациентов после них. Клиника обучает эндоскопической хирургии врачей из других стран.</p></div>
 <div class="row" style="grid-template-columns:1.12fr 1fr;flex:1">
  <div class="card"><span class="lbl">Направления</span>{ul([('Позвоночник','грыжа диска, стеноз, смещение позвонков, сложные операции'),('Суставы','артроскопия, эндопротезирование с роботом, спортивные травмы, переломы'),('Боль','лечение без операции в отдельном центре'),('Восстановление','реабилитация после операции, мануальная терапия'),('Обследование','свой центр лучевой диагностики, внутренние болезни, генетический анализ')])}</div>
  <div class="ph" style="min-height:60mm"><img src="img/lobby.webp" alt="Регистратура клиники" style="position:absolute;inset:0"><span>Регистратура. Фото: Cheongdam Harrison Hospital</span></div>
 </div>
 {foot(1,'* Август 2023 – апрель 2024, данные клиники. Число врачей и коек: Visit Seoul Medical, проверено 24.12.2026.')}

<section class="sheet" id="s2">
 <div class="card"><span class="lbl">Операции на позвоночнике</span><h2>Через прокол вместо большого разреза</h2>
  <p>Хирург вводит тонкую камеру и видит нерв на экране с увеличением. Разрез меньше, чем при открытой операции, поэтому меньше травма тканей и кровопотеря.</p>
  <div class="ops"><div>{P1}<h3>Открытая операция</h3><p class="small">Кожу и мышцы раздвигают, чтобы увидеть позвонок.</p></div><div>{P2}<h3>Эндоскоп, один прокол</h3><p class="small">Камера и инструмент проходят через одну трубку.</p></div><div>{P3}<h3>Эндоскоп, два прокола</h3><p class="small">Через один входит камера, через другой инструмент.</p></div></div></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><span class="lbl">Что лечат</span>{ul([('','Грыжи шейного и поясничного отделов'),('','Стеноз: сужение позвоночного канала'),('','Смещение позвонков (спондилолистез)'),('','Окостенение жёлтой связки в грудном отделе'),('','Сдавление спинного мозга и корешков в шее')])}</div>
  <div class="card"><span class="lbl">Кому подходит</span><h3 style="margin-top:2mm">Возраст не всегда помеха</h3><p class="small">Часть операций проводят без общего наркоза. Поэтому метод рассматривают и для пожилых людей, и при хронических болезнях. Метод и наркоз врач выбирает после МРТ и осмотра.</p><p class="small mute" style="margin-top:2mm">Эндоскоп подходит не всем: при некоторых диагнозах нужна открытая операция.</p></div></div>
 <div class="row" style="grid-template-columns:1.05fr 1fr">
  <div class="ph" style="min-height:56mm"><img src="img/surgery.webp" alt="Операционная клиники" style="position:absolute;inset:0"><span>Операционная. Фото: Cheongdam Harrison Hospital</span></div>
  <div class="card"><span class="lbl">Свои разработки</span>{ul([('Harrison Glider','инструмент доктора Ким Хён Сона для скрепления позвонков через один прокол'),('Держатель камеры','доктор Хо Дон Хва фиксирует камеру и работает двумя руками; метод опубликован в Clinical Spine Surgery в 2026 году')])}</div></div>
 <div class="card dk" style="flex:1"><span class="lbl">Что показало исследование</span><h3 style="font-size:20pt;margin:2mm 0 1.4mm">Эндоскоп сравнили с открытой операцией</h3><p class="small">В 2024 году врачи клиники и университетских больниц Сеула сравнили открытую и две эндоскопические операции при стенозе поясницы. Работа вышла в журнале Scientific Reports. Результаты эндоскопических операций:</p><div class="res"><div><b>Мышцы</b><span>повреждаются меньше, чем при открытой операции</span></div><div><b>Восстановление</b><span>проходит быстрее</span></div><div><b>Боль</b><span>после операции уменьшается сильнее</span></div></div></div>
 {foot(2,'Источники: карточка клиники на портале медтуризма Каннама; Newswire, 2024; Seoul Shinmun, 18.08.2026 и 30.11.2026. Схема: Seoul Medical Center, рисунок ИИ.')}

<section class="sheet" id="s3">
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><span class="lbl">Суставы</span><h2 style="font-size:22pt">Колено, плечо, травмы</h2><p class="small">Центр суставов открылся 1 июня 2026 года.</p>{ul([('Артроскопия','операция на суставе через проколы'),('Робот','помогает точно установить искусственный сустав'),('Остеотомия','выравнивает ось ноги, сохраняя свой сустав'),('Травмы','спортивные повреждения, переломы, вращательная манжета плеча')])}</div>
  <div class="card"><span class="lbl">Без операции</span><h2 style="font-size:22pt">Лечение боли</h2><p class="small">Операцию предлагают не каждому. В клинике работает отдельный центр лечения боли без операции.</p>{ul([('Диагноз','причину боли ищут по снимкам и осмотру'),('План','лечение подбирают под состояние пациента'),('Движение','мануальная терапия и упражнения')])}</div></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  {ph('rehab','Зал реабилитации с подвесной системой','Зал «Ходьба по небу»','50mm','object-position:30% 60%')}
  {ph('imaging','Центр диагностики','Центр диагностики','50mm')}</div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><h3>Ранняя реабилитация</h3><p class="small">Подвесная система поддерживает вес тела, и пациент учится ходить без страха упасть. Занятия проходят с виртуальной реальностью. Для быстрого восстановления после операции есть программа ERAS.</p></div>
  <div class="card"><h3>Точная диагностика</h3><p class="small">В клинике свой центр лучевой диагностики. С 2024 года она участвует в развитии RadiSpine: программа на основе ИИ измеряет изменения позвоночника на снимках и помогает врачу.</p></div></div>
 <div class="card" style="padding:3.6mm 5mm"><span class="lbl">Врачи</span><h2 style="margin-bottom:0">Кто оперирует</h2></div>
 <div class="doc" style="flex:1">
  {doc('Ким Хён Сон','Главный врач · эндоскопия позвоночника',['Более 25 лет опыта, 10 000+ операций на позвоночнике','Президент корейского общества малоинвазивной хирургии позвоночника (KOMISS)','Премия Parviz Kambin, 2018 год'])}
  {doc('Хо Дон Хва','Ведущий врач · эндоскопия через два прокола',['Более 20 лет опыта, 10 000+ операций на позвоночнике','Работал профессором в клинике Severance в Каннаме и в больнице CHA Bundang','Премия общества ISASS за лучшую научную работу'])}
  {doc('Рю Сын Ёль','Руководитель центра суставов',['3 000+ операций по замене коленного сустава','5 000+ артроскопий','Работал в больнице Сеульского национального университета'])}
  {doc('О Сон Хун','Почётный директор · позвоночник',['Более 40 лет опыта','Бывший профессор нейрохирургии университетов Ёнсе и Ханян','Малоинвазивное лечение пожилых пациентов'])}</div>
 {foot(3,'Источники: портал медтуризма Каннама (данные врачей указаны клиникой), Seoul Shinmun 27.04.2026, Newswire 2024. Проверено 24.12.2026.')}

<section class="sheet" id="s4">
 <div class="card"><span class="lbl">Для пациентов из Казахстана</span><h2>Как проходит лечение</h2>
  <div class="steps" style="margin-top:1mm"><div><b>01</b><h4>Документы</h4><p>Вы передаёте выписки и снимки МРТ, КТ, рентген. SMC переводит их и отправляет в клинику.</p></div><div><b>02</b><h4>Мнение врача</h4><p>Врач изучает снимки и отвечает, нужна ли операция и какая.</p></div><div><b>03</b><h4>План и смета</h4><p>Клиника сообщает план, сроки и предварительную стоимость. Вы решаете, ехать или нет.</p></div><div><b>04</b><h4>Лечение</h4><p>Встреча в аэропорту, обследование, лечение и первые занятия реабилитацией.</p></div><div><b>05</b><h4>Дома</h4><p>Перевод выписки и контрольные снимки в Seoul Medical Center в Алматы.</p></div></div></div>
 <div class="row" style="grid-template-columns:1fr 1.1fr">
  <div class="ph" style="min-height:74mm"><img src="img/room.webp" alt="Палата клиники" style="position:absolute;inset:0;object-position:40% 50%"><span>Палата. Фото: Cheongdam Harrison Hospital</span></div>
  <div class="card"><span class="lbl">Помощь иностранным пациентам</span>{ul([('Координатор','сопровождает от прилёта до отъезда'),('Язык','в клинике говорят на английском и немецком; переводчика на русский можно заказать через службу района Каннам, минимум за неделю'),('Дорога','встреча в аэропорту'),('Жильё','отели-партнёры клиники'),('После','связь с клиникой после выписки'),('Статус','регистрация для приёма иностранных пациентов, партнёр медтуризма Сеула')])}</div></div>
 <div class="card dk"><span class="lbl">Опыт пациента</span><h3 style="font-size:17pt;margin:1.8mm 0 1.2mm">«Меня глубоко впечатлили корейские медицинские технологии»</h3><p class="small">Пациент из России. В октябре 2024 года перенёс эндоскопическую операцию на шейном отделе и через два дня гулял по дворцу Кёнбоккун. Рассказ опубликовала клиника; у каждого восстановление идёт по-своему.</p></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><span class="lbl">Что подготовить</span>{ul([('','МРТ на диске, в формате DICOM; КТ и рентген, если есть'),('','Выписку с диагнозом и списком пройденного лечения'),('','Описание прошлых операций на позвоночнике и суставах'),('','Список лекарств, особенно разжижающих кровь'),('','Сведения об аллергии и хронических болезнях')])}</div>
  <div class="card"><span class="lbl">Въезд в Корею</span>{ul([('30 дней','без визы для граждан Казахстана, не больше 60 дней за 180'),('K-ETA','электронное разрешение нужно оформить до вылета'),('Дольше','если лечение займёт больше 30 дней, нужна виза')])}<p class="small mute" style="margin-top:1.4mm">Данные на декабрь 2026 года. Перед покупкой билетов проверьте правила в консульстве Кореи.</p></div></div>
 <div class="card cta" style="flex:1"><div><span class="lbl" style="color:#cfe3df">Seoul Medical Center</span><h2>Покажите снимки врачам в Сеуле</h2><p>Отправьте МРТ и выписку, мы ответим, какие данные ещё нужны.<br>Алматы: ул. Сатпаева, 90/26 · пр. Гагарина, 93</p></div>
  <div class="c"><a class="btn l" href="https://wa.me/77717999526">WhatsApp +7 771 799 95 26 <span>↗</span></a><a class="btn l" href="tel:+77719333939">Телефон +7 771 933 39 39 <span>↗</span></a></div></div>
 <div class="disc">Имеются противопоказания. Необходима консультация специалиста.</div>
 {foot(4,'<b>Cheongdam Harrison Hospital</b> (청담해리슨병원): 646 Samseong-ro, Gangnam-gu, Seoul. Пн–пт 9:00–18:00, сб 9:00–13:00. Источники: порталы медтуризма Каннама и Сеула, Vegan News 31.10.2024. Проверено 24.12.2026. Фон блока контактов создан с помощью ИИ.')}
</body></html>'''
h0,b0=H.split('</head>');H=h0+'</head>'+re.sub(r'(<[^>]*>)|(?<=\d) (?=\d{3}(?!\d))',lambda m:m.group(1) or '\u00a0',b0)
open(D+'index.html','w').write(H)
