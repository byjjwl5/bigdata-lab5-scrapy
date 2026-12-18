# -*- coding: utf-8 -*-
"""Pipeline：把 Item 保存到 CSV 文件"""

import csv
import os


class CsvPipeline:
    """将爬取到的 Item 写入 CSV 文件（同一爬虫的所有字段统一保存）"""

    # 各爬虫对应的 CSV 表头
    FIELDS = {
        "shell": ["house", "address", "price"],
        "poem": ["category", "title", "author", "url"],
    }
    HEADERS = {
        "shell": ["楼盘名称", "楼盘地址", "房价(元/㎡)"],
        "poem": ["体裁", "诗词标题", "作者", "详情链接"],
    }

    def open_spider(self, spider):
        # 用爬虫名区分输出文件，输出到项目根目录的 data 文件夹
        self.spider_name = spider.name
        out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data")
        os.makedirs(out_dir, exist_ok=True)
        if self.spider_name == "shell":
            self.file_path = os.path.join(out_dir, "house.csv")
        else:
            self.file_path = os.path.join(out_dir, "poem.csv")
        self.f = open(self.file_path, "w", newline="", encoding="utf-8-sig")
        self.writer = csv.writer(self.f)
        key = self.spider_name if self.spider_name in self.FIELDS else "poem"
        self.writer.writerow(self.HEADERS[key])

    def close_spider(self, spider):
        self.f.close()
        spider.logger.info(f"数据已保存到：{self.file_path}")

    def process_item(self, item, spider):
        key = self.spider_name if self.spider_name in self.FIELDS else "poem"
        self.writer.writerow([item.get(field, "") for field in self.FIELDS[key]])
        return item
