import re,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
css=re.search(r'<style>(.*?)</style>',open(D+'../seoulmed-samsung-cancer-center/print.html').read(),re.S).group(1)
own='''
.hero{background-position:100% 50%!important;background-size:cover!important}.hero h1 small{font-size:17pt!important}
.sheet .card{padding:4.2mm 5mm}
.st td:not(:first-child),.st th:not(:first-child){text-align:right}.st td b{font-weight:500}
.bars.w{grid-template-columns:34mm 1fr 14mm}
.rv{display:grid;grid-template-columns:1fr 1fr;gap:5px}.rv .card{display:flex;flex-direction:column}.rv p{font-size:9.6pt;line-height:1.36}.rv .by{margin-top:auto;padding-top:1.8mm;font-size:8.4pt;color:var(--deep);font-family:var(--mid);font-weight:500}
.sheet#s2 .cols{height:33mm}#s3 .card{padding:3.7mm 5mm}#s5 .bars{gap:2mm 3mm}#s5 .card{padding:3.9mm 5mm}.two{display:grid;grid-template-columns:1fr 1fr;gap:0 6mm}.nar ul.l li i{min-width:22mm}
.res{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:3mm}.res div{border-top:1px solid rgba(255,255,255,.25);padding-top:2mm}.res b{display:block;font-family:var(--eng);font-weight:500;font-size:15pt;line-height:1.05;color:#9fd0cb}.res span{font-size:9.2pt;line-height:1.35;display:block;margin-top:1mm}
.ph.f img{position:absolute;inset:0}
'''
k=css.find('@media screen');css=css[:k]+own+css[k:]
css=css.replace('@page{',"@media screen and (max-width:840px){.rv,.two,.res{grid-template-columns:1fr!important}.rv p{font-size:14.5px}.rv .by{font-size:12.5px}.res span{font-size:14px}.bars.w{grid-template-columns:118px 1fr 48px}.hero{background-position:70% 50%!important}.nar ul.l li i{min-width:92px}}\n@page{",1)
f=lambda v:(f'{v:.1f}' if v!=int(v) else f'{int(v)}').replace('.',',')
def bars(xs,top=(),suf='%',mx=100): return '<div class="bars w">'+''.join(f'<span>{n}</span><div class="t"><i class="{"top" if n in top or not top else ""}" style="width:{v/mx*100:.1f}%"></i></div><em>{f(v)}{suf}</em>' for n,v in xs)+'</div>'
def cols(xs): 
    m=max(v for _,v in xs);return '<div class="cols">'+''.join(f'<div class="{"l" if i==len(xs)-1 else ""}">{f(v)}<i style="height:{v/m*82:.1f}%"></i>{y}</div>' for i,(y,v) in enumerate(xs))+'</div>'
CR='Фото: SNU Bundang Hospital'
ph=lambda n,a,c,h,s='':f'<div class="ph f" style="min-height:{h}"><img src="img/{n}.webp" alt="{a}" style="{s}"><span>{c}. {CR}</span></div>'
ul=lambda xs:'<ul class="l small" style="margin-top:1.8mm">'+''.join(f'<li><i>{a}</i><span>{b}</span></li>' if a else f'<li>{b}</li>' for a,b in xs)+'</ul>'
foot=lambda n,t:f'<div class="foot">{t} <span class="pg" style="float:right">0{n} / 06</span></div></section>'
rv=lambda t,q,b:f'<div class="card"><span class="lbl">{t}</span><p style="margin-top:1.6mm">«{q}»</p><div class="by">{b}</div></div>'
tb=lambda h,rows:'<table class="st"><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{"<b>"+c+"</b>" if i==1 else c}</td>' for i,c in enumerate(r))+'</tr>' for r in rows)+'</table>'
H=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Больница Бундан Сеульского университета — Seoul Medical Center</title>
<meta name="description" content="Лечение болезней сердца, сосудов мозга и рака в больнице Бундан Сеульского национального университета: результаты 2025 года, методы, отзывы и порядок лечения для пациентов из Казахстана.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans+Condensed:wght@300;400;500&family=Fira+Sans+Extra+Condensed:wght@500&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<div class="tool noprint"><span class="t">Брошюра · 6 листов · A4</span><div><a class="btn l" href="bundang-hospital-brochure.pdf" download>Скачать PDF ↓</a><button class="btn" onclick="window.print()">Печать</button></div></div>

