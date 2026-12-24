"""Делает страницы сайта (index.html) из печатных версий (print.html)."""
import re,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
CSS='''
main{display:block}.sheet{width:auto!important;height:auto!important;min-height:0;margin:0!important;padding:0!important;overflow:visible!important;background:none!important;border-radius:0!important}
main{width:210mm;margin:0 auto;padding:16px 0 28px;display:flex;flex-direction:column;gap:5px}
.sheet{scroll-margin-top:56px}
.bc{font-size:9.4pt;color:var(--mute);padding:1mm 1mm 2mm}.bc b{color:var(--ink);font-family:var(--mid);font-weight:500}
.nav{position:sticky;top:0;z-index:9;display:flex;gap:4px;overflow-x:auto;background:var(--bg);padding:6px 0;scrollbar-width:none}.nav::-webkit-scrollbar{display:none}
.nav a{flex:none;background:#fff;color:var(--ink);text-decoration:none;border-radius:6px;padding:2mm 3.2mm;font-family:var(--mid);font-weight:500;font-size:9pt;line-height:1.2}.nav a:hover,.nav a:focus-visible{background:var(--ink);color:#fff}
.note{font-size:8pt;line-height:1.35;color:var(--mute);padding:0 1mm}
.src{font-size:8pt;line-height:1.45;color:var(--mute);padding:1mm}.src summary{cursor:pointer;font-family:var(--mid);font-weight:500}.src p{margin-top:1.4mm;max-width:170mm}
.sheet>.ph.f,.sheet .row>.ph.f{min-height:52mm!important}.sheet>.cta{min-height:58mm}
@media (min-width:841px){.one ul.l{columns:2;column-gap:8mm}.one ul.l li{break-inside:avoid}}
@media (min-width:1000px){main{zoom:1.25}}@media (min-width:1240px){main{zoom:1.5}}
@media (max-width:840px){main{width:auto;padding:10px;gap:5px}.sheet{gap:5px}.bc{font-size:13px}.nav a{font-size:13.5px;padding:10px 13px}.note,.src{font-size:12px}.src p{max-width:none}}
'''
P={
'seoulmed-bundang-hospital':dict(bc=('Корея','Больница Бундан'),nav=['О больнице','Сердце','Мозг и сосуды','Онкоцентр','Результаты лечения рака','Как поехать на лечение'],
 notes={5:'* Если удалось удалить и опухоль, и метастазы.'},
 src='Данные больницы: Outcomes Book 2026 и материалы Международного центра. Рейтинги: Newsweek World’s Best Hospitals 2026 и World’s Best Specialized Hospitals 2027. Выживаемость по странам: CONCORD-3, Lancet 2018. Исследования: Journal of Robotic Surgery 2026, Colorectal Disease 2025. Отзывы: Clinics on Call (сокращены) и Rapportian, 2025 (перевод с корейского); личный опыт не гарантирует такой же результат. Фото: SNU Bundang Hospital. Адрес: 82 Gumi-ro 173beon-gil, Bundang-gu, Seongnam, Корея. Данные на декабрь 2026 года.',
 rep=[]),
'seoulmed-harrison-hospital':dict(bc=('Корея','Клиника Чхондам Харрисон'),nav=['О клинике','Операции на позвоночнике','Суставы, реабилитация, врачи','Как поехать на лечение'],
 notes={1:'* Август 2023 – апрель 2024, данные клиники.'},
 src='Данные клиники: порталы медицинского туризма Сеула и района Каннам, сообщения клиники 2024–2026 годов. Исследование: Scientific Reports, 2024. Отзыв опубликован клиникой в октябре 2024 года; личный опыт не гарантирует такой же результат. Фото: Cheongdam Harrison Hospital. Рисунок позвоночника создан с помощью ИИ. Адрес: 646 Samseong-ro, Gangnam-gu, Seoul. Данные на декабрь 2026 года.',rep=[]),
'seoulmed-samsung-cancer-center':dict(bc=('Корея','Онкоцентр Samsung'),nav=['О клинике','Как устроен центр','Результаты лечения','Направления','Урология, гинекология, мозг, кровь','Протонная терапия','Новые методы','Как поехать на лечение'],
 notes={1:'* Newsweek World’s Best Specialized Hospitals 2027.',4:'Проценты справа вверху: 5-летняя относительная выживаемость, 2019–2023. Малоинвазивные операции делают через проколы и небольшие разрезы, в том числе с роботом.',5:'Проценты справа вверху: 5-летняя относительная выживаемость, 2019–2023; для сарком — доля живых через 5 лет после операции. ГИСТ — гастроинтестинальная стромальная опухоль.'},
 src='Данные клиники: SCCC Outcomes Book 2026 и материалы Samsung Medical Center, 2026. Сравнение по странам: Корейский онкорегистр, 2026; SEER, 2024. Побочные действия протонной терапии: Kim et al., Cancers, 2021. Фото: Samsung Medical Center. Часть иллюстраций создана с помощью ИИ. Адрес: 81 Irwon-ro, Gangnam-gu, Seoul. Данные на декабрь 2026 года.',
 rep=[('обобщённые данные о методе из книги клиники','обобщённые данные о методе')]),
'seoulmed-zjch-heavy-ion':dict(bc=('Китай','Zhejiang Cancer Hospital'),nav=['О клинике','Как работает метод','Что лечат','Результаты и запись'],
 notes={1:'* Данные центра на 22.10.2026.'},
 src='Данные клиники: Zhejiang Cancer Hospital, Quick Facts 2025. Новости центра: Hangzhou Daily, Hangzhou News, eHangzhou, Dushi Kuaibao, NBD, «Ханчжоу Цзунхэ», 2025–2026; haodf.com. Протоколы лечения: Gunma University, J-CROS, Шанхайский центр протонной и ионной терапии. Часть иллюстраций создана с помощью ИИ, схема центра — по рисунку клиники. Адрес: No.1 East Banshan Road, Hangzhou, 310022. Данные на декабрь 2026 года.',
 rep=[('Пример на листе 4:','Пример ниже:')]),
}
for d,c in P.items():
    s=open(R+d+'/print.html').read()
    s=re.sub(r'@page\{[^}]*\}','',s)
    s=re.sub(r'<div class="tool.*?(?=<section)','',s,count=1,flags=re.S)
    s=re.sub(r'<div class="bar">.*?</div>\s*</div>','',s,count=1,flags=re.S)
    n=[0]
    def foot(m):
        n[0]+=1; t=c['notes'].get(n[0]); return f'<p class="note">{t}</p>' if t else ''
    s=re.sub(r'<div class="foot">.*?</div>',foot,s,flags=re.S)
    assert n[0]==len(re.findall('<section',s))==len(c['nav']),(d,n[0])
    # содержание «Лист N» — теперь меню сверху, карточку убираем
    m=re.search(r'<div class="card"><span class="lbl">Что в брошюре</span>.*?</ul>\s*(?:<p[^>]*>[^<]*</p>)?</div>',s,re.S)
    if m:
        tail=re.search(r'<div class="row" style="[^"]*">(?=(?:(?!<div class="row").)*?Что в брошюре)',s[:m.end()],re.S)
        s=s[:m.start()]+s[m.end():]
        if tail: s=s[:tail.start()]+'<div class="row one" style="grid-template-columns:1fr">'+s[tail.end():]
    for a,b in c['rep']:
        if a in s: s=s.replace(a,b)
        else: print('нет:',d,a[:50])
    s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    s=re.sub(r' ?Рисунок: ИИ\.| · Иллюстрация: ИИ|\. Иллюстрация: ИИ(?=<)','',s)
    s=re.sub(r'(Направления) · часть \d',r'\1',s)
    nav='<nav class="nav" aria-label="Разделы страницы">'+''.join(f'<a href="#s{i+1}">{t}</a>' for i,t in enumerate(c['nav']))+'</nav>'
    s=s.replace('</style>',CSS+'</style>',1)
    s=s.replace('<section',f'<main><div class="bc">Медтуризм / {c["bc"][0]} / <b>{c["bc"][1]}</b></div>\n<section',1)
    i=s.index('</section>') # меню сразу после первого блока, чтобы липло при прокрутке
    k=s.index('<section'); s=s[:k]+nav+'\n'+s[k:]
    s=s.replace('</body>',f'<details class="src"><summary>Источники и примечания</summary><p>{c["src"]}</p></details>\n</main></body>')
    open(R+d+'/index.html','w').write(s)
    b=s.split('</style>')[-1]
    print(d,len(b),'остатки:',re.findall(r'[^<>]{0,30}(?:рошюр|\b[Лл]ист(?:ах|е|ы|а)? \d|\d\d / 0\d)[^<>]{0,30}',b))
