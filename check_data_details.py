#!/usr/bin/env python3
"""
详细检查数据库中的数据
"""

import sys
import os
import logging
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

logging.getLogger('sqlalchemy.engine').setLevel(logging.WARNING)

from app import create_app, db
from app.models import LeaderboardEntry, Model, Provider

def check_data():
    app = create_app('production')
    
    with app.app_context():
        print("=" * 80)
        print("数据库数据详细检查")
        print("=" * 80)
        
        # 检查四个分类的数据
        categories = [
            ('t2v_no_audio', '文本转视频 - 无音频', 't2v', False),
            ('t2v_with_audio', '文本转视频 - 带音频', 't2v', True),
            ('i2v_no_audio', '图像转视频 - 无音频', 'i2v', False),
            ('i2v_with_audio', '图像转视频 - 带音频', 'i2v', True),
        ]
        
        for key, name, category, with_audio in categories:
            print(f"\n{'=' * 80}")
            print(f"【{name}】")
            print(f"{'=' * 80}")
            
            entries = LeaderboardEntry.query.filter_by(
                category=category,
                with_audio=with_audio
            ).order_by(LeaderboardEntry.elo_rank.asc()).all()
            
            print(f"总数: {len(entries)}")
            print(f"\n前20条记录:")
            print(f"{'排名':<6} {'ELO':<8} {'模型名':<40} {'提供商':<20}")
            print("-" * 80)
            
            for i, entry in enumerate(entries[:20], 1):
                model = Model.query.get(entry.model_id)
                provider = Provider.query.get(model.provider_id) if model else None
                print(f"{entry.elo_rank or '-':<6} {entry.elo_score or '-':<8} {model.display_name[:38] if model else 'N/A':<40} {provider.display_name[:18] if provider else 'N/A':<20}")
            
            # 显示第15名
            if len(entries) >= 15:
                entry_15 = entries[14]
                model_15 = Model.query.get(entry_15.model_id)
                provider_15 = Provider.query.get(model_15.provider_id) if model_15 else None
                print(f"\n第15名详情:")
                print(f"  排名: {entry_15.elo_rank}")
                print(f"  ELO: {entry_15.elo_score}")
                print(f"  模型: {model_15.display_name if model_15 else 'N/A'}")
                print(f"  提供商: {provider_15.display_name if provider_15 else 'N/A'}")
                print(f"  价格: {entry_15.price_per_minute}")
                print(f"  生成时间: {entry_15.generation_time}")

if __name__ == '__main__':
    check_data()