<section class="sheet" id="s1">
 <div class="bar"><img src="img/logo.svg" alt="Seoul Medical Center"><div class="m"><span class="pill">Медтуризм</span><span class="pill d">Корея · Соннам</span></div></div>
 <div class="hero"><div><span class="lbl">Сердце · сосуды мозга · онкология</span>
  <h1>Больница Бундан<small>Сеульский национальный университет</small></h1>
  <p class="lead">Университетская клиника рядом с Сеулом. Здесь лечат болезни сердца, сосудов мозга и рак и каждый год открыто публикуют результаты. Seoul Medical Center помогает пациентам из Казахстана получить мнение корейских врачей и организовать лечение.</p></div>
  <div class="glass"><div><b>5-е место</b><span>среди больниц Кореи, Newsweek 2026</span></div><div><b>1 232</b><span>койки в стационаре</span></div><div><b>39</b><span>операционных</span></div><div><b>≈ 5 000</b><span>сотрудников</span></div></div></div>
 <div class="card"><span class="lbl">О больнице</span><h2>Всё лечение в одном месте</h2>
  <p>Больница открылась в 2003 году и сразу работала без бумажных карт. Все врачи видят одни и те же снимки и анализы. В 2013 году открыт отдельный корпус для неврологии и онкологии. Поэтому человека с больным сердцем и опухолью ведут вместе, без переездов между клиниками.</p></div>
 <div class="ph f" style="min-height:20mm;flex:1"><img src="img/atrium.webp" alt="Холл больницы" style="object-position:50% 72%"><span>Холл больницы. {CR}</span></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><span class="lbl">Место в мире по направлениям</span>
   {ul([('46','неврология'),('112','нейрохирургия'),('176','кардиология'),('68','онкология'),('23','урология'),('106','гастроэнтерология')])}</div>
  <div class="card"><span class="lbl">Что в брошюре</span>
   {ul([('Лист 2','Сердце и сосуды, отзыв'),('Лист 3','Инсульт и аневризма, отзыв'),('Лист 4','Онкоцентр: как оперируют'),('Лист 5','Результаты лечения рака, отзывы'),('Лист 6','Порядок лечения для пациентов из Казахстана')])}
   <p class="small mute" style="margin-top:1.4mm">Цифры больницы взяты из её книги результатов, выпуск декабря 2026 года.</p></div></div>
 {foot(1,'Места по направлениям: Newsweek World’s Best Specialized Hospitals 2027. Источники: Newsweek 2026; брошюра больницы на русском, 2025. '+CR+'.')}

