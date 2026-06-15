# WorldQuant BRAIN 通用数据集获取工具使用指南

## 概述

本工具是一个通用的数据集获取脚本，使用 WorldQuant BRAIN 官方 API 获取数据并保存到本地。支持自定义数据集ID、region、delay和universe参数。

## 功能特性

1. **获取数据集列表** - 获取特定参数下的所有可用数据集
2. **获取数据字段** - 获取数据集中的数据字段信息
3. **按ID获取数据集** - 根据数据集ID获取特定数据集详情
4. **多种输出格式** - 支持 JSON、CSV、Excel 格式
5. **参数高度可定制** - 支持自定义所有关键参数

## 安装要求

```bash
# 确保已安装必要的Python包
pip install pandas requests
```

## 快速开始

### 1. 获取数据集列表

```bash
# 获取美国EQUITY市场TOP3000股票池的D1延迟数据集
python universal_dataset_fetcher.py --action datasets

# 获取欧洲市场数据
python universal_dataset_fetcher.py --action datasets --region EUR --universe TOPCS1600

# 搜索特定数据集
python universal_dataset_fetcher.py --action datasets --search "sentiment"
```

### 2. 获取数据字段

```bash
# 获取所有数据字段
python universal_dataset_fetcher.py --action datafields

# 获取特定数据集的数据字段
python universal_dataset_fetcher.py --action datafields --dataset-id "your_dataset_id"

# 获取特定类型的数据字段
python universal_dataset_fetcher.py --action datafields --data-type "MATRIX"
```

### 3. 按ID获取数据集详情

```bash
python universal_dataset_fetcher.py --action dataset-by-id --target-dataset-id "dataset_12345"
```

## 参数详解

### 通用参数

| 参数 | 说明 | 默认值 | 示例 |
|------|------|--------|------|
| `--action` | 执行的操作 | `datasets` | `datasets`, `datafields`, `dataset-by-id` |
| `--instrument-type` | 工具类型 | `EQUITY` | `EQUITY`, `FUTURE`, `OPTION` |
| `--region` | 地区 | `USA` | `USA`, `EUR`, `ASIA`, `CHN` |
| `--delay` | 数据延迟 | `1` | `0` (实时), `1` (延迟1天) |
| `--universe` | 股票池 | `TOP3000` | `TOP3000`, `TOPCS1600`, `TOP500` |
| `--theme` | 主题筛选 | `false` | `false`, `true`, `specific_theme` |
| `--search` | 搜索关键词 | `None` | `"sentiment"`, `"fundamental"` |
| `--no-save` | 不保存到文件 | `False` | 添加此参数仅显示结果 |
| `--output-dir` | 输出目录 | `datasets` | `./my_data/` |

### 数据字段特定参数

| 参数 | 说明 | 默认值 | 示例 |
|------|------|--------|------|
| `--dataset-id` | 数据集ID | `None` | `"dataset_12345"` |
| `--data-type` | 数据类型筛选 | `""` | `"MATRIX"`, `"SCALAR"` |
| `--output-format` | 输出格式 | `csv` | `csv`, `json`, `excel` |

### 数据集ID特定参数

| 参数 | 说明 | 默认值 | 示例 |
|------|------|--------|------|
| `--target-dataset-id` | 要获取的特定数据集ID | `None` | `"dataset_67890"` |

## 参数设置指南

### 1. Region（地区）设置

WorldQuant BRAIN 支持多个地区，常见选项包括：

- **USA** - 美国市场
- **EUR** - 欧洲市场
- **ASIA** - 亚洲市场（不包括中国）
- **CHN** - 中国市场
- **JPN** - 日本市场
- **KOR** - 韩国市场

### 2. Universe（股票池）设置

不同地区有不同的股票池：

**美国市场 (USA):**
- `TOP3000` - 前3000只股票（最常用）
- `TOP500` - 前500只股票
- `TOP100` - 前100只股票

**欧洲市场 (EUR):**
- `TOPCS1600` - 前1600只股票
- `TOP600` - 前600只股票

**亚洲市场 (ASIA):**
- `TOP2000` - 前2000只股票

### 3. Delay（延迟）设置

- `0` - 实时数据（需要特殊权限）
- `1` - 延迟1天的数据（最常用）

### 4. Instrument Type（工具类型）设置

- `EQUITY` - 股票（最常用）
- `FUTURE` - 期货
- `OPTION` - 期权
- `INDEX` - 指数

### 5. 数据集ID获取方法

要获取数据集ID，可以先运行：

```bash
python universal_dataset_fetcher.py --action datasets --region USA --universe TOP3000
```

查看输出中的数据集ID，然后使用该ID获取详细数据字段：

