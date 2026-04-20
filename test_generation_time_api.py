#!/usr/bin/env python3
"""
验证 API 返回的数据包含 generation_time
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import requests

def test_api():
    base_url = "http://localhost:5000"
    
    print("=" * 80)
    print("验证 API Generation Time 数据")
    print("=" * 80)
    
    categories = [
        ('t2v', False, 'Text to Video (No Audio)'),
        ('t2v', True, 'Text to Video (With Audio)'),
        ('i2v', False, 'Image to Video (No Audio)'),
        ('i2v', True, 'Image to Video (With Audio)'),
    ]
    
    all_valid = True
    
    for category, with_audio, name in categories:
        print(f"\n【{name}】")
        
        url = f"{base_url}/api/leaderboard/{category}?with_audio={with_audio}"
        response = requests.get(url)
        
        if response.status_code != 200:
            print(f"  ✗ API 请求失败: {response.status_code}")
            all_valid = False
            continue
        
        data = response.json()
        
        if not data:
            print(f"  ✗ 没有数据返回")
            all_valid = False
            continue
        
        count_with_time = sum(1 for item in data if item.get('generation_time') is not None)
        count_without_time = len(data) - count_with_time
        
        print(f"  总数: {len(data)}")
        print(f"  有 generation_time: {count_with_time}")
        print(f"  无 generation_time: {count_without_time}")
        
        if count_without_time > 0:
            print(f"  ✗ 发现 {count_without_time} 条记录缺少 generation_time")
            all_valid = False
        else:
            print(f"  ✓ 所有记录都有 generation_time")
        
        print(f"\n  前5条记录:")
        print(f"  {'排名':<6} {'ELO':<8} {'生成时间(s)':<12} {'价格($/min)':<15} {'模型名':<40}")
        print(f"  {'-' * 85}")
        
        for item in data[:5]:
            time_str = f"{item['generation_time']:.1f}" if item.get('generation_time') else "N/A"
            price_str = f"{item['price_per_minute']:.2f}" if item.get('price_per_minute') else "N/A"
            print(f"  {item.get('elo_rank', '-'):<6} {item.get('elo_score', '-'):<8} {time_str:<12} {price_str:<15} {item.get('display_name', '')[:38]:<40}")
    
    print(f"\n{'=' * 80}")
    print("验证 CompareData API")
    print(f"{'=' * 80}")
    
    compare_url = f"{base_url}/api/compare"
    response = requests.get(compare_url)
    
    if response.status_code == 200:
        compare_data = response.json()
        print(f"CompareData 记录数: {len(compare_data)}")
        
        if compare_data:
            print(f"\n前5条 CompareData 记录:")
            for item in compare_data[:5]:
                print(f"  - 模型ID: {item.get('model_id')}, 分类: {item.get('category')}, 数据类型: {item.get('data_type')}, 值: {item.get('value')}")
        else:
            print("  ⚠ CompareData 为空")
    else:
        print(f"  ✗ API 请求失败: {response.status_code}")
    
    print(f"\n{'=' * 80}")
    if all_valid:
        print("✓ 所有验证通过！")
    else:
        print("✗ 部分验证失败！")
    
    return all_valid

if __name__ == '__main__':
    success = test_api()
    sys.exit(0 if success else 1)