<section class="sheet" id="s2">
 <div class="card"><span class="lbl">Кардиоцентр</span><h2>Сердце: от стента до пересадки</h2>
  <p>Кардиологи и кардиохирурги работают одной командой. Они вместе выбирают, что лучше для пациента: вмешательство через сосуд или операция.</p></div>
 <div class="row" style="grid-template-columns:1.15fr 1fr">
  {ph('cathlab','Операционная для вмешательств на сосудах сердца','Вмешательство на сосудах сердца','60mm')}
  <div class="card dk"><span class="lbl">2025 год</span><h3 style="font-size:34pt;margin:2.4mm 0 .6mm">602</h3><p class="small">операции на сердце и аорте, из них 90 срочных</p><h3 style="font-size:34pt;margin:4mm 0 .6mm">2,1%</h3><p class="small">смертность в первые 30 дней после плановых операций на сердце</p></div></div>
 <div class="row nar" style="grid-template-columns:1fr 1fr">
  <div class="card"><span class="lbl">Без большого разреза</span>{ul([('Стент','открывает суженную артерию сердца через сосуд'),('Клапан TAVI','новый аортальный клапан ставят через артерию'),('Абляция','устраняет источник аритмии'),('Стимулятор','кардиостимулятор и дефибриллятор'),('Пороки','закрывают отверстия в перегородке сердца'),('Impella','временный насос поддерживает сердце при сложном стентировании')])}</div>
  <div class="card"><span class="lbl">Операции</span>{ul([('Шунтирование','новый путь для крови, в том числе на работающем сердце'),('Клапаны','восстановление или замена'),('Аорта','операции на грудном и брюшном отделах'),('Пороки','врождённые пороки сердца'),('Робот','операции на сердце с da Vinci'),('Пересадка','пересадка сердца')])}</div></div>
 <div class="row" style="grid-template-columns:1.25fr 1fr">
  <div class="card"><span class="lbl">Операций на сердце и аорте в год</span>{cols([('2016',452),('2017',467),('2018',469),('2019',563),('2020',540),('2021',570),('2022',609),('2023',633),('2024',409),('2025',602)])}<p class="small mute" style="margin-top:2mm">В 2024 году плановых операций было меньше из-за забастовки врачей по всей Корее.</p></div>
  <div class="card"><span class="lbl">Инфаркт: счёт на минуты</span><h3 style="font-size:28pt;margin:2.4mm 0 1mm">64–72 мин</h3><p class="small">проходило в 2025 году от входа в больницу до открытия артерии (медиана по кварталам). Международная норма: до 90 минут.</p><p class="small" style="margin-top:2.4mm">В ноябре 2025 года здесь впервые применили насос Impella: он сутки помогал сердцу пациента во время и после сложного стентирования.</p></div></div>
 <div class="card dk" style="flex:1;display:flex;flex-direction:column;justify-content:center"><span class="lbl">Отзыв · боль в сердце</span><p style="margin-top:1.6mm">«У него резко заболело сердце. Мы не на шутку перепугались и приехали в отделение неотложной помощи клиники… Осмотр папы, диагностика и лечение было проведено в течение часа, может чуть больше.»</p><p class="small" style="margin-top:1.6mm"><b>Киара, Австрия · май 2021</b></p></div>
 {foot(2,'Отзыв: Clinics on Call, сокращён; личный опыт не гарантирует такой же результат. Источники: Outcomes Book 2026 больницы; брошюра на русском 2025; Korea Biomedical Review, 2025. Снимок обработан для чёткости.')}

<section class="sheet" id="s3">
 <div class="card"><span class="lbl">Сосуды мозга</span><h2>Инсульт и аневризма</h2>
  <p>Неврологи, нейрохирурги и врачи-реабилитологи работают в одном центре. По неврологии больница 46-я в мире.</p></div>
 <div class="row" style="grid-template-columns:1fr 1.1fr">
  <div class="card"><span class="lbl">За 2025 год</span>{ul([('1 008','пациентов с острым инсультом'),('742','процедуры на «Гамма-ноже»'),('602','вмешательства на сосудах мозга через прокол'),('414','аневризм закрыли спиралями'),('242','открытые операции при аневризме')])}</div>
  {ph('neuro','Команда нейрохирургов в ангиографической операционной','Вмешательство на сосудах мозга','56mm','object-position:38% 45%')}</div>
 <div class="card"><span class="lbl">Аневризма: слабое место сосуда, которое может разорваться</span>
  <div class="row" style="grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:2.4mm"><div><h3>Спирали</h3><p class="small">Через артерию на ноге или руке врач проводит тонкую трубку и заполняет аневризму платиновыми спиралями. Череп не открывают.</p></div><div><h3>Клипса</h3><p class="small">Хирург открывает доступ и пережимает основание аневризмы зажимом. Подходит, если спирали не удержатся.</p></div><div><h3>Обходной путь</h3><p class="small">Если клипсы мало, хирург соединяет сосуды и пускает кровь в обход больного участка.</p></div></div></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><span class="lbl">Инсульт: удаление тромба</span>{bars([('Сосуд открыт',83.6),('За 90 минут',72.9)])}<p class="small" style="margin-top:2.2mm">Доля пациентов, которым успешно открыли сосуд, и доля тех, кому начали процедуру в первые 90 минут, 2025 год. Для переведённых из больниц-партнёров вторая цифра составила 100%.</p></div>
  <div class="card"><span class="lbl">Через 3 месяца после инсульта</span>{bars([('Обходятся сами',71.9)])}<p class="small" style="margin-top:2.2mm">Столько пациентов 2025 года через 3 месяца сами справлялись с повседневными делами или вернулись к уровню до инсульта. Реабилитацию начинают ещё в больнице.</p></div></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><span class="lbl">С чем едут планово</span>{ul([('','Аневризма, найденная на МРТ или КТ'),('','Сужение сонной артерии'),('','Сосудистые мальформации мозга и спинного мозга'),('','Опухоли мозга, в том числе глубокие'),('','Восстановление после инсульта')])}</div>
  <div class="card dk"><span class="lbl">Признаки инсульта</span><ul class="l small" style="margin-top:1.8mm"><li>Перекосило лицо или опустился угол рта</li><li>Ослабла рука или нога с одной стороны</li><li>Речь стала невнятной</li><li>Резко ухудшилось зрение или равновесие</li></ul><p class="small" style="margin-top:2mm"><b>Сразу звоните 103.</b> Острый инсульт лечат там, где он случился, дорога в Корею отнимет время.</p></div></div>
 <div class="card" style="flex:1;display:flex;flex-direction:column;justify-content:center"><span class="lbl">История пациента · восстановление после тяжёлой травмы</span><p style="margin-top:1.4mm">«Теперь я могу есть без помощи и ходить шаг за шагом. Кажется, что живу новой жизнью.»</p><p class="small" style="margin-top:1.4mm"><b>Энхжин, 19 лет, Монголия · июль 2025.</b> После аварии и нескольких операций в других странах в Бундане восстановили кишечник и брюшную стенку, а врачи-реабилитологи помогли встать на протез.</p></div>
 {foot(3,'История: Rapportian, 2025, перевод с корейского. Источники: Outcomes Book 2026 больницы; Asia Today 22.12.2026; брошюра на русском 2025; Newsweek 2027. Снимок обработан для чёткости.')}

