#!/usr/bin/env python3
"""
检查数据库中 generation_time 字段的当前状态
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import LeaderboardEntry, Model, Provider

def check_generation_time_status():
    app = create_app('development')
    
    with app.app_context():
        print("=" * 80)
        print("Generation Time 字段状态检查")
        print("=" * 80)
        
        categories = [
            ('t2v_no_audio', '文本转视频 - 无音频', 't2v', False),
            ('t2v_with_audio', '文本转视频 - 带音频', 't2v', True),
            ('i2v_no_audio', '图像转视频 - 无音频', 'i2v', False),
            ('i2v_with_audio', '图像转视频 - 带音频', 'i2v', True),
        ]
        
        total_with_time = 0
        total_without_time = 0
        
        for key, name, category, with_audio in categories:
            print(f"\n{'=' * 80}")
            print(f"【{name}】")
            print(f"{'=' * 80}")
            
            entries = LeaderboardEntry.query.filter_by(
                category=category,
                with_audio=with_audio
            ).order_by(LeaderboardEntry.elo_rank.asc()).all()
            
            count_with_time = sum(1 for e in entries if e.generation_time is not None)
            count_without_time = len(entries) - count_with_time
            
            total_with_time += count_with_time
            total_without_time += count_without_time
            
            print(f"总数: {len(entries)}")
            print(f"有 generation_time: {count_with_time}")
            print(f"无 generation_time: {count_without_time}")
            
            if count_with_time > 0:
                print(f"\n有 generation_time 的前5条记录:")
                print(f"{'排名':<6} {'ELO':<8} {'生成时间(s)':<12} {'模型名':<40}")
                print("-" * 80)
                
                for entry in entries:
                    if entry.generation_time is not None:
                        model = Model.query.get(entry.model_id)
                        print(f"{entry.elo_rank or '-':<6} {entry.elo_score or '-':<8} {entry.generation_time:<12.1f} {model.display_name[:38] if model else 'N/A':<40}")
                        count_with_time -= 1
                        if count_with_time <= 0:
                            break
            
            if count_without_time > 0:
                print(f"\n无 generation_time 的前10条记录:")
                print(f"{'排名':<6} {'ELO':<8} {'模型名':<40} {'价格($/min)':<15}")
                print("-" * 80)
                
                count_shown = 0
                for entry in entries:
                    if entry.generation_time is None:
                        model = Model.query.get(entry.model_id)
                        price_str = f"{entry.price_per_minute:.2f}" if entry.price_per_minute else "N/A"
                        print(f"{entry.elo_rank or '-':<6} {entry.elo_score or '-':<8} {model.display_name[:38] if model else 'N/A':<40} {price_str:<15}")
                        count_shown += 1
                        if count_shown >= 10:
                            break
        
        print(f"\n{'=' * 80}")
        print("汇总统计")
        print(f"{'=' * 80}")
        print(f"有 generation_time 的记录: {total_with_time}")
        print(f"无 generation_time 的记录: {total_without_time}")
        
        return total_with_time, total_without_time

if __name__ == '__main__':
    check_generation_time_status()
