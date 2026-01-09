# WeChat Batch Crawl - Technical Reference

## Command Reference

### Python Script Usage

```bash
# 基本用法
python3 wechat_batch_scraper_enhanced.py

# 爬取指定日期
python3 wechat_batch_scraper_enhanced.py --date 2025-12-25

# 使用单线程模式
python3 wechat_batch_scraper_enhanced.py --date 2025-12-25 --single-thread
```

### Arguments

| 参数 | 类型 | 说明 | 示例 |
|------|------|------|------|
| `--date` | string | 目标日期 (YYYY-MM-DD) | `--date 2025-12-25` |
| `--single-thread` | flag | 启用单线程模式 | `--single-thread` |

## API Reference

### Class: WeChatBatchScraper

#### Methods

##### `crawl_rss_articles(target_date=None)`
从RSS源获取指定日期的文章列表

**Parameters:**
- `target_date` (str, optional): 日期字符串，格式 "YYYY-MM-DD"

**Returns:**
- `list`: 文章列表，每个文章包含 title, url, guid, pub_date

**Example:**
```python
scraper = WeChatBatchScraper()
articles = scraper.crawl_rss_articles("2025-12-25")
print(f"Found {len(articles)} articles")
```

##### `extract_guid_urls(articles)`
从文章列表中提取微信文章URL

**Parameters:**
- `articles` (list): crawl_rss_articles() 返回的文章列表

**Returns:**
- `list`: 去重后的微信文章URL列表

##### `batch_scrape(urls, output_dir=None, use_threading=True)`
批量爬取文章内容

**Parameters:**
- `urls` (list): 微信文章URL列表
- `output_dir` (str, optional): 输出目录路径
- `use_threading` (bool): 是否使用多线程，默认True

**Returns:**
- `list`: 爬取结果列表，每个结果包含 success, url, title, directory, timestamp

##### `run_full_process(target_date=None)`
运行完整的批量爬取流程（推荐使用）

**Parameters:**
- `target_date` (str, optional): 目标日期，默认为今天

**流程:**
1. 从RSS获取文章列表
2. 提取微信文章URL
3. 批量爬取文章内容
4. 生成爬取报告
5. 清理临时文件

## Output Structure

### Article Directory Structure

```
20251225/
├── 文章标题/
│   ├── article.md              # Markdown正文
│   ├── metadata.json           # 文章元数据
│   │   {
│   │     "title": "文章标题",
│   │     "url": "https://mp.weixin.qq.com/s/...",
│   │     "author": "公众号名称",
│   │     "publish_time": "2025-12-25",
│   │     "scrape_time": "2025-12-25T19:01:24"
│   │   }
│   └── images/                 # 图片目录
│       └── image_1.jpg
└── metadata.json               # 目录级元数据
```

### Scrape Report Format

```json
{
  "date": "2025-12-25",
  "timestamp": "2025-12-25T19:03:51.202281",
  "target_date": "2025-12-25",
  "total_articles": 17,
  "successful_scrapes": 17,
  "failed_scrapes": 0,
  "scraper_version": "enhanced_integrated",
  "features": [
    "RSS article extraction",
    "GUID URL extraction",
    "Smart adaptive delays",
    "Random user agents",
    "Retry mechanism",
    "Multi-threading support",
    "Anti-crawl protection"
  ]
}
```

## Configuration

### Environment Variables

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `WECHAT_OUTPUT_DIR` | 输出目录 | `{OUTPUT_BASE_DIR}/{YYYYMMDD}/` |
| `RSS_BASE_URL` | RSS服务地址 | `http://172.32.153.184:8001` |

### Code Configuration

在 `wechat_batch_scraper_enhanced.py` 中修改：

```python
# 反爬配置
MAX_WORKERS = 3              # 并发数
MIN_DELAY = 5                # 最小延迟(秒)
MAX_DELAY = 15               # 最大延迟(秒)
FAILED_RETRY_LIMIT = 3       # 失败重试次数

# RSS配置
RSS_BASE_URL = "http://172.32.153.184:8001"
RSS_FEED_URL = f"{RSS_BASE_URL}/feed/all.rss"

# 输出配置
SCRAPER_SCRIPT_PATH = "/path/to/wechat_scraper.py"
OUTPUT_BASE_DIR = "/path/to/output"
```