<section class="sheet" id="s4">
 <div class="card"><span class="lbl">Онкоцентр</span><h2>20 центров для разных видов рака</h2>
  <p>Для каждой опухоли есть своя команда. Сложный диагноз врачи разных специальностей обсуждают вместе и предлагают один план.</p>
  <div class="chips"><span>Лёгкое</span><span>Желудок</span><span>Толстая кишка</span><span>Печень</span><span>Поджелудочная и желчные пути</span><span>Пищевод</span><span>Молочная железа</span><span>Гинекология</span><span>Простата, почка, мочевой пузырь</span><span>Щитовидная железа</span><span>Голова и шея</span><span>Мозг</span><span>Позвоночник</span><span>Кости и мышцы</span><span>Рак крови</span><span>Дети</span><span class="d">Химиотерапия</span><span class="d">Пожилые пациенты</span><span class="d">Восстановительная пластика</span><span class="d">Поддержка</span></div></div>
 <div class="row" style="grid-template-columns:1.1fr 1fr">
  <div class="card"><span class="lbl">Операции через проколы, 2025 год</span>{bars([('Лёгкое',98.6),('Желудок',96.9),('Толстая кишка',93.5),('Печень',72.8)])}
   <p class="small" style="margin-top:2.4mm">Доля операций без большого разреза. После них меньше боль и быстрее восстановление. При раке желудка 44% операций делает хирург с роботом.</p></div>
  <div class="card"><span class="lbl">Операций за 2025 год</span>{ul([('1 137','рак молочной железы, из них 717 с сохранением груди'),('1 015','рак лёгкого'),('640','опухоли мозга на «Гамма-ноже», ещё 375 открытых операций'),('525','рак толстой и прямой кишки'),('517','рак желудка')])}</div></div>
 <div class="row" style="grid-template-columns:1fr 1fr;flex:1">
  {ph('robot','Хирург за консолью робота da Vinci','Робот da Vinci','50mm','object-position:40% 50%')}
  {ph('linac','Аппарат лучевой терапии TrueBeam','Лучевая терапия TrueBeam','50mm','object-position:55% 50%')}</div>
 <div class="row" style="grid-template-columns:repeat(3,1fr)">
  <div class="card"><h3>Лёгкое: робот снизу</h3><p class="small">Инструменты вводят под рёбрами, а не между ними. Межрёберные нервы не задевают, поэтому ниже риск долгой боли. Метод с 2022 года проверили на 102 пациентах.</p></div>
  <div class="card"><h3>Прямая кишка: без стомы</h3><p class="small">В 96,2% операций при раке прямой кишки в 2025 году врачи сохранили естественный выход кишечника.</p></div>
  <div class="card"><h3>«Гамма-нож»: без разреза</h3><p class="small">192 тонких луча сходятся в опухоли мозга. Лечение проходит под местной анестезией, обычно за один день.</p></div></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card dk"><h3>Проколы не хуже разреза</h3><p class="small">Врачи больницы участвовали в большом исследовании COREAN при раке прямой кишки. Выживаемость после операций через проколы и через разрез не различалась.</p></div>
  <div class="card dk"><h3>Обычная жизнь через 7 недель</h3><p class="small">После операции через проколы при раке толстой кишки пациенты возвращались к прежнему качеству жизни в среднем за 6,4 недели.</p></div></div>
 {foot(4,'Источники: Outcomes Book 2026 больницы (данные 2025 года), сайт онкоцентра, брошюра на русском 2025, Journal of Robotic Surgery 2026, Colorectal Disease 2025. Снимки обработаны для чёткости.')}

