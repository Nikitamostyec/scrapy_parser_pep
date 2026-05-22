import csv
from datetime import datetime
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / 'results'


class PepParsePipeline:
    def init(self):
        self.status_counts = defaultdict(int)
        RESULTS_DIR.mkdir(exist_ok=True)

    def open_spider(self, spider):
        """Инициализация при запуске паука."""
        
        spider.logger.info('Pipeline started')

    def process_item(self, item, spider):
        """Обработка каждого Item и подсчет статусов."""
        status = item.get('status')
        if status:
            self.status_count[status] += 1
        return item

    def close_spider(self, spider):
        """Формирование CSV-файла со сводкой по статусам."""
        if not self.status_counts:
            spider.logger.warning('No status data collected')
            return

        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = RESULTS_DIR / f'status_summary_{timestamp}.csv'

        # Сортируем статусы
        sorted_statuses = sorted(self.status_counts.items())
        total = sum(self.status_counts.values())

        # Записываем CSV
        rows = [['Статус', 'Количество']]
        rows.extend([status, count] for status, count in sorted_statuses)
        rows.append(['Total', total])

        # Записываем одним вызовом writerows
        with open(filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(rows)

        spider.logger.info(f'Status summary saved to {filename}')
        spider.logger.info(f'Total PEPs: {total}')
        spider.logger.info(f'Status distribution: {self.status_counts}')
