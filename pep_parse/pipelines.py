import csv
from pathlib import Path
from datetime import datetime


class PepParsePipeline:
    def open_spider(self, spider):
        self.status_counts = {}
        self.results_dir = Path('results')
        self.results_dir.mkdir(exist_ok=True)
        self.timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')

    def process_item(self, item, spider):
        status = item['status']
        self.status_counts[status] = self.status_counts.get(status, 0) + 1
        return item

    def close_spider(self, spider):
        # Сохраняем status_summary.csv
        summary_file = self.results_dir / (f'status_summary_'
                                           f'{self.timestamp}.csv')
        with open(summary_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['status', 'count'])
            for status, count in self.status_counts.items():
                writer.writerow([status, count])
        spider.logger.info(f'Saved status summary to {summary_file}')
