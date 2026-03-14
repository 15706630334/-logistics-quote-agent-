#!/usr/bin/env python3
"""
物流报价计算器
根据客户折扣生成报价单
"""

import json
import sys

# 基础报价数据
BASE_PRICES = [
    {"id": 1, "name": "普通快递（省内）", "unit": "票", "price": 8, "note": "首重1kg"},
    {"id": 2, "name": "普通快递（省外）", "unit": "票", "price": 12, "note": "首重1kg"},
    {"id": 3, "name": "同城配送", "unit": "票", "price": 15, "note": "4小时达"},
    {"id": 4, "name": "冷链运输", "unit": "kg", "price": 25, "note": "生鲜/医药"},
    {"id": 5, "name": "大件物流", "unit": "kg", "price": 5, "note": "50kg起"},
    {"id": 6, "name": "整车运输", "unit": "趟", "price": 800, "note": "4.2米厢车"},
    {"id": 7, "name": "仓储服务", "unit": "立方/天", "price": 3, "note": "标准仓"},
    {"id": 8, "name": "打包服务", "unit": "件", "price": 2, "note": "纸箱+气泡膜"},
    {"id": 9, "name": "代收货款", "unit": "笔", "price": 5, "note": "手续费"},
    {"id": 10, "name": "保价服务", "unit": "‰", "price": 3, "note": "按货值千分比"},
]


def calculate_quote(discount_percent: float) -> list:
    """
    计算折扣后的报价
    
    Args:
        discount_percent: 折扣百分比，如 20 表示 20% 折扣
    
    Returns:
        包含折扣价格的报价列表
    """
    result = []
    multiplier = 1 - (discount_percent / 100)
    
    for item in BASE_PRICES:
        discounted_price = round(item["price"] * multiplier, 1)
        result.append({
            **item,
            "discount": f"{discount_percent}%",
            "discounted_price": discounted_price
        })
    
    return result


def generate_markdown_table(quote: list, customer_name: str, discount: float) -> str:
    """
    生成 Markdown 格式的报价表
    """
    lines = [
        f"| 序号 | 品类 | 单位 | 标准价格(元) | {customer_name}折扣({discount}%) | 您的价格(元) | 备注 |",
        "|------|------|------|-------------|-------------|-------------|------|"
    ]
    
    for item in quote:
        discount_amount = round(item["price"] - item["discounted_price"], 1)
        lines.append(
            f"| {item['id']} | {item['name']} | {item['unit']} | {item['price']} | -{discount_amount} | {item['discounted_price']} | {item['note']} |"
        )
    
    return "\n".join(lines)


def main():
    if len(sys.argv) < 3:
        print("Usage: python quote_calculator.py <customer_name> <discount_percent>")
        print("Example: python quote_calculator.py Canna 20")
        sys.exit(1)
    
    customer_name = sys.argv[1]
    discount = float(sys.argv[2])
    
    quote = calculate_quote(discount)
    markdown = generate_markdown_table(quote, customer_name, discount)
    
    print(markdown)


if __name__ == "__main__":
    main()
