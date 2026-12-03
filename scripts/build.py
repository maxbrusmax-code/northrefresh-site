"""Build dependency-free GitHub Pages pages from shared components."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
VERSION = '20261202-team-offer'
NAV = [('/#result', 'Результат'), ('/kak-my-rabotaem/', 'Как работаем'), ('/programma/', 'Программа'), ('/podbor-eksperta/', 'Эксперт'), ('/#price', 'Бюджет')]

def header(path):
    links = ''.join(f'<a href="{url}"'+(' aria-current="page"' if url == path else '')+f'>{name}</a>' for url, name in NAV)
    return f'''<a class="skip-link" href="#content">Перейти к содержанию</a>
<header class="site-header"><div class="container header-inner">
<a class="brand" href="/" aria-label="North Refresh — главная"><span class="brand-mark" aria-hidden="true">NR</span><span>North Refresh</span></a>
<nav id="site-nav" class="site-nav" aria-label="Основная навигация">{links}<a class="nav-contact" href="/kontakty/">Контакты</a></nav>
<a class="header-action" href="#contact">Обсудить задачу <span aria-hidden="true">↗</span></a>
<button class="menu-toggle" type="button" aria-controls="site-nav" aria-label="Открыть меню" aria-expanded="false"><span></span></button>
</div></header>'''

def footer():
    return '''<footer class="site-footer"><div class="container footer-grid">
<div><a class="brand" href="/"><span class="brand-mark" aria-hidden="true">NR</span><span>North Refresh</span></a><p>Выездные стратегические сессии <br>для собственников и управленческих команд.</p></div>
<nav aria-label="Навигация в подвале"><a href="/kak-my-rabotaem/">Как мы работаем</a><a href="/programma/">Программа и результаты</a><a href="/podbor-eksperta/">Подбор эксперта</a><a href="/kontakty/">Контакты</a></nav>
<div class="footer-contact"><a href="#contact">Обсудить задачу</a><p>Ленинградская область и Карелия. <br>Площадку выбираем под задачу команды.</p></div>
</div><div class="container footer-bottom"><span>© North Refresh, 2026</span><span>Подготовка · Сессия · План исполнения</span></div></footer>'''

def contact(compact=False):
    content = '''<section class="section contact-section" id="contact" aria-labelledby="contact-title"><div class="container contact-grid">
<div><p class="eyebrow light">Первый разговор</p><h2 id="contact-title">Обсудим задачу <br>вашей команды.</h2><p class="contact-lead">Расскажите о задаче и составе команды. Предложим программу и рассчитаем бюджет.</p></div>
<form id="contact-form" class="contact-form" action="https://formspree.io/f/moeangbe" method="post">
<h3>Оставьте контакт</h3><p class="form-intro">Уточним, какое решение нужно команде, кто должен участвовать и какой формат подойдёт.</p>
<div class="honeypot" aria-hidden="true"><label for="website">Оставьте это поле пустым</label><input id="website" name="_gotcha" type="text" tabindex="-1" autocomplete="off"></div>
<div class="form-row"><label for="name">Имя <span>*</span><input id="name" name="name" autocomplete="name" placeholder="Как к вам обращаться" required maxlength="120"></label><label for="company">Компания<input id="company" name="company" autocomplete="organization" placeholder="Название компании" maxlength="180"></label></div>
<label for="contact-detail">Email, телефон или Telegram <span>*</span><input id="contact-detail" name="contact" autocomplete="off" placeholder="Удобный способ связи" required minlength="5" maxlength="180" aria-describedby="contact-hint"></label><p class="field-hint" id="contact-hint">Достаточно одного контакта.</p>
<label for="task">Коротко о задаче <span class="optional">необязательно</span><textarea id="task" name="task" rows="3" placeholder="Какое решение команда откладывает?" maxlength="4000"></textarea></label>
<p class="form-privacy">Контактные данные используем для ответа на запрос.</p>
<button class="button button-primary button-full" type="submit">Обсудить задачу <span aria-hidden="true">↗</span></button>
<p class="form-note" id="form-note" role="status" aria-live="polite">Обязательные поля — имя и контакт.</p>
<noscript><p class="form-note">После отправки откроется страница подтверждения заявки.</p></noscript>
</form></div></section>'''
    if compact:
        content = content.replace('Обсудим задачу <br>вашей команды.', 'Первый разговор')
    return content

def heading(kicker, title, lead=''):
    return f'<div class="section-heading"><p class="eyebrow">{kicker}</p><div><h2>{title}</h2>'+(f'<p class="section-lead">{lead}</p>' if lead else '')+'</div></div>'

def pagehero(kicker, title, lead, aside=''):
    return f'<section class="container page-hero"><p class="breadcrumb"><a href="/">Главная</a><span aria-hidden="true"> / </span>{kicker}</p><p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="page-lead">{lead}</p><div class="hero-actions"><a class="button button-primary" href="#contact">Обсудить задачу <span aria-hidden="true">↗</span></a>{aside}</div></section>'

def write(path, title, description, content):
    # Plain-text actions avoid emoji arrow rendering in Safari/iOS.
    content = content.replace(' <span aria-hidden="true">↗</span>', '').replace(' <span aria-hidden="true">→</span>', '')
    schema = {'@context':'https://schema.org', '@graph':[{'@type':'Organization','@id':'https://northrefresh.ru/#organization','name':'North Refresh','url':'https://northrefresh.ru/'}, {'@type':'WebPage','name':title,'url':'https://northrefresh.ru'+path,'inLanguage':'ru-RU','publisher':{'@id':'https://northrefresh.ru/#organization'}}]}
    if path == '/':
        schema['@graph'].append({'@type':'Service', '@id':'https://northrefresh.ru/#service', 'name':'Выездные стратегические сессии для управленческих команд', 'serviceType':'Организация и проведение выездных стратегических сессий', 'description':description, 'url':'https://northrefresh.ru/', 'provider':{'@id':'https://northrefresh.ru/#organization'}, 'areaServed':[{'@type':'AdministrativeArea','name':'Ленинградская область'},{'@type':'AdministrativeArea','name':'Республика Карелия'}]})
    elif path != '/404/':
        schema['@graph'].append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Главная','item':'https://northrefresh.ru/'},{'@type':'ListItem','position':2,'name':title,'item':'https://northrefresh.ru'+path}]})
    html = f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | North Refresh</title><meta name="description" content="{description}"><meta name="theme-color" content="#173d31">
<link rel="canonical" href="https://northrefresh.ru{path}"><link rel="icon" href="/favicon.svg?v={VERSION}" type="image/svg+xml" sizes="any">
<meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:site_name" content="North Refresh"><meta property="og:title" content="{title}"><meta property="og:description" content="{description}"><meta property="og:url" content="https://northrefresh.ru{path}"><meta property="og:image" content="https://northrefresh.ru/north-real-fog.webp">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{description}"><meta name="twitter:image" content="https://northrefresh.ru/north-real-fog.webp">
<link rel="preload" href="/fonts/manrope-cyrillic.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/cormorant-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css?v={VERSION}"><script defer src="/site.js?v={VERSION}"></script><script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script></head>
<body>{header(path)}<main id="content">{content}</main>{footer()}</body></html>'''
    html = html.replace(' <span aria-hidden="true">↗</span>', '').replace(' <span aria-hidden="true">→</span>', '')
    if path == '/404/':
        html = html.replace('href="#contact"', 'href="/#contact"').replace('</head>', '<meta name="robots" content="noindex,follow"></head>')
    dest = ROOT / path.strip('/') / 'index.html' if path != '/' else ROOT / 'index.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html)

HOME = '''
<section class="container hero home-hero" id="top" aria-labelledby="hero-title">
<div class="hero-copy"><p class="eyebrow">North Refresh · выездные стратегические сессии</p><h1 id="hero-title">Помогите команде принять решения, которые она откладывает.</h1><p class="hero-lead">Если важные вопросы снова возвращаются к собственнику, соберите руководителей на стратегическую сессию. Команда согласует, кто за что отвечает, и составит план на 90 дней.</p><div class="hero-actions"><a class="button button-primary" href="#contact">Обсудить задачу</a></div><p class="hero-note">Однодневные сессии в Санкт-Петербурге. Выезды в Ленинградскую область и Карелию.</p></div>
<figure class="home-hero-image"><img src="/north-real-hero.webp" alt="Северное озеро и сосновый лес на закате" width="1200" height="1800" fetchpriority="high"></figure>
</section>
<section class="section home-about" id="about"><div class="container product-grid"><div><p class="eyebrow">Что такое North Refresh</p><h2>Сессия и весь выезд <br>в одном проекте.</h2><p class="section-lead">Выездная стратегическая сессия под ключ: готовим программу, подбираем ведущего, организуем площадку, проживание, питание и транспорт.</p><p>Фасилитатор помогает руководителям обсудить разногласия, выбрать приоритеты и закрепить ответственность. За подготовку, площадку и поездку отвечает один продюсер.</p><a class="text-link" href="/kak-my-rabotaem/">Как организуем работу</a></div><div class="home-situations"><h3>Когда это нужно</h3><ul><li>У руководителей разные приоритеты, а ресурсы общие.</li><li>Важное решение откладывается от совещания к совещанию.</li><li>Задачи переходят между отделами без ответственного за результат.</li><li>Предстоят изменения, для которых нужен согласованный план.</li></ul></div></div></section>
<section class="section result-section" id="result"><div class="container">'''+heading('Результат для компании', 'С чем команда возвращается <br>в работу')+'''
<div class="result-grid"><article><h3>Приоритеты</h3><p>Какие задачи команда берёт в работу в первую очередь.</p></article><article><h3>Решения</h3><p>О чём договорились и что решили изменить.</p></article><article><h3>План действий</h3><p>Кто за что отвечает, что делает и к какому сроку.</p></article></div><div class="section-tail"><p>Посмотрите, как выглядят решения, ответственные и сроки в итоговом плане.</p><a class="text-link" href="/programma/#roadmap">Посмотреть пример итогов</a></div></div></section>
<section class="section" id="process"><div class="container">'''+heading('Как работаем', 'Как проходит <br>стратегическая сессия')+'''
<ol class="process-list"><li><span class="number">01</span><h3>Разбираем запрос</h3><p>Уточняем вопрос, участников и данные для решения.</p></li><li><span class="number">02</span><h3>Готовим сессию</h3><p>Согласуем специалиста, программу и ожидаемый результат.</p></li><li><span class="number">03</span><h3>Проводим выезд</h3><p>Эксперт проводит групповые упражнения и разбор ситуаций. Команда обсуждает решения.</p></li><li><span class="number">04</span><h3>Фиксируем действия</h3><p>Передаём итоги и план. Через 30 дней проверяем первые шаги по итогам трёхдневного выезда.</p></li></ol><div class="section-tail"><p>Задачу, специалиста, программу и состав результатов согласуем с вами до выезда.</p><a class="text-link" href="/podbor-eksperta/">Как выбираем эксперта</a></div></div></section>
<section class="section budget-section home-budget" id="price"><div class="container budget-grid">
<div><p class="eyebrow">Формат и стоимость</p><h2>Бюджет на всю команду</h2><p class="section-lead">Трёхдневный выезд: подготовка и эксперт, рабочая площадка, проживание, питание, транспорт и координация. Одна контрольная встреча через 30 дней включена.</p><a class="text-link" href="/kak-my-rabotaem/#scope">Что входит в выезд</a><img class="budget-landscape" src="/north-real-fog.webp" alt="Туман над лесом и озером на Севере" loading="lazy" width="1200" height="800"></div>
<div class="budget-card"><p class="eyebrow">Ориентиры за проект</p><p class="budget-base">3 дня · 2 ночи</p>
<dl class="team-prices" aria-label="Ориентировочная стоимость выезда за команду"><div><dt>12 участников</dt><dd>1,44&nbsp;млн&nbsp;₽</dd></div><div><dt>18 участников</dt><dd>1,80&nbsp;млн&nbsp;₽</dd></div><div><dt>24 участника</dt><dd>1,92&nbsp;млн&nbsp;₽</dd></div></dl>
<p>Точный бюджет зависит от задачи, дат и площадки. Фиксируем сумму в предложении до подтверждения выезда.</p>
<a class="button button-primary button-full" href="#contact">Обсудить задачу и бюджет</a>
<p class="sample-link"><a class="text-link" href="/materials/north-refresh-plan-90-days.pdf" download>Скачать образец итогов (PDF)</a></p>
</div></div>
<div class="container"><aside class="one-day-offer" aria-label="Однодневная стратегическая сессия"><div><p class="eyebrow">Если вопрос один</p><h3>Однодневная стратегическая сессия в Санкт-Петербурге</h3><p>Для 8–12 руководителей: интервью перед встречей, рабочая сессия, протокол решений, план на 90 дней и контрольный созвон. Смету рассчитываем под задачу.</p></div><a class="text-link" href="#contact">Обсудить однодневный формат</a></aside></div>
</section>
<section class="section faq-section" id="faq"><div class="container faq-grid"><div><p class="eyebrow">Перед первым разговором</p><h2>Вопросы о формате <br>и подготовке.</h2></div><div class="faq-list">
<details><summary>Сколько стоит стратегическая сессия?</summary><p>Трёхдневный выезд на 12–24 участника ориентировочно стоит от 1,44 до 1,92 млн ₽ за команду. Однодневную сессию в Санкт-Петербурге рассчитываем отдельно: бюджет зависит от задачи, числа интервью и площадки.</p></details>
<details><summary>Можно приехать небольшой командой?</summary><p>Да. Состав зависит от того, кто принимает и исполняет решения. Для команды меньше 12 человек подготовим отдельную программу и смету.</p></details>
<details><summary>Кто работает с командой?</summary><p>После разбора задачи предложим эксперта. Его опыт, подход и роль согласуем с вами до подтверждения программы.</p></details>
<details><summary>Как работать с конфиденциальными данными?</summary><p>До передачи материалов согласуем условия конфиденциальности, доступ к данным и порядок фиксации и хранения результатов.</p></details>
<details><summary>Что происходит после выезда?</summary><p>Передаём протокол решений и план на 90 дней. В трёхдневный выезд включена одна контрольная встреча через 30 дней. На ней проверяем первые действия и разбираем препятствия. Дальнейшее сопровождение согласуем отдельно.</p></details>
</div></div></section>'''+contact()

PROCESS = pagehero('Как мы работаем', 'Организация стратегической <br>сессии под ключ', 'До встречи согласуем задачу, фасилитатора, программу и ожидаемый результат. Проводим однодневные сессии в Санкт-Петербурге и выездные в Ленинградской области и Карелии.')+'''
<section class="section section-topless"><div class="container steps-detail">
<article><div><span class="number">01 / ДИАГНОСТИКА</span><h2>Определить задачу</h2></div><div><p>На первой встрече обсудим задачу компании, состав команды и ожидаемый результат. На этой основе предложим программу и площадку.</p><ul><li>Ожидаемый результат и границы вопроса.</li><li>Участники, их полномочия и разные позиции.</li><li>Исходные данные и ограничения по ресурсам.</li></ul><p class="step-output"><strong>На выходе:</strong> задача сессии и список материалов для подготовки.</p></div></article>
<article><div><span class="number">02 / ПРОЕКТИРОВАНИЕ</span><h2>Собрать программу</h2></div><div><p>Подбираем эксперта и включаем в программу упражнения и разборы ваших управленческих ситуаций.</p><p>Длительность выбираем после разбора запроса: учитываем число вопросов, состав команды и объём совместной работы. В трёхдневной программе есть время разобрать ситуации, отработать инструменты и согласовать действия. Для более узкой задачи предложим другой объём работы.</p><p class="step-output"><strong>На выходе:</strong> предложенный эксперт, программа, состав результатов и предварительная смета.</p><a class="text-link" href="/podbor-eksperta/">Порядок подбора эксперта <span aria-hidden="true">→</span></a></div></article>
<article><div><span class="number">03 / ПОДГОТОВКА</span><h2>Подготовить команду</h2></div><div><p>Согласуем необходимые интервью, материалы и данные компании. Уточняем вопросы, по которым позиции участников различаются, и правила работы с конфиденциальной информацией.</p><p>Продюсер согласует площадку, логистику, размещение, питание и график. Полный состав проекта фиксируем в предложении.</p><p class="step-output"><strong>На выходе:</strong> материалы для сессии, подробная программа и подтверждённые организационные условия.</p></div></article>
<article><div><span class="number">04 / СЕССИЯ</span><h2>Принять решения</h2></div><div><p>Эксперт проводит групповые упражнения, разбор управленческих ситуаций и совместное обсуждение. Участники пробуют инструменты управления на своих задачах и фиксируют договорённости.</p><p>Обсуждаем, что изменить в работе команды, кто отвечает за первые шаги и как отслеживать их выполнение.</p><p class="step-output"><strong>На выходе:</strong> выбранные приоритеты, протокол решений и план действий.</p></div></article>
<article><div><span class="number">05 / ПОСЛЕ ВЫЕЗДА</span><h2>Проверить исполнение</h2></div><div><p>Оформляем и передаём протокол решений и план на 90 дней. Через 30 дней после трёхдневного выезда встречаемся с командой: проверяем первые действия, обсуждаем препятствия и уточняем следующие шаги.</p><p>Эта встреча входит в бюджет выезда. Дополнительные встречи согласуем отдельно.</p><p class="step-output"><strong>На выходе:</strong> сверка первых результатов и уточнённый план.</p></div></article>
</div></section>
<section class="section result-section" id="scope"><div class="container">'''+heading('Состав проекта', 'Что согласуем <br>до подтверждения')+'''
<div class="scope-grid"><article><h3>Содержательная работа</h3><ul><li>Диагностика запроса и объём подготовки.</li><li>Программа и эксперт по задаче команды.</li><li>Проведение рабочих сессий.</li><li>Протокол решений и план исполнения.</li><li>Одна контрольная встреча через 30 дней. Дополнительное сопровождение по согласованию.</li></ul></article><article><h3>Организация выезда</h3><ul><li>Площадка и закрытое рабочее пространство.</li><li>Проживание и тип размещения.</li><li>Питание и перерывы между сессиями.</li><li>Материалы, оборудование и координация.</li><li>Логистика команды и расписание поездки.</li></ul></article></div><div class="scope-note"><strong>Выезд под ключ. Логистика включена в стоимость.</strong><p>Организуем транспорт и согласуем расписание поездки. Подготовку, проведение, проживание, питание и логистику собираем в один проект.</p></div></div></section>
<section class="section"><div class="container responsibility-grid"><div><p class="eyebrow">Ответственность</p><h2>У каждой части <br>есть ответственный</h2></div><div><article><h3>Продюсер North Refresh</h3><p>Координирует проект, площадку, транспорт, проживание и питание. Следит за графиком подготовки и проведения.</p></article><article><h3>Эксперт стратегической сессии</h3><p>Готовит программу, проводит групповые упражнения и разборы ситуаций. Помогает команде освоить инструменты управления и оформить договорённости.</p></article><article><h3>Заказчик и управленческая команда</h3><p>Предоставляют исходные данные, принимают решения в рамках своих полномочий и выполняют согласованный план.</p></article></div></div></section>'''+contact()

EXPERT = pagehero('Подбор эксперта', 'Фасилитатор для <br>стратегической сессии', 'Подбираем ведущего с опытом работы с управленческими командами. Фасилитатор ведёт обсуждение, помогает зафиксировать решения и не решает за команду. До встречи знакомим вас с его подходом.')+'''
<section class="section section-topless"><div class="container">'''+heading('Эксперты North Refresh', 'Кого подбираем <br>для вашей команды')+'''
<div class="expert-topics expert-profiles">
<article><h3>Эксперт по управлению командой</h3><p>Помогает руководителям выстроить постановку задач, делегирование и контроль.</p><p><strong>Задачи:</strong> снять зависимость от постоянного участия руководителя, распределить ответственность, договориться о правилах работы.</p></article>
<article><h3>Эксперт по групповой динамике</h3><p>Работает с тем, как участники взаимодействуют, договариваются и принимают решения.</p><p><strong>Задачи:</strong> разобрать разногласия, наладить работу между отделами, отработать совместное решение задач.</p></article>
<article><h3>Эксперт по развитию руководителей</h3><p>Разбирает управленческие ситуации участников и помогает отработать новые способы работы с людьми.</p><p><strong>Задачи:</strong> обратная связь, сложные разговоры, постановка ожиданий и взаимодействие собственника с руководителями.</p></article>
<article><h3>Эксперт по стратегическому планированию</h3><p>Помогает команде выбрать приоритеты и определить шаги развития компании.</p><p><strong>Задачи:</strong> согласовать направление, расставить приоритеты и перевести решения в план действий.</p></article>
<article><h3>Эксперт по организационным изменениям</h3><p>Работает с изменениями в структуре, ролях и управлении командой.</p><p><strong>Задачи:</strong> определить новые зоны ответственности, договориться о взаимодействии и подготовить команду к изменениям.</p></article>
</div></div></section>
<section class="section result-section"><div class="container">'''+heading('Как выбираем', 'Что проверяем <br>при подборе')+'''
<div class="expert-selection"><p>Уточняем, с какими командами и управленческими задачами работал эксперт. Смотрим, как он ведёт обсуждения с разными позициями и фиксирует решения.</p><p>До утверждения программы знакомим вас с экспертом и обсуждаем его опыт на похожей задаче. Примеры прошлых проектов показываем, когда это позволяет конфиденциальность. Кандидатуру утверждаете вы.</p></div></div></section>'''+contact()

PROGRAM = pagehero('Программа и результаты', 'Пример программы <br>стратегической сессии', 'Пример задачи: руководители отделов по-разному понимают ответственность. Общие задачи задерживаются, собственнику приходится вмешиваться.')+'''
<section class="section section-topless"><div class="container">'''+heading('Пример программы', 'Разобрать взаимодействие <br>и договориться о работе')+'''
<p class="demo-label program-demo">Рабочие ситуации и упражнения подбираем под задачу компании.</p>
<div class="day-grid"><article><span class="number">ДЕНЬ 1</span><h3>Увидеть, где застревает работа</h3><p>Участники разбирают ситуацию, в которой задача потерялась между отделами. В групповом упражнении эксперт наблюдает, как команда распределяет роли и принимает решения.</p><div class="day-output"><strong>Итог</strong><p>Команда видит повторяющиеся проблемы во взаимодействии.</p></div></article><article><span class="number">ДЕНЬ 2</span><h3>Попробовать другой подход</h3><p>Эксперт предлагает инструменты постановки задач, делегирования и обратной связи. Участники пробуют их на своих ситуациях и обсуждают, что подходит команде.</p><div class="day-output"><strong>Итог</strong><p>Рабочие приёмы и договорённости о распределении ответственности.</p></div></article><article><span class="number">ДЕНЬ 3</span><h3>Выбрать первые изменения</h3><p>Команда определяет, что начнёт делать после возвращения: какие правила вводит, кто отвечает и когда обсуждает первые результаты.</p><div class="day-output"><strong>Итог</strong><p>Список решений и план действий с ответственными и сроками.</p></div></article></div>
<p class="small-note">В графике есть время на рабочие блоки, питание, перерывы и общение команды.</p></div></section>
<section class="section result-section" id="roadmap"><div class="container">'''+heading('После сессии', 'Как договорённости <br>переходят в работу')+'''
<div class="management-example"><p class="demo-label">Образец структуры итогового плана</p><h3>Общие задачи между отделами</h3><p>Пример договорённости: у каждой общей задачи есть один ответственный. В итоговом плане фиксируем действие, срок и способ проверки.</p><dl><div><dt>Решение</dt><dd>Назначать одного ответственного за общую задачу отделов.</dd></div><div><dt>Действие</dt><dd>Применить этот порядок к одной текущей задаче.</dd></div><div><dt>Ответственный</dt><dd>Имя руководителя, которого назначила команда.</dd></div><div><dt>Срок</dt><dd>Согласованная командой дата первого шага.</dd></div><div><dt>Проверка</dt><dd>На следующей рабочей встрече проверить выполнение и разобрать препятствия.</dd></div></dl></div>
<div class="section-tail"><p>В PDF три учебных примера: кто принимает решение, что меняется в работе и как команда проверяет выполнение. Это образец, а не отчёт о клиентском проекте.</p><a class="text-link" href="/materials/north-refresh-plan-90-days.pdf" download>Скачать образец итогов (PDF)</a></div></div></section>'''+contact()

CONTACTS = '<section class="container page-hero contact-page-hero"><p class="breadcrumb"><a href="/">Главная</a> / Контакты</p><h1>Обсудить стратегическую сессию</h1></section>'+contact(compact=True)

write('/', 'Выездные стратегические сессии для бизнеса', 'Стратегические сессии для руководителей в Санкт-Петербурге и выезды под ключ в Ленинградскую область и Карелию. Фасилитатор, протокол решений и план на 90 дней.', HOME)
write('/kak-my-rabotaem/', 'Организация стратегической сессии под ключ', 'Как проходит подготовка и проведение стратегической сессии: интервью, фасилитатор, площадка и логистика. По итогам — решения, план и контрольная встреча после выезда.', PROCESS)
write('/podbor-eksperta/', 'Фасилитатор стратегической сессии: подбор эксперта', 'Подбираем фасилитатора для собственников и топ-команд. Зоны ответственности, приоритеты, разногласия и изменения. Знакомство с экспертом до сессии.', EXPERT)
write('/programma/', 'Пример программы стратегической сессии на три дня', 'Программа выездной сессии для руководителей: рабочие блоки, протокол решений и план на 90 дней. Скачайте учебный пример итогов в PDF.', PROGRAM)
write('/kontakty/', 'Заказать стратегическую сессию: контакты', 'Обсудите задачу и получите расчёт бюджета от North Refresh. Однодневная стратсессия в Санкт-Петербурге или выездной формат для команды.', CONTACTS)

# Legacy routes retain inbound links without retaining the previous product copy.
for path, target in [('/korporativnyy-retrit/', '/'), ('/strategicheskaya-sessiya/', '/')]:
    dest = ROOT / path.strip('/') / 'index.html'
    dest.write_text(f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>North Refresh — стратегические сессии</title><link rel="canonical" href="https://northrefresh.ru{target}"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0;url={target}"></head><body><p>Страница обновлена. <a href="{target}">Перейти на сайт North Refresh</a></p></body></html>''')

notfound = pagehero('Страница не найдена', 'Вернёмся <br>к вашей задаче.', 'Возможно, адрес изменился. На главной странице — продукт, процесс работы и способы связи.', '<a class="text-link" href="/">На главную <span aria-hidden="true">→</span></a>')
write('/404/', 'Страница не найдена', 'Перейти на главную страницу North Refresh.', notfound)
(ROOT/'404.html').write_text((ROOT/'404/index.html').read_text())
urls = ['/', '/kak-my-rabotaem/', '/podbor-eksperta/', '/programma/', '/kontakty/']
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://northrefresh.ru{p}</loc></url>\n' for p in urls)+'</urlset>\n')
print('Built 5 pages, 2 legacy redirects and 404; updated sitemap.')
