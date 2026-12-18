# 实验5 Scrapy 框架实践

大数据采集与处理 实验5：Scrapy 框架爬取案例。

## 项目结构

```
fangke_spider/
├── scrapy.cfg                    # 项目配置
└── fangke_spider/
    ├── __init__.py
    ├── items.py                  # 定义 ShellsItem / PoemItem 数据结构
    ├── pipelines.py              # Pipeline：将数据保存到 CSV
    ├── settings.py               # 项目配置（启用 Pipeline、请求头等）
    └── spiders/
        ├── __init__.py
        ├── shell.py              # 案例1：贝壳网房源信息爬虫
        └── poem.py               # 案例2：古诗文网唐诗三百首爬虫
```

## 运行方法

进入项目根目录 `fangke_spider/`，执行：

```bash
# 案例1 贝壳网房源
scrapy crawl shell

# 案例2 唐诗三百首
scrapy crawl poem
```

> 注意：爬虫命令中的名称必须与爬虫类的 `name` 属性一致，否则会报
> `KeyError: 'Spider not found'` 错误。

## 数据来源

- 案例1：http://www.bspider.top/fangke （重庆贝壳新房房源，10 条）
- 案例2：http://www.bspider.top/gushiwen/ts （唐诗三百首目录，320 首）

## 输出文件

- `data/house.csv`：楼盘名称、地址、房价
- `data/poem.csv`：体裁、诗词标题、作者、详情链接
