import requests
import json
import pandas as pd
import os
from urllib.parse import urljoin

USER_EMAIL = "106223436@qq.com"
USER_PASSWORD = "Ljw040309"
SAVE_DIR = r"D:\Desktop\最牛逼的MCP\datasets"

s = requests.Session()
s.auth = (USER_EMAIL, USER_PASSWORD)

def login():
    # 同之前的登录函数
    ...

def try_fetch_datasets():
    # 尝试多个可能的端点
    possible_endpoints = [
        "/data/fields",
        "/datasets",
        "/fields",
        "/v2/data/fields",
        "/catalog/fields",
        "/api/data/fields"
    ]
    base_url = "https://api.worldquantbrain.com"
    for endpoint in possible_endpoints:
        url = urljoin(base_url, endpoint)
        print(f"尝试访问: {url}")
        response = s.get(url)
        if response.status_code == 200:
            print(f"成功！端点: {endpoint}")
            return response.json()
        else:
            print(f"失败，状态码: {response.status_code}")
    return None

def save_to_csv(data, filename="datasets.csv"):
    # 假设数据是一个包含字段列表的JSON，需要根据实际结构解析
    # 这里需要您根据实际返回格式调整
    if isinstance(data, list):
        df = pd.DataFrame(data)
    elif isinstance(data, dict) and "results" in data:
        df = pd.DataFrame(data["results"])
    else:
        print("未知的数据格式，请手动检查")
        print(json.dumps(data, indent=2)[:500])
        return
    filepath = os.path.join(SAVE_DIR, filename)
    df.to_csv(filepath, index=False)
    print(f"已保存到 {filepath}")

def main():
    os.makedirs(SAVE_DIR, exist_ok=True)
    if not login():
        return
    data = try_fetch_datasets()
    if data:
        save_to_csv(data)
    else:
        print("未找到数据集API，请考虑其他方法。")

if __name__ == "__main__":
    main()