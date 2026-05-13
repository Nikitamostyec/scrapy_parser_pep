import scrapy
from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = ['https://peps.python.org/']

    def parse(self, response):
        """Сбор ссылок на все PEP."""
        pep_links = response.css('a[href^="pep-"]::attr(href)').getall()

        for link in set(pep_links):
            if link and link.startswith('pep-'):
                yield response.follow(link, callback=self.parse_pep)

    def parse_pep(self, response):
        """Парсинг страницы PEP с использованием CSS-селекторов."""
        title_text = response.css('h1.page-title::text').get()
        if title_text:
            import re
            number_match = re.search(r'PEP\s+(\d+)', title_text)
            pep_number = number_match.group(1) if number_match else ''
        else:
            pep_number = ''

        if title_text and ' – ' in title_text:
            name = title_text.split(' – ')[1].strip()
        else:
            name = title_text if title_text else ''

        status = response.css('dt:contains("Status") + dd abbr::text').get()

        if not status:
            status = response.css('dt:contains("Status") + dd::text').get()

        if not status:
            status = (response
                      .css('th:contains("Status") + td abbr::text').get())

        if not status:
            status = response.css('th:contains("Status") + td::text').get()

        if status:
            status = status.strip()

        yield PepParseItem(
            number=pep_number,
            name=name,
            status=status,
        )
