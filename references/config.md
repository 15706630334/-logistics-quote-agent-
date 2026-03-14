# 配置文件

## 腾讯文档 file_id

使用前需替换为实际的 file_id。

```yaml
# 基础报价单
base_price_file_id: "ODbcaxWjlwkk"
base_price_url: "https://docs.qq.com/sheet/DT0RiY2F4V2psd2tr"

# 客户折扣表
customer_discount_file_id: "OMKCcYUmqhMj"
customer_discount_url: "https://docs.qq.com/sheet/DT01LQ2NZVW1xaE1q"

# 报价记录表
quote_record_file_id: "OpLMUfhjYhbd"
quote_record_url: "https://docs.qq.com/sheet/DT3BMTVVmaGpZaGJk"
```

## 环境变量

```bash
# 腾讯文档 Token（必需）
export TENCENT_DOCS_TOKEN="<your_token>"
```

## Cron 任务

每日 18:00 推送日报：
```bash
openclaw cron add \
  --name "物流报价日报" \
  --cron "0 18 * * *" \
  --tz "Asia/Shanghai" \
  --message "查询物流报价记录表，汇总今日询价和报价情况" \
  --announce \
  --channel wecom
```
