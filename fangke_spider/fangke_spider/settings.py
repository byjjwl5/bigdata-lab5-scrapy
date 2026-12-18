# -*- coding: utf-8 -*-
"""Scrapy 项目设置"""

BOT_NAME = "fangke_spider"

SPIDER_MODULES = ["fangke_spider.spiders"]
NEWSPIDER_MODULE = "fangke_spider.spiders"

# 遵守 robots.txt（教学站点允许爬取时设为 False）
ROBOTSTXT_OBEY = False

# 设置 User-Agent，模拟浏览器访问
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

# 启用 Pipeline，把 Item 保存到 CSV
ITEM_PIPELINES = {
    "fangke_spider.pipelines.CsvPipeline": 300,
}

# 请求超时与重试
DOWNLOAD_TIMEOUT = 20
RETRY_TIMES = 2

# 日志级别
LOG_LEVEL = "INFO"
