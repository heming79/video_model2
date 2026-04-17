import sys
from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry

EXPECTED_COUNTS = {
    't2v_no_audio': 80,
    't2v_with_audio': 25,
    'i2v_no_audio': 74,
    'i2v_with_audio': 23,
}

REFERENCE_DATA = {
    't2v_no_audio': [
        {'rank': 1, 'model': 'HappyHorse-1.0', 'elo': 1361},
        {'rank': 2, 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1268},
        {'rank': 3, 'model': 'Kling 3.0 1080p (Pro)', 'elo': 1247},
        {'rank': 4, 'model': 'SkyReels V4', 'elo': 1234},
        {'rank': 5, 'model': 'grok-imagine-video', 'elo': 1232},
    ],
    't2v_with_audio': [
        {'rank': 1, 'model': 'HappyHorse-1.0', 'elo': 1361},
        {'rank': 2, 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1268},
        {'rank': 3, 'model': 'Kling 3.0 1080p (Pro)', 'elo': 1247},
    ],
    'i2v_no_audio': [
        {'rank': 1, 'model': 'HappyHorse-1.0', 'elo': 1398},
        {'rank': 2, 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1347},
        {'rank': 3, 'model': 'grok-imagine-video', 'elo': 1326},
    ],
    'i2v_with_audio': [
        {'rank': 1, 'model': 'HappyHorse-1.0', 'elo': 1398},
        {'rank': 2, 'model': 'Dreamina Seedance 2.0 720p', 'elo': 1347},
    ],
}

def get_category_name(category, with_audio):
    audio_str = 'with_audio' if with_audio else 'no_audio'
    return f"{category}_{audio_str}"

def verify_counts():
    print("=" * 60)
    print("数据数量验证")
    print("=" * 60)
    
    actual_counts = {
        't2v_no_audio': LeaderboardEntry.query.filter_by(category='t2v', with_audio=False).count(),
        't2v_with_audio': LeaderboardEntry.query.filter_by(category='t2v', with_audio=True).count(),
        'i2v_no_audio': LeaderboardEntry.query.filter_by(category='i2v', with_audio=False).count(),
        'i2v_with_audio': LeaderboardEntry.query.filter_by(category='i2v', with_audio=True).count(),
    }
    
    all_match = True
    results = {}
    
    for key, expected in EXPECTED_COUNTS.items():
        actual = actual_counts[key]
        match = actual == expected
        if not match:
            all_match = False
        
        status = '✓' if match else '✗'
        category_display = key.replace('_', ' ').title()
        print(f"  {status} {category_display}: 预期 {expected}, 实际 {actual}")
        
        results[key] = {
            'expected': expected,
            'actual': actual,
            'match': match
        }
    
    return all_match, results, actual_counts

def verify_sample_data():
    print("\n" + "=" * 60)
    print("样本数据验证 (检查前5条记录)")
    print("=" * 60)
    
    all_valid = True
    
    for category in ['t2v', 'i2v']:
        for with_audio in [False, True]:
            key = get_category_name(category, with_audio)
            entries = LeaderboardEntry.query.filter_by(
                category=category, 
                with_audio=with_audio
            ).order_by(LeaderboardEntry.elo_rank.asc()).limit(5).all()
            
            category_display = key.replace('_', ' ').title()
            print(f"\n  {category_display}:")
            
            if not entries:
                print(f"    ⚠ 没有找到数据")
                all_valid = False
                continue
            
            for entry in entries:
                model_name = entry.model.display_name if entry.model else 'Unknown'
                print(f"    排名 {entry.elo_rank or '--'}: {model_name} (ELO: {entry.elo_score or '--'})")
    
    return all_valid

def get_statistics():
    print("\n" + "=" * 60)
    print("数据库统计")
    print("=" * 60)
    
    stats = {
        'providers': Provider.query.count(),
        'models': Model.query.count(),
        'leaderboard_entries': LeaderboardEntry.query.count(),
    }
    
    print(f"  提供商总数: {stats['providers']}")
    print(f"  模型总数: {stats['models']}")
    print(f"  排行榜条目总数: {stats['leaderboard_entries']}")
    
    return stats

def verify_all():
    app = create_app('development')
    
    with app.app_context():
        print("\n开始数据验证...\n")
        
        counts_match, count_results, actual_counts = verify_counts()
        sample_valid = verify_sample_data()
        stats = get_statistics()
        
        print("\n" + "=" * 60)
        print("验证结果摘要")
        print("=" * 60)
        
        if counts_match:
            print("  ✓ 所有数据数量验证通过！")
        else:
            print("  ✗ 数据数量不匹配！")
        
        print(f"\n详细信息:")
        for key, result in count_results.items():
            status = '✓' if result['match'] else '✗'
            display = key.replace('_', ' ').title()
            print(f"  {status} {display}: {result['actual']}/{result['expected']}")
        
        print("\n" + "=" * 60)
        
        return counts_match

if __name__ == '__main__':
    success = verify_all()
    sys.exit(0 if success else 1)