## Anti-Crawl Details

### Adaptive Delay Algorithm

```python
def get_adaptive_delay(self):
    """根据当前时间计算自适应延迟"""
    hour = datetime.now().hour

    if 9 <= hour <= 18:
        # 高峰期: 较长延迟
        base_delay = random.uniform(10.5, 15)
    elif 19 <= hour <= 23:
        # 晚间: 中等延迟
        base_delay = random.uniform(7.5, 10.5)
    else:
        # 深夜/凌晨: 较短延迟
        base_delay = random.uniform(5, 10)

    return base_delay
```

### User-Agent Rotation

```python
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/119.0.0.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/119.0.0.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/119.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15'
]
```

## Error Codes

| 错误 | 说明 | 解决方案 |
|------|------|----------|
| `RSS_CONNECTION_FAILED` | 无法连接到RSS服务 | 检查网络和RSS_BASE_URL |
| `ARTICLE_NOT_FOUND` | 指定日期没有文章 | 确认日期正确且有文章发布 |
| `SCRAPER_NOT_FOUND` | 爬虫脚本不存在 | 检查SCRAPER_SCRIPT_PATH |
| `TIMEOUT` | 请求超时 | 增加超时时间或检查网络 |
| `PARSE_ERROR` | 解析失败 | 文章格式可能异常 |

## Performance Tuning

### Throughput Optimization

```python
# 高吞吐量配置（网络好时）
MAX_WORKERS = 5
MIN_DELAY = 3
MAX_DELAY = 8

# 低风险配置（反爬严格时）
MAX_WORKERS = 1
MIN_DELAY = 10
MAX_DELAY = 20
```

### Memory Management

- 每篇文章约占用 100-500KB 磁盘空间
- 100篇文章约占用 10-50MB
- 建议定期清理旧文章释放空间

## Troubleshooting

### Debug Mode

启用详细日志：

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Common Issues

**Q: 为什么有些文章爬取失败？**

A: 可能原因：
1. 文章被删除或设为私密
2. 网络连接问题
3. 反爬限制触发

解决方案：检查爬取报告中的错误信息，增加延迟时间

**Q: 如何加快爬取速度？**

A:
1. 增加 MAX_WORKERS（建议不超过5）
2. 减小 MIN_DELAY 和 MAX_DELAY
3. 使用更好的网络环境

**Q: 爬取的文章保存在哪里？**

A: 默认位置：
```
/mnt/disk01/workspaces/worksummary/agents/10-微信批量爬取/{YYYYMMDD}/
```

每个日期一个目录，文章按标题分子目录存储。

## Integration Examples

### Example 1: Daily Automation Script

```python
#!/usr/bin/env python3
import subprocess
from datetime import date, timedelta

def scrape_recent_days(days=3):
    """爬取最近N天的文章"""
    for i in range(days):
        target_date = (date.today() - timedelta(days=i)).strftime('%Y-%m-%d')
        print(f"\n爬取 {target_date}...")

        result = subprocess.run([
            'python3', 'wechat_batch_scraper_enhanced.py',
            '--date', target_date
        ], capture_output=True, text=True)

        print(result.stdout)

if __name__ == '__main__':
    scrape_recent_days(days=3)
```

### Example 2: Custom Processing Pipeline

```python
from wechat_batch_scraper_enhanced import WeChatBatchScraper
import json

def scrape_and_analyze(target_date):
    """爬取并分析文章"""
    scraper = WeChatBatchScraper()

    # 爬取
    scraper.run_full_process(target_date)

    # 读取报告
    report_file = f"scrape_report_{target_date.replace('-', '')}.json"
    with open(report_file, 'r') as f:
        report = json.load(f)

    # 分析
    success_rate = report['successful_scrapes'] / report['total_articles'] * 100
    print(f"成功率: {success_rate:.1f}%")

    return report
```

## Version History

### v1.0.0 (2025-12-25)
- 初始版本
- 支持按日期爬取
- 智能反爬机制
- 自动去重
- 多线程并发
- 详细报告生成

---

**For more information, see SKILL.md**
