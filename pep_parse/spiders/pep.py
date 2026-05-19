import scrapy
import re
from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = ['https://peps.python.org/']

    def parse(self, response):
        """Сбор ссылок на все PEP."""
        # Собираем все ссылки на PEP из таблицы
        pep_links = response.css('a[href^="pep-"]::attr(href)').getall()
        
        for link in set(pep_links):  # убираем дубликаты
            if link and link.startswith('pep-'):
                yield response.follow(link, callback=self.parse_pep)

    def parse_pep(self, response):
        """Парсинг страницы PEP."""
        # Заголовок страницы
        title = response.css('h1.page-title::text').get()
        
        if title:
            # Извлекаем номер PEP
            number_match = re.search(r'PEP\s+(\d+)', title)
            pep_number = number_match.group(1) if number_match else ''
            
            # Извлекаем название (часть после " – ")
            if ' – ' in title:
                name = title.split(' – ')[1].strip()
            else:
                name = title.replace(f'PEP {pep_number}', '').strip()
        else:
            pep_number = ''
            name = ''
        
        # Извлекаем статус
        status = response.css('dt:contains("Status") + dd abbr::text').get()
        if not status:
            status = response.css('dt:contains("Status") + dd::text').get()
        if not status:
            status = response.css('th:contains("Status") + td::text').get()
        
        if status:
            status = status.strip()
        
        # Логируем для отладки
        self.logger.debug(f'PEP {pep_number}: {status} - {name[:50]}')
        
        yield PepParseItem(
            number=pep_number,
            name=name,
            status=status,
        )