"""Карта страниц сайта: ключ → адрес. Адреса «чистые» (cleanUrls на Vercel, tools/serve.py локально).

Детальная страница каждого типа в макетах одна (один врач, одна клиника, один кейс…),
поэтому все карточки этого типа ведут на неё.
"""

R = {
    "home": "/",
    "uslugi": "/uslugi",                          # Услуги — 1920 / 390
    "plastika": "/plasticheskaya-hirurgiya",      # Раздел / Пластическая хирургия
    "kosmetologiya": "/kosmetologiya",            # Раздел / Косметология
    "blefaroplastika": "/blefaroplastika",        # Безопасная блефаропластика в ОН Клиник
    "rinoplastika": "/rinoplastika",              # Ринопластика
    "biorevitalizaciya": "/biorevitalizaciya",    # Услуга / Биоревитализация
    "keisy": "/keisy",                            # Кейсы
    "keis": "/keis",                              # страница кейса
    "kliniki": "/kliniki",                        # Наши клиники
    "klinika": "/klinika-taganskaya",             # Клиника / ОН Клиник на Таганской
    "vrachi": "/vrachi",                          # Наши врачи
    "vrach": "/vrach",                            # Врач
    "administraciya": "/administraciya",          # Администрация
    "oborudovanie": "/oborudovanie",              # Оборудование
    "apparat": "/oborudovanie-o2one-h810",        # Оборудование / O2one-H810
    "smi": "/smi",                                # СМИ о нас
    "novosti": "/novosti",                        # Новости
    "novost": "/novost",                          # Акция / Новость — детальная
    "akcii": "/akcii",                            # Акции — список
    "lending": "/akciya-grud-pod-klyuch",         # ЛЕНДИНГ · Акция «Грудь под ключ»
    "otzyvy": "/otzyvy",                          # Отзывы
    "video": "/video-otzyvy",                     # Видеоотзывы
    "faq": "/vopros-otvet",                       # Вопрос-ответ
    "kredit": "/kredit",                          # Кредит и рассрочка
    "pacientam": "/pacientam",                    # Пациентам
    "licenzii": "/licenzii",                      # Лицензии
}

# подписи пунктов меню и подвала → страница (чего нет в макетах — остаётся «#»)
LABELS = {
    "Услуги": "uslugi", "Врачи": "vrachi", "Акции": "akcii", "Пациентам": "pacientam", "Адреса клиник": "kliniki",
    "Пластическая хирургия": "plastika", "Косметология": "kosmetologiya",
    "Администрация": "administraciya", "Наши врачи": "vrachi", "Клиники": "kliniki", "Новости": "novosti",
    "Видео": "video", "Отзывы": "otzyvy", "Лечение в кредит": "kredit", "Вопрос — ответ": "faq", "Кейсы": "keisy",
    "Лицензии и сертификаты": "licenzii", "Оборудование": "oborudovanie", "СМИ о нас": "smi",
    "Видеоотзывы": "video", "Кредит и рассрочка": "kredit", "Вопрос-ответ": "faq",
    # услуги со своими страницами; «Инъекционная косметология» ведёт на её свёрстанную услугу — биоревитализацию
    "Блефаропластика": "blefaroplastika", "Ринопластика": "rinoplastika", "Биоревитализация": "biorevitalizaciya",
    "Инъекционная косметология": "biorevitalizaciya",
    "Блефаропластика (пластика век)": "blefaroplastika",  # так подписана метка специализации в карточках врачей
}


def href(key):
    """Адрес страницы по ключу из R."""
    return R[key]


def by_label(label, default="#"):
    """Адрес по подписи ссылки, если такая страница есть."""
    k = LABELS.get(label)
    return R[k] if k else default
