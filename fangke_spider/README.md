# 实验5 Scrapy 框架实践

大数据采集与处理 实验5：按教材第 7 章案例图片还原的 Scrapy 爬虫实践。
两个案例均按教材图 7-20 / 7-28 / 7-30 / 7-34 还原为本地 HTML 页面（`pages/`），
通过 `file://` 协议读取，离线可复现，XPath 与爬虫逻辑与教材完全一致。

## 项目结构

```
bigdata_lab5/
├── pages/                          # 按教材图片还原的本地页面
│   ├── fangke_1.html ~ _3.html     # 案例1 贝壳网房源（3 页，多页爬取）
│   └── shici/
│       ├── gushiwen_ts.html        # 案例2 唐诗三百首列表页
│       └── shiwenv_1.html ~ _12.html  # 12 个详情页
├── data/
│   ├── house.csv                   # 案例1 结果（6 条房源）
│   └── ts.csv                      # 案例2 结果（12 首诗词）
├── screenshots/                    # 页面截图
└── fangke_spider/                  # Scrapy 项目
    ├── scrapy.cfg
    └── fangke_spider/
        ├── items.py                # ShellsItem / ShiciItem 数据结构
        ├── pipelines.py            # CSV 存储 Pipeline
        ├── settings.py             # 项目配置
        └── spiders/
            ├── shell.py            # 案例1：贝壳网房源爬虫（多页）
            └── shici.py            # 案例2：唐诗三百首爬虫（列表+详情二次请求）
```

## 运行方法

进入项目根目录 `fangke_spider/`，执行：

```bash
# 案例1 贝壳网房源（多页爬取，含总房价字段）
scrapy crawl shell

# 案例2 唐诗三百首（列表页+详情页二次请求）
scrapy crawl tangshi -o ts.csv
```

> 注意：爬虫命令中的名称必须与爬虫类的 `name` 属性一致，否则会报
> `KeyError: 'Spider not found'` 错误。可用 `scrapy list` 查看爬虫名。

## 案例要点

- **案例1（教材 7.4 节 P178）**：字段为楼盘名称、地址、每平方米均价、总房价；
  在 `parse` 中提取“下一页”链接并再次构造 `scrapy.Request`，实现多页循环爬取。
- **案例2（教材 7.5 节 P184）**：字段为诗词名称 name、作者 author、正文 content；
  列表页解析出名称与作者后，用 `scrapy.Request(url, meta={'item': item}, callback=self.parse_detail)`
  对详情页发起二次请求，在 `parse_detail` 中用 `string(//div[@class='contson'])` 提取正文并清洗。
  由于异步调度，输出顺序与列表顺序不一致（教材图 7-34 同样如此）。

## 输出文件

- `data/house.csv`：楼盘名称、楼盘地址、每平方米均价、总房价（6 条）
- `data/ts.csv`：name、author、content（12 首）