<section class="sheet" id="s5">
 <div class="card"><span class="lbl">Результаты лечения рака</span><h2>Сколько пациентов живы через 5 лет</h2>
  <p>Больница показывает результаты по стадиям. Чем раньше найдена опухоль, тем выше цифра.</p></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><h3>Рак лёгкого</h3><p class="small mute">После операции, 2003–2020</p>{bars([('Стадия 1A',90),('Стадия 1B',78),('Стадия 2A',69),('Стадия 2B',61),('Стадия 3A',55),('Стадия 3B',38)])}<p class="small" style="margin-top:2.2mm">Смертность в первые 30 дней после операции: 0,2% в 2025 году.</p></div>
  <div class="card"><h3>Рак желудка</h3><p class="small mute">После операции, 2003–2020</p>{bars([('Стадия 1A',92.8),('Стадия 1B',87.6),('Стадия 2',83.1),('Стадия 3A',67.8),('Стадия 3B',55.4),('Стадия 3C',36.2)])}<p class="small" style="margin-top:2.2mm">Смертность в первые 30 дней после операции: 0% с 2022 по 2025 год.</p></div></div>
 <div class="row" style="grid-template-columns:1fr 1fr">
  <div class="card"><h3>Рак толстой кишки</h3><p class="small mute">После операции, 2018–2020</p>{bars([('Стадия 1',95.5),('Стадия 2',85.3),('Стадия 3',79.9),('Стадия 4*',59.5)])}</div>
  <div class="card"><h3>Рак прямой кишки</h3><p class="small mute">После операции, 2018–2020, без облучения до неё</p>{bars([('Стадия 1',96.4),('Стадия 2',91.5),('Стадия 3',81.5),('Стадия 4',51.9)])}</div></div>
 <div class="card"><span class="lbl">Сравнение со странами, все стадии, 5 лет</span>
  {tb(['Вид рака','Бундан','Корея','Япония','США','Канада'],[('Толстая кишка','78,5%','71,8%','67,8%','64,9%','67,0%'),('Прямая кишка','84,1%','71,1%','64,8%','64,1%','66,8%')])}
  <p class="small" style="margin-top:2.2mm"><b>Рак простаты: 99,3%</b> пациентов живы через 5 лет после операции с роботом.</p></div>
 <div class="card dk"><span class="lbl">Как читать эти цифры</span><ul class="l small" style="margin-top:1.6mm"><li>Это средние данные по пациентам, которым сделали операцию. Они не предсказывают результат одного человека.</li><li>В данных по странам есть и те, кого не оперировали, и годы другие (2000–2014). Поэтому сравнение приблизительное.</li><li>Личный прогноз врач даёт после изучения документов.</li></ul></div>
 <div class="rv" style="flex:1">
  {rv('Отзыв · рак поджелудочной железы','Здесь врачи предлагают несколько вариантов и вместе с пациентом выбирают оптимальный. Условия в больнице просто отличные, все современное и технологичное, а врачи и медсестры – внимательные и заботливые.','Павел, Россия · апрель 2021')}
  {rv('Отзыв · рак кишечника','В больнице Бундан брата оперативно обследовали, провели операцию. Сейчас он проходит дополнительное лечение рака, но в целом, чувствует себя намного лучше.','Вильям, Россия · август 2021')}</div>
 {foot(5,'Отзывы: Clinics on Call, сокращены; личный опыт не гарантирует такой же результат. * Если удалось удалить и опухоль, и метастазы. Источники: Outcomes Book 2026 больницы; по странам — CONCORD-3, Lancet 2018; простата — брошюра больницы 2025.')}

