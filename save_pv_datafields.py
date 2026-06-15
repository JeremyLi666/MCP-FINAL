#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
保存PV数据字段到CSV文件的脚本
"""

import csv
import json
import os

# pv37数据字段（从之前的响应中提取）
pv37_datafields = [
    {"id": "pv37_cap_10", "description": "10-Day Market Capitalization"},
    {"id": "pv37_cap_11", "description": "Market cap"},
    {"id": "pv37_cap_12", "description": "Market cap"},
    {"id": "pv37_cap_13", "description": "Market cap"},
    {"id": "pv37_cap_14", "description": "14-Day Market Capitalization"},
    {"id": "pv37_cap_15", "description": "Market cap"},
    {"id": "pv37_cap_153000", "description": "Market cap at 15:30"},
    {"id": "pv37_cap_16", "description": "16-Day Market Capitalization"},
    {"id": "pv37_close_10", "description": "10-Day Closing Price"},
    {"id": "pv37_close_11", "description": "Close price"},
    {"id": "pv37_close_12", "description": "Close price"},
    {"id": "pv37_close_13", "description": "Close price"},
    {"id": "pv37_close_14", "description": "14-Day Closing Price"},
    {"id": "pv37_close_15", "description": "Close price"},
    {"id": "pv37_close_153000", "description": "Close price at 15:30"},
    {"id": "pv37_close_16", "description": "16-Day Closing Price"},
    {"id": "pv37_downvolume", "description": "Downward Volume"},
    {"id": "pv37_high_10", "description": "10-Day Highest Price"},
    {"id": "pv37_high_11", "description": "High price"},
    {"id": "pv37_high_12", "description": "High price"},
    {"id": "pv37_high_13", "description": "High price"},
    {"id": "pv37_high_14", "description": "14-Day Highest Price"},
    {"id": "pv37_high_15", "description": "High price"},
    {"id": "pv37_high_153000", "description": "High price at 15:30"},
    {"id": "pv37_high_16", "description": "16-Day Highest Price"},
    {"id": "pv37_low_10", "description": "10-Day Lowest Price"},
    {"id": "pv37_low_11", "description": "Low price"},
    {"id": "pv37_low_12", "description": "Low price"},
    {"id": "pv37_low_13", "description": "Low price"},
    {"id": "pv37_low_14", "description": "14-Day Lowest Price"},
    {"id": "pv37_low_15", "description": "Low price"},
    {"id": "pv37_low_153000", "description": "Low price at 15:30"},
    {"id": "pv37_low_16", "description": "16-Day Lowest Price"},
    {"id": "pv37_open_10", "description": "10-Day Opening Price"},
    {"id": "pv37_open_11", "description": "Open price"},
    {"id": "pv37_open_12", "description": "Open price"},
    {"id": "pv37_open_13", "description": "Open price"},
    {"id": "pv37_open_14", "description": "14-Day Opening Price"},
    {"id": "pv37_open_15", "description": "Open price"},
    {"id": "pv37_open_153000", "description": "Open price at 15:30"},
    {"id": "pv37_open_16", "description": "16-Day Opening Price"},
    {"id": "pv37_pricesnap1600_cap_160000", "description": "Market Capitalization at 1600 Snapshot"},
    {"id": "pv37_pricesnap1600_close_160000", "description": "Closing Price at 1600 Snapshot."},
    {"id": "pv37_pricesnap1600_high_160000", "description": "Highest Price at 1600 Snapshot"},
    {"id": "pv37_pricesnap1600_low_160000", "description": "Lowest Price at 16:00 Snapshot"},
    {"id": "pv37_pricesnap1600_open_160000", "description": "Opening Price at 1600 Snapshot"},
    {"id": "pv37_pricesnap1600_volume_160000", "description": "Trading Volume at 16:00 Snapshot"},
    {"id": "pv37_pricesnap1600_vwap_160000", "description": "Volume-Weighted Average Price at 1600 Snapshot"},
    {"id": "pv37_snapshot1_price090000", "description": "Price at 09:00"},
    {"id": "pv37_snapshot1_price090500", "description": "Price at 09:05"},
]

# 创建dataset目录（如果不存在）
os.makedirs("dataset", exist_ok=True)

# 保存pv37数据字段到CSV
def save_pv37_to_csv():
    csv_filename = "dataset/pv37_datafields.csv"
    with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['id', 'description', 'dataset_id', 'category', 'subcategory', 'region', 'delay', 'universe', 'type']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for field in pv37_datafields:
            writer.writerow({
                'id': field['id'],
                'description': field['description'],
                'dataset_id': 'pv37',
                'category': 'Price Volume',
                'subcategory': 'Price Volume',
                'region': 'EUR',
                'delay': '1',
                'universe': 'TOP2500',
                'type': 'MATRIX'
            })
    
    print(f"已保存 {len(pv37_datafields)} 个pv37数据字段到 {csv_filename}")
    return csv_filename

# 创建pv1数据字段的简化版本（基于现有文件）
def create_pv1_summary():
    # 从现有pv1_datafields.csv中读取关键字段
    pv1_key_fields = [
        {"id": "open", "description": "Opening price"},
        {"id": "close", "description": "Closing price"},
        {"id": "high", "description": "Highest price"},
        {"id": "low", "description": "Lowest price"},
        {"id": "vwap", "description": "Volume-weighted average price"},
        {"id": "returns", "description": "Daily returns"},
        {"id": "volume", "description": "Trading volume"},
        {"id": "adv20", "description": "20-day average daily volume"},
        {"id": "cap", "description": "Market capitalization"},
        {"id": "sharesout", "description": "Shares outstanding"},
    ]
    
    csv_filename = "dataset/pv1_summary.csv"
    with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['id', 'description', 'dataset_id', 'category', 'subcategory', 'region', 'delay', 'universe', 'type']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for field in pv1_key_fields:
            writer.writerow({
                'id': field['id'],
                'description': field['description'],
                'dataset_id': 'pv1',
                'category': 'Price Volume',
                'subcategory': 'Price Volume',
                'region': 'EUR',
                'delay': '1',
                'universe': 'TOP2500',
                'type': 'MATRIX'
            })
    
    print(f"已保存 {len(pv1_key_fields)} 个pv1关键字段到 {csv_filename}")
    return csv_filename

# 创建PV数据集列表文件
def create_pv_datasets_list():
    pv_datasets = [
        {"id": "pv1", "name": "Price Volume Data for Equity", "field_count": 23, "user_count": 5326, "alpha_count": 255480},
        {"id": "pv37", "name": "Equity Interval Data", "field_count": 251, "user_count": 777, "alpha_count": 6031},
        {"id": "pv103", "name": "Interval and MOO&MOC statistics", "field_count": 9, "user_count": 93, "alpha_count": 140},
        {"id": "pv106", "name": "Microstructure Spread Data", "field_count": 15, "user_count": 143, "alpha_count": 264},
        {"id": "pv87", "name": "Aggregated dataset", "field_count": 1649, "user_count": 1329, "alpha_count": 12592},
        {"id": "pv96", "name": "Corporate Action Dataset", "field_count": 68, "user_count": 246, "alpha_count": 957},
        {"id": "pv20", "name": "Daily Spot and Cross Rate Data", "field_count": 1200, "user_count": 508, "alpha_count": 2003},
    ]
    
    csv_filename = "dataset/pv_datasets_overview.csv"
    with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['id', 'name', 'field_count', 'user_count', 'alpha_count', 'region', 'delay', 'universe', 'category']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for dataset in pv_datasets:
            writer.writerow({
                'id': dataset['id'],
                'name': dataset['name'],
                'field_count': dataset['field_count'],
                'user_count': dataset['user_count'],
                'alpha_count': dataset['alpha_count'],
                'region': 'EUR',
                'delay': '1',
                'universe': 'TOP2500',
                'category': 'Price Volume'
            })
    
    print(f"已保存 {len(pv_datasets)} 个PV数据集概要到 {csv_filename}")
    return csv_filename

if __name__ == "__main__":
    print("开始保存PV数据字段文件...")
    
    # 保存pv37数据字段
    pv37_file = save_pv37_to_csv()
    
    # 创建pv1摘要
    pv1_file = create_pv1_summary()
    
    # 创建PV数据集列表
    datasets_file = create_pv_datasets_list()
    
    print("\n已创建以下文件：")
    print(f"1. {pv37_file} - pv37数据字段")
    print(f"2. {pv1_file} - pv1关键字段摘要")
    print(f"3. {datasets_file} - PV数据集概览")
    print("\n这些文件可以扔给大语言模型进行分析。")