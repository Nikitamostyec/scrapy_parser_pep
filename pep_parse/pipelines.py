import csv
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


class PepParsePipeline:
    def init(self):
        self.status_counts = {}

    def open_spider(self, spider):
        """Инициализация при запуске паука."""
        self.status_counts = {}
        spider.logger.info('Pipeline started')

    def process_item(self, item, spider):
        """Обработка каждого Item и подсчет статусов."""
        status = item.get('status')
        if status:
            self.status_counts[status] = self.status_counts.get(status, 0) + 1
            spider.logger.debug(f'Status count: {self.status_counts}')
        return item

    def close_spider(self, spider):
        """Формирование CSV-файла со сводкой по статусам."""
        if not self.status_counts:
            spider.logger.warning('No status data collected')
            return
        
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        results_dir = BASE_DIR / 'results'
        results_dir.mkdir(exist_ok=True)
        filename = results_dir / f'status_summary_{timestamp}.csv'
        
        # Сортируем статусы
        sorted_statuses = sorted(self.status_counts.items())
        total = sum(self.status_counts.values())
        
        # Записываем CSV
        with open(filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Статус', 'Количество'])
            writer.writerows(sorted_statuses)
            writer.writerow(['Total', total])
        
        spider.logger.info(f'Status summary saved to {filename}')
        spider.logger.info(f'Total PEPs: {total}')
        spider.logger.info(f'Status distribution: {self.status_counts}')