```bash
python universal_dataset_fetcher.py --action datafields --dataset-id "found_dataset_id"
```

## 高级用法示例

### 示例1：获取美国情绪数据

```bash
python universal_dataset_fetcher.py --action datasets \
  --region USA \
  --universe TOP3000 \
  --delay 1 \
  --search "sentiment"
```

### 示例2：获取欧洲基本面数据字段

```bash
python universal_dataset_fetcher.py --action datafields \
  --region EUR \
  --universe TOPCS1600 \
  --delay 1 \
  --data-type "MATRIX" \
  --search "fundamental" \
  --output-format excel
```

### 示例3：批量获取不同地区数据

创建一个脚本 `batch_fetch.sh`：

```bash
#!/bin/bash
# 获取美国数据
python universal_dataset_fetcher.py --action datasets --region USA --universe TOP3000
python universal_dataset_fetcher.py --action datafields --region USA --universe TOP3000

# 获取欧洲数据
python universal_dataset_fetcher.py --action datasets --region EUR --universe TOPCS1600
python universal_dataset_fetcher.py --action datafields --region EUR --universe TOPCS1600

# 获取亚洲数据
python universal_dataset_fetcher.py --action datasets --region ASIA --universe TOP2000
python universal_dataset_fetcher.py --action datafields --region ASIA --universe TOP2000
```

## 输出文件说明

### 数据集文件命名规则

```
datasets_{instrument_type}_{region}_D{delay}_{universe}_{timestamp}.json
datasets_{instrument_type}_{region}_D{delay}_{universe}_{timestamp}.csv
```

示例：`datasets_EQUITY_USA_D1_TOP3000_20250308_154500.json`

### 数据字段文件命名规则

```
datafields_{instrument_type}_{region}_D{delay}_{universe}_{additional_info}_{timestamp}.json
datafields_{instrument_type}_{region}_D{delay}_{universe}_{additional_info}_{timestamp}.csv
```

示例：`datafields_EQUITY_USA_D1_TOP3000_searchsentiment_20250308_154500.csv`

## 文件结构

```
项目目录/
├── universal_dataset_fetcher.py  # 主脚本
├── datasets/                     # 输出目录（自动创建）
│   ├── datasets_EQUITY_USA_D1_TOP3000_20250308_154500.json
│   ├── datasets_EQUITY_USA_D1_TOP3000_20250308_154500.csv
│   └── datafields_EQUITY_USA_D1_TOP3000_20250308_154600.csv
├── user_config.json             # 配置文件（可选）
└── DATASET_FETCHER_GUIDE.md    # 本指南
```

## 配置文件（可选）

创建 `user_config.json` 文件保存认证信息：

```json
{
  "email": "your_email@example.com",
  "password": "your_password"
}
```

## 故障排除

### 1. 认证失败
- 确保已正确配置 `user_config.json` 文件
- 检查网络连接
- 验证账号密码是否正确

### 2. 无数据返回
- 检查参数组合是否有效
- 某些地区/股票池组合可能没有数据
- 尝试不同的搜索关键词

### 3. 文件保存失败
- 检查输出目录权限
- 确保磁盘有足够空间
- 检查文件名是否包含非法字符

### 4. API限制
- BRAIN API可能有请求频率限制
- 如果遇到限制，添加延迟：`time.sleep(1)`

## 最佳实践

1. **参数验证** - 在运行前验证参数组合的有效性
2. **增量获取** - 定期获取新数据，避免重复下载
3. **数据备份** - 定期备份获取的数据
4. **错误处理** - 使用try-catch处理网络错误
5. **日志记录** - 记录每次获取的参数和结果

## 与BRAIN金字塔的关系

在BRAIN平台中，数据集的选择直接影响金字塔点亮：
- **地区 × 数据类别 × 延迟 = 一个金字塔**
- 例如：美国情绪D1数据对应一个金字塔类别
- 使用本工具探索不同组合，帮助点亮更多金字塔

## 支持的数据类别

通过搜索关键词可以找到特定类型的数据：

- **基本面数据**: `fundamental`, `financial`, `balance`
- **情绪数据**: `sentiment`, `news`, `social`
- **价格数据**: `price`, `volume`, `return`
- **技术指标**: `technical`, `indicator`, `moving`
- **另类数据**: `alternative`, `satellite`, `web`

## 更新日志

- v1.0 (2025-03-08): 初始版本发布
- 支持自定义参数获取数据集和数据字段
- 支持多种输出格式
- 完整的命令行接口

## 获取帮助

如有问题，请参考：
1. WorldQuant BRAIN 官方文档
2. BRAIN论坛中的数据集相关讨论
3. 本工具的 `--help` 参数：`python universal_dataset_fetcher.py --help`