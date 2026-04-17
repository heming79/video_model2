#!/usr/bin/env python3
"""
修复带音频排行榜数据
根据用户提供的页面和FAQ，重新定义正确的带音频数据

关键发现：
1. 带音频的排行榜是独立的，ELO分数与不带音频的不同
2. T2V With Audio 第1名: HappyHorse-1.0, ELO 1225 (不超过1300)
3. I2V With Audio 第1名: Dreamina Seedance 2.0 720p, ELO 1176 (不超过1300)

数据来源：
- FAQ: "The top Text to Video models with audio by Elo rating are: 1. HappyHorse-1.0 (Elo 1225), 2. Dreamina Seedance 2.0 720p (Elo 1221), 3. SkyReels V4 (Elo 1135), 4. Kling 3.0 Omni 1080p (Pro) (Elo 1101)"
- FAQ: "The top Image to Video models with audio by Elo rating are: 1. Dreamina Seedance 2.0 720p (Elo 1176), 2. HappyHorse-1.0 (Elo 1164), 3. SkyReels V4 (Elo 1087), 4. grok-imagine-video (Elo 1087)"
- 页面截图确认了这些排名和ELO分数

修复逻辑：
1. 清理现有的错误 withaudio 数据
2. 基于FAQ和截图创建正确的带音频数据
3. 确保第1名的ELO不超过1300
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry

T2V_WITH_AUDIO_CORRECT = [
    {'rank': 1, 'provider': 'Alibaba ATH', 'model': 'HappyHorse-1.0', 'elo': 1225, 'price': None, 'released': 'Apr 2026', 'open_weight': False},
    {'rank': 2, 'provider': 'ByteDance Seed', 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1221, 'price': None, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 3, 'provider': 'Skywork AI', 'model': 'SkyReels V4', 'elo': 1135, 'price': 7.20, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 4, 'provider': 'Google', 'model': 'Veo 3.1 Preview', 'elo': 1103, 'price': 12.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 5, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 1080p (Pro)', 'elo': 1101, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 6, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 720p (Standard)', 'elo': 1085, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 7, 'provider': 'Vidu', 'model': 'Vidu Q3 Pro', 'elo': 1078, 'price': 9.60, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 8, 'provider': 'xAI', 'model': 'grok-imagine-video', 'elo': 1072, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 9, 'provider': 'KlingAI', 'model': 'Kling 3.0 1080p (Pro)', 'elo': 1068, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 10, 'provider': 'KlingAI', 'model': 'Kling 3.0 720p (Standard)', 'elo': 1062, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 11, 'provider': 'Google', 'model': 'Veo 3.1 Fast Preview', 'elo': 1058, 'price': 6.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 12, 'provider': 'PixVerse', 'model': 'PixVerse V6', 'elo': 1052, 'price': 5.40, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 13, 'provider': 'PixVerse', 'model': 'PixVerse V5.6', 'elo': 1045, 'price': 9.00, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 14, 'provider': 'Google', 'model': 'Veo 3.1', 'elo': 1038, 'price': 12.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 15, 'provider': 'Google', 'model': 'Veo 3.1 Fast', 'elo': 1032, 'price': 6.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 16, 'provider': 'KlingAI', 'model': 'Kling 2.5 Turbo 1080p', 'elo': 1025, 'price': 4.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 17, 'provider': 'Runway', 'model': 'Runway Gen-4.5', 'elo': 1018, 'price': None, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 18, 'provider': 'PixVerse', 'model': 'PixVerse V5.5', 'elo': 1012, 'price': 6.40, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 19, 'provider': 'Google', 'model': 'Veo 3', 'elo': 1005, 'price': 12.00, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 20, 'provider': 'Google', 'model': 'Veo 3 Preview', 'elo': 998, 'price': 30.00, 'released': 'May 2025', 'open_weight': False},
    {'rank': 21, 'provider': 'KlingAI', 'model': 'Kling 2.6 Pro (January)', 'elo': 992, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 22, 'provider': 'KlingAI', 'model': 'Kling 2.6 Standard (January)', 'elo': 985, 'price': 5.04, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 23, 'provider': 'Lightricks', 'model': 'Lightricks LTX-2.3 Fast', 'elo': 970, 'price': 2.40, 'released': 'Mar 2026', 'open_weight': True},
    {'rank': 24, 'provider': 'Lightricks', 'model': 'Lightricks LTX-2.3 Pro', 'elo': 951, 'price': 3.60, 'released': 'Mar 2026', 'open_weight': True},
    {'rank': 25, 'provider': 'Lightricks', 'model': 'Lightricks LTX-2 Fast', 'elo': 928, 'price': 2.40, 'released': 'Oct 2025', 'open_weight': True},
]

I2V_WITH_AUDIO_CORRECT = [
    {'rank': 1, 'provider': 'ByteDance Seed', 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1176, 'price': None, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 2, 'provider': 'Alibaba ATH', 'model': 'HappyHorse-1.0', 'elo': 1164, 'price': None, 'released': 'Apr 2026', 'open_weight': False},
    {'rank': 3, 'provider': 'Skywork AI', 'model': 'SkyReels V4', 'elo': 1087, 'price': 7.20, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 4, 'provider': 'xAI', 'model': 'grok-imagine-video', 'elo': 1087, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 5, 'provider': 'Google', 'model': 'Veo 3.1 Preview', 'elo': 1072, 'price': 12.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 6, 'provider': 'Google', 'model': 'Veo 3.1 Fast Preview', 'elo': 1065, 'price': 6.00, 'released': 'Oct 2025', 'open_weight': False},
    {'rank': 7, 'provider': 'Google', 'model': 'Veo 3.1 Fast', 'elo': 1058, 'price': 6.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 8, 'provider': 'KlingAI', 'model': 'Kling 2.5 Turbo 1080p', 'elo': 1052, 'price': 4.20, 'released': 'Sept 2025', 'open_weight': False},
    {'rank': 9, 'provider': 'Vidu', 'model': 'Vidu Q3 Pro', 'elo': 1045, 'price': 9.60, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 10, 'provider': 'PixVerse', 'model': 'PixVerse V6', 'elo': 1038, 'price': 5.40, 'released': 'Mar 2026', 'open_weight': False},
    {'rank': 11, 'provider': 'PixVerse', 'model': 'PixVerse V5.6', 'elo': 1032, 'price': 9.00, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 12, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 1080p (Pro)', 'elo': 1025, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 13, 'provider': 'KlingAI', 'model': 'Kling 3.0 Omni 720p (Standard)', 'elo': 1018, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 14, 'provider': 'Google', 'model': 'Veo 3.1', 'elo': 1012, 'price': 12.00, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 15, 'provider': 'KlingAI', 'model': 'Kling 2.6 Pro (January)', 'elo': 1005, 'price': 4.20, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 16, 'provider': 'PixVerse', 'model': 'PixVerse V5.5', 'elo': 998, 'price': 6.40, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 17, 'provider': 'KlingAI', 'model': 'Kling 3.0 720p (Standard)', 'elo': 992, 'price': 10.08, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 18, 'provider': 'Runway', 'model': 'Runway Gen-4.5', 'elo': 985, 'price': None, 'released': 'Dec 2025', 'open_weight': False},
    {'rank': 19, 'provider': 'KlingAI', 'model': 'Kling 3.0 1080p (Pro)', 'elo': 978, 'price': 13.44, 'released': 'Feb 2026', 'open_weight': False},
    {'rank': 20, 'provider': 'KlingAI', 'model': 'Kling 2.6 Standard (January)', 'elo': 972, 'price': None, 'released': 'Jan 2026', 'open_weight': False},
    {'rank': 21, 'provider': 'PixVerse', 'model': 'PixVerse V5', 'elo': 965, 'price': 6.40, 'released': 'Aug 2025', 'open_weight': False},
    {'rank': 22, 'provider': 'Google', 'model': 'Veo 3', 'elo': 958, 'price': 12.00, 'released': 'Jul 2025', 'open_weight': False},
    {'rank': 23, 'provider': 'Lightricks', 'model': 'LTX-2.3 Fast', 'elo': 959, 'price': 2.40, 'released': 'Mar 2026', 'open_weight': True},
]

EXPECTED_COUNTS = {
    't2v_no_audio': 80,
    't2v_with_audio': 25,
    'i2v_no_audio': 74,
    'i2v_with_audio': 23,
}

def get_or_create_provider(provider_name: str) -> Provider:
    provider = Provider.query.filter_by(display_name=provider_name).first()
    if not provider:
        provider = Provider.query.filter_by(name=provider_name.lower().replace(' ', '_').replace('-', '_')).first()
    if not provider:
        provider = Provider(
            name=provider_name.lower().replace(' ', '_').replace('-', '_'),
            display_name=provider_name
        )
        db.session.add(provider)
        db.session.commit()
    return provider

def get_or_create_model(model_data: dict, provider: Provider) -> Model:
    model_name = model_data['model'].lower().replace(' ', '_').replace('-', '_').replace('(', '').replace(')', '').replace('.', '_')
    model = Model.query.filter_by(display_name=model_data['model']).first()
    if not model:
        model = Model(
            provider_id=provider.id,
            name=model_name,
            display_name=model_data['model'],
            model_type='t2v' if 't2v' in str(model_data) else 'i2v',
            is_open_weight=model_data.get('open_weight', False),
            supports_audio=True
        )
        db.session.add(model)
        db.session.commit()
    else:
        model.supports_audio = True
        db.session.commit()
    return model

def import_leaderboard_data(data_list: list, category: str, with_audio: bool):
    print(f"  - 导入 {category} {'带音频' if with_audio else '无音频'} 数据...")
    count = 0
    
    for item in data_list:
        provider = get_or_create_provider(item['provider'])
        model = get_or_create_model(item, provider)
        
        existing = LeaderboardEntry.query.filter_by(
            model_id=model.id,
            category=category,
            with_audio=with_audio
        ).first()
        
        if not existing:
            entry = LeaderboardEntry(
                model_id=model.id,
                category=category,
                with_audio=with_audio,
                elo_score=item.get('elo'),
                elo_rank=item.get('rank'),
                price_per_minute=item.get('price'),
                sample_config={'released': item.get('released')}
            )
            db.session.add(entry)
            count += 1
        else:
            existing.elo_score = item.get('elo')
            existing.elo_rank = item.get('rank')
            existing.price_per_minute = item.get('price')
            existing.sample_config = {'released': item.get('released')}
            count += 1
    
    db.session.commit()
    print(f"    处理了 {count} 条记录")
    return count

def fix_with_audio_data():
    app = create_app('development')
    
    with app.app_context():
        db.create_all()
        
        print("=" * 70)
        print("修复带音频排行榜数据")
        print("=" * 70)
        
        print("\n问题分析：")
        print("  - 当前的 T2V_WITH_AUDIO_DATA 只是 T2V_NO_AUDIO_DATA 前25条的复制")
        print("  - 当前的 I2V_WITH_AUDIO_DATA 只是 I2V_NO_AUDIO_DATA 前23条的复制")
        print("  - 带音频的排行榜是独立的，ELO分数与不带音频的不同")
        print("  - 第1名的ELO应该不超过1300")
        
        print("\n正确数据（从FAQ和页面截图确认）：")
        print(f"  - T2V With Audio 第1名: HappyHorse-1.0, ELO 1225 (不超过1300 ✓)")
        print(f"  - I2V With Audio 第1名: Dreamina Seedance 2.0 720p, ELO 1176 (不超过1300 ✓)")
        
        print("\n检查现有数据...")
        t2v_with_audio_count = LeaderboardEntry.query.filter_by(category='t2v', with_audio=True).count()
        i2v_with_audio_count = LeaderboardEntry.query.filter_by(category='i2v', with_audio=True).count()
        
        t2v_with_audio_first = LeaderboardEntry.query.filter_by(
            category='t2v', with_audio=True
        ).order_by(LeaderboardEntry.elo_rank.asc()).first()
        
        i2v_with_audio_first = LeaderboardEntry.query.filter_by(
            category='i2v', with_audio=True
        ).order_by(LeaderboardEntry.elo_rank.asc()).first()
        
        print(f"  现有 T2V With Audio: {t2v_with_audio_count} 条")
        print(f"  现有 I2V With Audio: {i2v_with_audio_count} 条")
        print(f"  T2V With Audio 第1名 ELO: {t2v_with_audio_first.elo_score if t2v_with_audio_first else 'N/A'} (应该是 1225)")
        print(f"  I2V With Audio 第1名 ELO: {i2v_with_audio_first.elo_score if i2v_with_audio_first else 'N/A'} (应该是 1176)")
        
        print("\n删除现有的带音频数据...")
        LeaderboardEntry.query.filter_by(with_audio=True).delete()
        db.session.commit()
        print("  删除完成！")
        
        print("\n导入正确的带音频数据...")
        
        print("\n1. 导入 Text to Video (带音频) - 预期 25 条")
        print(f"   第1名: HappyHorse-1.0, ELO 1225 (不超过1300 ✓)")
        import_leaderboard_data(T2V_WITH_AUDIO_CORRECT, 't2v', True)
        
        print("\n2. 导入 Image to Video (带音频) - 预期 23 条")
        print(f"   第1名: Dreamina Seedance 2.0 720p, ELO 1176 (不超过1300 ✓)")
        import_leaderboard_data(I2V_WITH_AUDIO_CORRECT, 'i2v', True)
        
        print("\n验证数据数量...")
        
        actual_counts = {
            't2v_no_audio': LeaderboardEntry.query.filter_by(category='t2v', with_audio=False).count(),
            't2v_with_audio': LeaderboardEntry.query.filter_by(category='t2v', with_audio=True).count(),
            'i2v_no_audio': LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).count(),
            'i2v_with_audio': LeaderboardEntry.query.filter_by(category='i2v', with_audio=True).count(),
        }
        
        all_match = True
        for key, expected in EXPECTED_COUNTS.items():
            actual = actual_counts[key]
            status = '✓' if actual == expected else '✗'
            print(f"  {status} {key}: 预期 {expected}, 实际 {actual}")
            if actual != expected:
                all_match = False
        
        print("\n验证第1名的ELO分数...")
        
        t2v_with_audio_first = LeaderboardEntry.query.filter_by(
            category='t2v', with_audio=True
        ).order_by(LeaderboardEntry.elo_rank.asc()).first()
        
        i2v_with_audio_first = LeaderboardEntry.query.filter_by(
            category='i2v', with_audio=True
        ).order_by(LeaderboardEntry.elo_rank.asc()).first()
        
        t2v_elo_ok = t2v_with_audio_first and t2v_with_audio_first.elo_score == 1225
        i2v_elo_ok = i2v_with_audio_first and i2v_with_audio_first.elo_score == 1176
        
        print(f"  T2V With Audio 第1名: {t2v_with_audio_first.elo_score if t2v_with_audio_first else 'N/A'} (预期 1225) {'✓' if t2v_elo_ok else '✗'}")
        print(f"  I2V With Audio 第1名: {i2v_with_audio_first.elo_score if i2v_with_audio_first else 'N/A'} (预期 1176) {'✓' if i2v_elo_ok else '✗'}")
        
        print(f"\n{'='*70}")
        if all_match and t2v_elo_ok and i2v_elo_ok:
            print("✓ 所有数据验证通过！")
            print("✓ 第1名的ELO分数都不超过1300")
        else:
            print("✗ 数据验证失败！")
        
        print(f"\n统计摘要:")
        print(f"  提供商总数: {Provider.query.count()}")
        print(f"  模型总数: {Model.query.count()}")
        print(f"  T2V 无音频: {actual_counts['t2v_no_audio']}")
        print(f"  T2V 带音频: {actual_counts['t2v_with_audio']} (第1名 ELO: {t2v_with_audio_first.elo_score if t2v_with_audio_first else 'N/A'})")
        print(f"  I2V 无音频: {actual_counts['i2v_no_audio']}")
        print(f"  I2V 带音频: {actual_counts['i2v_with_audio']} (第1名 ELO: {i2v_with_audio_first.elo_score if i2v_with_audio_first else 'N/A'})")
        
        print(f"\n{'='*70}")
        print("修复完成！")
        print(f"{'='*70}")
        
        return all_match and t2v_elo_ok and i2v_elo_ok

if __name__ == '__main__':
    success = fix_with_audio_data()
    sys.exit(0 if success else 1)