<section class="sheet" id="s6">
 <div class="card"><span class="lbl">Для пациентов из Казахстана</span><h2>Как проходит лечение</h2>
  <div class="steps" style="margin-top:0"><div><b>01</b><h4>Документы</h4><p>Вы передаёте выписки и снимки. SMC переводит их и отправляет в больницу.</p></div><div><b>02</b><h4>Мнение врача</h4><p>Врач отвечает письменно или по видеосвязи. На ней нужен местный врач.</p></div><div><b>03</b><h4>План и смета</h4><p>Больница сообщает методы, сроки и предварительную стоимость. Вы решаете, ехать или нет.</p></div><div><b>04</b><h4>Лечение</h4><p>Обследование, консилиум и лечение. Переводчик на русский по запросу.</p></div><div><b>05</b><h4>Дома</h4><p>Перевод выписки, контрольные МРТ и КТ в Seoul Medical Center в Алматы.</p></div></div></div>
 <div class="row" style="grid-template-columns:1.12fr 1fr">
  <div class="card"><span class="lbl">Международный центр</span>{ul([('Врач','кардиолог Сергей Ким, окончил медуниверситет в Санкт-Петербурге'),('Язык','координатор на русском и телефон для срочной связи'),('Ответ','83% запросов в 2025 году получили план лечения за 24 часа, в рабочие дни'),('Видео','консультация из Казахстана до поездки'),('Жильё','отели в 6–7 км от больницы, есть и в Сеуле'),('Оплата','банковские карты; помощь с международной страховкой')])}</div>
  {ph('room','Палата повышенной комфортности','Палата','72mm')}</div>
 <div class="row" style="grid-template-columns:1.12fr 1fr">
  <div class="card"><span class="lbl">Что подготовить</span>{ul([('','Выписку с диагнозом и списком лечения'),('Сердце','ЭКГ, УЗИ сердца, запись коронарографии'),('Мозг','МРТ и КТ сосудов головы и шеи'),('Рак','гистология, КТ, МРТ, ПЭТ-КТ на диске (DICOM)'),('','Список лекарств и аллергий')])}</div>
  <div class="card"><span class="lbl">Въезд в Корею</span>{ul([('30 дней','без визы, не больше 60 дней за 180'),('K-ETA','оформить до вылета'),('Дольше','нужна виза')])}<p class="small mute" style="margin-top:1mm">Декабрь 2026 года. Проверьте правила в консульстве Кореи.</p></div></div>
 <div class="card cta" style="flex:1"><div><span class="lbl" style="color:#cfe3df">Seoul Medical Center</span><h2>Узнайте мнение врачей из Кореи</h2><p>Алматы: ул. Сатпаева, 90/26 · пр. Гагарина, 93</p></div>
  <div class="c"><a class="btn l" href="https://wa.me/77717999526">WhatsApp +7 771 799 95 26 <span>↗</span></a><a class="btn l" href="tel:+77719333939">Телефон +7 771 933 39 39 <span>↗</span></a></div></div>
 <div class="disc">Имеются противопоказания. Необходима консультация специалиста.</div>
 {foot(6,'<b>SNU Bundang Hospital</b> (분당서울대학교병원): 82 Gumi-ro 173beon-gil, Bundang-gu, Seongnam. Проверено 24.12.2026. Фон контактов: ИИ.')}
</body></html>'''
h0,b0=H.split('</head>');H=h0+'</head>'+re.sub(r'(<[^>]*>)|(?<=\d) (?=\d{3}(?!\d))',lambda m:m.group(1) or '\u00a0',b0)
open(D+'print.html','w').write(H)
