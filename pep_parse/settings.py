import os
from datetime import datetime

BOT_NAME = 'pep_parse'

SPIDER_MODULES = ['pep_parse.spiders']
NEWSPIDER_MODULE = 'pep_parse.spiders'

ROBOTSTXT_OBEY = True

# === СОЗДАНИЕ ПАПКИ results ОДНОЙ СТРОКОЙ ===
os.makedirs('results', exist_ok=True)

time = datetime.now().strftime('%Y-%m-%dT%H-%M-%S')

FEEDS = {
    f'results/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
        'encoding': 'utf-8',
    },
}

ITEM_PIPELINES = {
    'pep_parse.pipelines.PepParsePipeline': 300,
}

DOWNLOAD_DELAY = 0.5
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
LOG_LEVEL = 'INFO'