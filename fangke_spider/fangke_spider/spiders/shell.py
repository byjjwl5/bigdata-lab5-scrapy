# -*- coding: utf-8 -*-
"""
案例1：贝壳网（重庆新房）房源信息爬取
教材第7.4节 P178

运行命令：scrapy crawl shell
说明：爬虫命令必须和 name 属性保持一致，否则会报
      KeyError: 'Spider not found' 错误。
"""

import scrapy
from fangke_spider.items import ShellsItem


class ShellSpider(scrapy.Spider):
    name = "shell"                       # 爬虫名称，命令行启动时使用
    allowed_domains = ["bspider.top"]    # 允许爬取的域名
    start_urls = ["http://www.bspider.top/fangke"]  # 起始 URL

    def parse(self, response):
        """解析回调函数：用 XPath 定位每条房源的 li 列表节点，循环提取字段"""
        # XPath: 选取 class 中包含 resblock-list 的所有 li，即每条房源卡片
        houses = response.xpath('//li[contains(@class, "resblock-list")]')
        self.logger.info(f"共找到 {len(houses)} 条房源信息")

        for house in houses:
            item = ShellsItem()

            # 楼盘名称：resblock-name 容器内 a.name 的文本
            item["house"] = house.xpath(
                './/div[contains(@class, "resblock-name")]/a[contains(@class, "name")]/text()'
            ).get(default="").strip()

            # 楼盘地址：class 为 resblock-location 的 a 标签文本
            # 该 a 内含 <i> 图标标签，文本被拆成多个节点，用 string(.) 取整段文本
            item["address"] = house.xpath(
                'string(.//a[contains(@class, "resblock-location")])'
            ).get(default="").strip()

            # 房价：resblock-price 下 class 为 number 的 span 文本
            item["price"] = house.xpath(
                './/div[contains(@class, "resblock-price")]//span[contains(@class, "number")]/text()'
            ).get(default="").strip()

            yield item
