# scrapy_parser_pep

Асинхронный парсер документов [PEP](https://peps.python.org/) (Python Enhancement Proposals) на фреймворке [Scrapy](https://scrapy.org/).

Проект собирает номер, название и статус каждого PEP и сохраняет результаты в CSV-файлы в папке `results/`.

## Что делает парсер

1. Заходит на главную страницу [peps.python.org](https://peps.python.org/).
2. В методе `parse()` собирает ссылки на страницы отдельных PEP.
3. В методе `parse_pep()` извлекает из каждой страницы:
   - **number** — номер PEP;
   - **name** — название;
   - **status** — статус (Final, Draft, Active и т.д.).
4. Сохраняет данные в два CSV-файла (см. ниже).

## Результаты работы

После запуска в папке `results/` появляются два файла:

| Файл | Как создаётся | Содержимое |
|------|---------------|------------|
| `pep_<дата-время>.csv` | Scrapy Feeds (`settings.py`) | Список всех PEP: номер, название, статус |
| `status_summary_<дата-время>.csv` | Pipeline (`pipelines.py`) | Сводка: сколько PEP в каждом статусе + строка `Total` |

Пример имени файлов: `pep_2026-05-16T12-12-28.csv`, `status_summary_2026-05-16_15-19-53.csv`.

Перед отправкой проекта на проверку в `results/` должны остаться только **два актуальных** CSV-файла.

## Структура проекта

```
scrapy_parser_pep/
├── pep_parse/              # Scrapy-проект
│   ├── spiders/
│   │   └── pep.py          # Паук pep
│   ├── items.py            # PepParseItem
│   ├── pipelines.py        # Подсчёт статусов и сводка
│   └── settings.py         # FEEDS, ITEM_PIPELINES
├── results/                # CSV с результатами парсинга
├── tests/                  # Автотесты (pytest)
├── scrapy.cfg
├── requirements.txt
├── pytest.ini
└── README.md
```

## Установка

```bash
# Клонировать репозиторий и перейти в каталог проекта
cd scrapy_parser_pep

# Создать и активировать виртуальное окружение
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

# Установить зависимости
pip install -r requirements.txt
```

## Запуск парсера

Из корневой директории проекта:

```bash
scrapy crawl pep
```

Парсинг занимает несколько минут (задержка между запросами — 0.5 с).

## Запуск тестов

```bash
pytest
```

## Технологии

- Python 3
- Scrapy 2.5
- pytest

## Автор
Мостынец Никита Витальевич
Учебный проект курса «Python-разработчик» (Яндекс Практикум).
