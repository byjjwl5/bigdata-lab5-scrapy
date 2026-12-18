# -*- coding: utf-8 -*-
"""Pipeline：把 Item 保存到 CSV 文件"""

import csv
import os


class CsvPipeline:
    """将爬取到的 Item 写入 CSV 文件（同一爬虫的所有字段统一保存）"""

    # 各爬虫对应的 CSV 表头与输出文件
    CONF = {
        "shell": {
            "file": "house.csv",
            "fields": ["house", "address", "avg_price", "total_price"],
            "headers": ["楼盘名称", "楼盘地址", "每平方米均价(元/㎡)", "总房价"],
        },
        "tangshi": {
            "file": "ts.csv",
            "fields": ["name", "author", "content"],
            "headers": ["name", "author", "content"],
        },
    }

    def open_spider(self, spider):
        self.spider_name = spider.name
        conf = self.CONF.get(self.spider_name, self.CONF["tangshi"])
        out_dir = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data"
        )
        os.makedirs(out_dir, exist_ok=True)
        self.file_path = os.path.join(out_dir, conf["file"])
        self.fields = conf["fields"]
        self.f = open(self.file_path, "w", newline="", encoding="utf-8-sig")
        self.writer = csv.writer(self.f)
        self.writer.writerow(conf["headers"])

    def close_spider(self, spider):
        self.f.close()
        spider.logger.info(f"数据已保存到：{self.file_path}")

    def process_item(self, item, spider):
        self.writer.writerow([item.get(field, "") for field in self.fields])
        return item
