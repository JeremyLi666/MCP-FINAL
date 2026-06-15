#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WorldQuant BRAIN 通用数据集获取工具
使用官方 MCP 工具获取数据集并保存到本地
支持自定义数据集ID、region、delay和universe参数
"""

import os
import json
import csv
import argparse
import pandas as pd
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path

class UniversalDatasetFetcher:
    """WorldQuant BRAIN 通用数据集获取器"""
    
    def __init__(self, config_file: str = None):
        """
        初始化数据集获取器
        
        Args:
            config_file: 配置文件路径（可选）
        """
        self.config_file = config_file or "user_config.json"
        self.output_dir = "datasets"
        
        # 创建输出目录
        os.makedirs(self.output_dir, exist_ok=True)
        
    def fetch_datasets(self, 
                      instrument_type: str = "EQUITY",
                      region: str = "USA", 
                      delay: int = 1,
                      universe: str = "TOP3000",
                      theme: str = "false",
                      search: Optional[str] = None,
                      save_to_file: bool = True) -> Dict[str, Any]:
        """
        获取可用数据集
        
        Args:
            instrument_type: 工具类型 (EQUITY, FUTURE等)
            region: 地区 (USA, EUR, ASIA等)
            delay: 数据延迟 (0或1)
            universe: 股票池 (TOP3000, TOPCS1600等)
            theme: 主题筛选
            search: 搜索关键词
            save_to_file: 是否保存到文件
            
        Returns:
            数据集信息字典
        """
        try:
            print(f"[DATASETS] 获取数据集 - 参数:")
            print(f"  工具类型: {instrument_type}")
            print(f"  地区: {region}")
            print(f"  延迟: D{delay}")
            print(f"  股票池: {universe}")
            if search:
                print(f"  搜索: {search}")
            
            # 使用 MCP 工具获取数据集
            import sys
            sys.path.append('.')
            
            # 直接调用 MCP 工具
            datasets = mcp__worldquant_brain_platform__get_datasets(
                instrument_type=instrument_type,
                region=region,
                delay=delay,
                universe=universe,
                theme=theme,
                search=search
            )
            
            # 保存到文件
            if save_to_file:
                self._save_datasets(datasets, instrument_type, region, delay, universe, search)
            
            return datasets
            
        except Exception as e:
            print(f"[ERROR] 获取数据集失败: {e}")
            raise
    
    def fetch_datafields(self,
                        instrument_type: str = "EQUITY",
                        region: str = "USA",
                        delay: int = 1,
                        universe: str = "TOP3000",
                        theme: str = "false",
                        dataset_id: Optional[str] = None,
                        data_type: str = "",
                        search: Optional[str] = None,
                        save_to_file: bool = True,
                        output_format: str = "csv") -> Dict[str, Any]:
        """
        获取数据字段
        
        Args:
            instrument_type: 工具类型
            region: 地区
            delay: 数据延迟
            universe: 股票池
            theme: 主题筛选
            dataset_id: 数据集ID（可选）
            data_type: 数据类型筛选
            search: 搜索关键词
            save_to_file: 是否保存到文件
            output_format: 输出格式 (csv, json, excel)
            
        Returns:
            数据字段信息字典
        """
        try:
            print(f"[DATAFIELDS] 获取数据字段 - 参数:")
            print(f"  工具类型: {instrument_type}")
            print(f"  地区: {region}")
            print(f"  延迟: D{delay}")
            print(f"  股票池: {universe}")
            if dataset_id:
                print(f"  数据集ID: {dataset_id}")
            if search:
                print(f"  搜索: {search}")
            
            # 使用 MCP 工具获取数据字段
            from mcp_worldquant_brain_platform import get_datafields
            
            datafields = get_datafields(
                instrument_type=instrument_type,
                region=region,
                delay=delay,
                universe=universe,
                theme=theme,
                dataset_id=dataset_id,
                data_type=data_type,
                search=search
            )
            
            # 保存到文件
            if save_to_file:
                self._save_datafields(datafields, instrument_type, region, delay, universe, 
                                     dataset_id, search, output_format)
            
            return datafields
            
        except Exception as e:
            print(f"[ERROR] 获取数据字段失败: {e}")
            raise
    
    def _save_datasets(self, data: Dict[str, Any], 
                      instrument_type: str, region: str, 
                      delay: int, universe: str, search: Optional[str]):
        """保存数据集信息到文件"""
        try:
            # 生成文件名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            base_name = f"datasets_{instrument_type}_{region}_D{delay}_{universe}"
            
            if search:
                # 简化搜索词用于文件名
                safe_search = ''.join(c for c in search if c.isalnum())[:20]
                base_name += f"_search{safe_search}"
            
            base_name += f"_{timestamp}"
            
            # 保存JSON文件
            json_filename = f"{self.output_dir}/{base_name}.json"
            with open(json_filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            print(f"[OK] 数据集已保存为JSON: {json_filename}")
            
            # 如果数据中有results，也保存为CSV
            if 'results' in data and isinstance(data['results'], list) and len(data['results']) > 0:
                csv_filename = f"{self.output_dir}/{base_name}.csv"
                df = pd.DataFrame(data['results'])
                df.to_csv(csv_filename, index=False, encoding='utf-8')
                print(f"[OK] 数据集已保存为CSV: {csv_filename}")
                print(f"  找到 {len(data['results'])} 个数据集")
                
                # 显示前几个数据集
                print("\n[DATASET EXAMPLES] 数据集示例:")
                for i, dataset in enumerate(data['results'][:5]):
                    print(f"  {i+1}. {dataset.get('name', 'Unknown')} (ID: {dataset.get('id', 'N/A')})")
                    print(f"     描述: {dataset.get('description', 'No description')[:80]}...")
            
            return json_filename
            
        except Exception as e:
            print(f"[WARNING] 保存数据集文件时发生错误: {e}")
    
    def _save_datafields(self, data: Dict[str, Any],
                        instrument_type: str, region: str, 
                        delay: int, universe: str,
                        dataset_id: Optional[str], search: Optional[str],
                        output_format: str):
        """保存数据字段信息到文件"""
        try:
            # 生成文件名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            base_name = f"datafields_{instrument_type}_{region}_D{delay}_{universe}"
            
            if dataset_id:
                base_name += f"_dataset{dataset_id}"
            if search:
                # 简化搜索词用于文件名
                safe_search = ''.join(c for c in search if c.isalnum())[:20]
                base_name += f"_search{safe_search}"
            
            base_name += f"_{timestamp}"
            
            # 保存JSON文件
            json_filename = f"{self.output_dir}/{base_name}.json"
            with open(json_filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            print(f"[OK] 数据字段已保存为JSON: {json_filename}")
            
            # 如果数据中有results，保存为其他格式
            if 'results' in data and isinstance(data['results'], list) and len(data['results']) > 0:
                if output_format.lower() == "csv":
                    csv_filename = f"{self.output_dir}/{base_name}.csv"
                    df = pd.DataFrame(data['results'])
                    df.to_csv(csv_filename, index=False, encoding='utf-8')
                    print(f"✓ 数据字段已保存为CSV: {csv_filename}")
                elif output_format.lower() == "excel":
                    excel_filename = f"{self.output_dir}/{base_name}.xlsx"
                    df = pd.DataFrame(data['results'])
                    df.to_excel(excel_filename, index=False)
                    print(f"✓ 数据字段已保存为Excel: {excel_filename}")
                
                print(f"  找到 {len(data['results'])} 个数据字段")
                
                # 显示前几个数据字段
                print("\n📊 数据字段示例:")
                for i, field in enumerate(data['results'][:5]):
                    print(f"  {i+1}. {field.get('name', 'Unknown')} (ID: {field.get('id', 'N/A')})")
                    print(f"     类型: {field.get('type', 'N/A')}, 数据集: {field.get('dataset', {}).get('name', 'N/A')}")
            
            return json_filename
            
        except Exception as e:
            print(f"[WARNING] 保存数据字段文件时发生错误: {e}")
    
    def get_dataset_by_id(self, dataset_id: str, save_to_file: bool = True) -> Dict[str, Any]:
        """
        根据数据集ID获取特定数据集
        
        Args:
            dataset_id: 数据集ID
            save_to_file: 是否保存到文件
            
        Returns:
            数据集详细信息
        """
        try:
            print(f"[SEARCH] 获取数据集详情 - ID: {dataset_id}")
            
            # 首先获取所有数据集
            datasets = self.fetch_datasets(save_to_file=False)
            
            # 查找特定数据集
            if 'results' in datasets:
                for dataset in datasets['results']:
                    if dataset.get('id') == dataset_id:
                        print(f"[OK] 找到数据集: {dataset.get('name')}")
                        
                        # 保存到文件
                        if save_to_file:
                            filename = f"{self.output_dir}/dataset_{dataset_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                            with open(filename, 'w', encoding='utf-8') as f:
                                json.dump(dataset, f, indent=2, ensure_ascii=False)
                            print(f"[OK] 数据集详情已保存: {filename}")
                        
                        return dataset
            
            print(f"[ERROR] 未找到数据集ID: {dataset_id}")
            return {}
            
        except Exception as e:
            print(f"[ERROR] 获取数据集详情失败: {e}")
            raise

def main():
    """主函数：命令行接口"""
    parser = argparse.ArgumentParser(description='WorldQuant BRAIN 通用数据集获取工具')
    parser.add_argument('--action', type=str, default='datasets',
                       choices=['datasets', 'datafields', 'dataset-by-id'],
                       help='执行的操作: datasets(获取数据集), datafields(获取数据字段), dataset-by-id(根据ID获取数据集)')
    
    # 通用参数
    parser.add_argument('--instrument-type', type=str, default='EQUITY',
                       help='工具类型 (EQUITY, FUTURE等)')
    parser.add_argument('--region', type=str, default='USA',
                       help='地区 (USA, EUR, ASIA等)')
    parser.add_argument('--delay', type=int, default=1,
                       help='数据延迟 (0或1)')
    parser.add_argument('--universe', type=str, default='TOP3000',
                       help='股票池 (TOP3000, TOPCS1600等)')
    parser.add_argument('--theme', type=str, default='false',
                       help='主题筛选')
    parser.add_argument('--search', type=str, default=None,
                       help='搜索关键词')
    
    # 数据字段特定参数
    parser.add_argument('--dataset-id', type=str, default=None,
                       help='数据集ID（用于获取特定数据集的数据字段）')
    parser.add_argument('--data-type', type=str, default='',
                       help='数据类型筛选')
    parser.add_argument('--output-format', type=str, default='csv',
                       choices=['csv', 'json', 'excel'],
                       help='输出格式')
    
    # 数据集ID特定参数
    parser.add_argument('--target-dataset-id', type=str, default=None,
                       help='要获取的特定数据集ID')
    
    # 输出选项
    parser.add_argument('--no-save', action='store_true',
                       help='不保存到文件（仅显示结果）')
    parser.add_argument('--output-dir', type=str, default='datasets',
                       help='输出目录')
    
    args = parser.parse_args()
    
    # 创建获取器
    fetcher = UniversalDatasetFetcher()
    fetcher.output_dir = args.output_dir
    
    try:
        if args.action == 'datasets':
            # 获取数据集
            result = fetcher.fetch_datasets(
                instrument_type=args.instrument_type,
                region=args.region,
                delay=args.delay,
                universe=args.universe,
                theme=args.theme,
                search=args.search,
                save_to_file=not args.no_save
            )
            
        elif args.action == 'datafields':
            # 获取数据字段
            result = fetcher.fetch_datafields(
                instrument_type=args.instrument_type,
                region=args.region,
                delay=args.delay,
                universe=args.universe,
                theme=args.theme,
                dataset_id=args.dataset_id,
                data_type=args.data_type,
                search=args.search,
                save_to_file=not args.no_save,
                output_format=args.output_format
            )
            
        elif args.action == 'dataset-by-id':
            # 根据ID获取数据集
            if not args.target_dataset_id:
                print("[ERROR] 请使用 --target-dataset-id 参数指定数据集ID")
                return
            
            result = fetcher.get_dataset_by_id(
                dataset_id=args.target_dataset_id,
                save_to_file=not args.no_save
            )
        
        print("\n[SUCCESS] 操作完成！")
        
    except Exception as e:
        print(f"[ERROR] 执行过程中发生错误: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())