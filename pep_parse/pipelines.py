import csv
from collections import defaultdict
from datetime import datetime

from constants import RESULTS_DIR


class PepParsePipeline:
    def __init__(self):
        RESULTS_DIR.mkdir(exist_ok=True)

    def open_spider(self, spider):
        """Инициализация при запуске паука."""
        spider.logger.info('Pipeline started')
        self.status_counts = defaultdict(int)

    def process_item(self, item, spider):
        """Обработка каждого Item и подсчет статусов."""
        status = item.get('status')
        if status:
            self.status_counts[status] += 1
            spider.logger.debug(f'Status count: {self.status_counts}')
        return item

    def close_spider(self, spider):
        """Формирование CSV-файла со сводкой по статусам."""
        if not self.status_counts:
            spider.logger.warning('No status data collected')
            return

        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = RESULTS_DIR / f'status_summary_{timestamp}.csv'

        sorted_statuses = sorted(self.status_counts.items())
        total = sum(self.status_counts.values())
        rows = [
            ('Статус', 'Количество'),
            *sorted_statuses,
            ('Total', total),
        ]

        with open(filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(rows)

        spider.logger.info(f'Status summary saved to {filename}')
        spider.logger.info(f'Total PEPs: {total}')
        spider.logger.info(f'Status distribution: {self.status_counts}')
