# -*- coding: utf-8 -*-
"""
案例1：贝壳网（重庆新房）房源信息爬取 —— 教材 7.4 节 P178
    数据字段（按教材任务描述）：楼盘名称、地址、每平方米均价、总房价
    重点：多页数据的爬取方法（循环翻页）

运行命令：scrapy crawl shell
说明：
  1. 爬虫名称必须和 name 属性一致，否则报 KeyError: 'Spider not found'。
     Linux/Mac 下 scrapy 命令区分大小写，Windows 下不区分。
  2. 本案例按教材图 7-20 还原为本地 HTML 页面（pages/fangke_*.html），
     通过 file:// 协议读取，不依赖网络、可重复运行；多页处理逻辑与线上一致。
"""

import os
import scrapy
from fangke_spider.items import ShellsItem


class ShellSpider(scrapy.Spider):
    name = "shell"  # 爬虫名称，命令行启动时使用

    # 本地页面起始地址（教材案例原为 http://www.bspider.top/fangke）
    BASE_DIR = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "..", "pages")
    ).replace("\\", "/")
    start_urls = ["file:///" + BASE_DIR + "/fangke_1.html"]

    def parse(self, response):
        """解析回调函数：用 XPath 定位每条房源 li 节点，循环提取 4 个字段，再翻页"""
        houses = response.xpath('//li[contains(@class, "resblock-list")]')
        self.logger.info(f"本页共找到 {len(houses)} 条房源信息")

        for house in houses:
            item = ShellsItem()

            # 楼盘名称：resblock-name 容器内 a.name 的文本
            item["house"] = house.xpath(
                './/div[contains(@class, "resblock-name")]/a[contains(@class, "name")]/text()'
            ).get(default="").strip()

            # 楼盘地址：a.resblock-location 内含 <i> 图标，文本被拆成多个节点，
            # 用 string(.) 取整段文本，避免 .get() 只取到首个空白节点
            item["address"] = house.xpath(
                'string(.//a[contains(@class, "resblock-location")])'
            ).get(default="").strip()

            # 每平方米均价：resblock-price 下 span.number 的文本
            item["avg_price"] = house.xpath(
                './/div[contains(@class, "resblock-price")]//span[contains(@class, "number")]/text()'
            ).get(default="").strip()

            # 总房价：resblock-totalprice 容器文本
            item["total_price"] = house.xpath(
                'string(.//div[contains(@class, "resblock-totalprice")])'
            ).get(default="").strip()

            yield item

        # 多页处理：找到“下一页”链接后，构造请求并让 parse 继续解析（教材 7.4 节重点）
        next_url = response.xpath(
            '//div[contains(@class, "page")]/a[contains(text(), "下一页")]/@href'
        ).get()
        if next_url:
            yield scrapy.Request(response.urljoin(next_url), callback=self.parse)
