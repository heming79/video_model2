#!/usr/bin/env python3
"""
自动化测试脚本：验证系统功能
"""
import json
from app import create_app, db
from app.models import Provider, Model, LeaderboardEntry, User

def test_database_connection():
    """测试数据库连接"""
    app = create_app('development')
    with app.app_context():
        # 测试数据库连接
        try:
            db.session.execute('SELECT 1')
            print("✓ 数据库连接成功")
            return True
        except Exception as e:
            print(f"✗ 数据库连接失败: {str(e)}")
            return False

def test_data_integrity():
    """测试数据完整性"""
    app = create_app('development')
    with app.app_context():
        # 验证数据数量
        providers_count = Provider.query.count()
        models_count = Model.query.count()
        entries_count = LeaderboardEntry.query.count()
        users_count = User.query.count()
        
        print(f"✓ 提供商数量: {providers_count}")
        print(f"✓ 模型数量: {models_count}")
        print(f"✓ 排行榜条目数量: {entries_count}")
        print(f"✓ 用户数量: {users_count}")
        
        assert providers_count > 0, "提供商数据缺失"
        assert models_count > 0, "模型数据缺失"
        assert entries_count > 0, "排行榜数据缺失"
        assert users_count > 0, "用户数据缺失"
        return True

def test_api_endpoints():
    """测试 API 接口"""
    app = create_app('development')
    client = app.test_client()
    
    # 测试 stats 接口
    response = client.get('/api/stats')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'total_models' in data
    assert 'total_providers' in data
    print("✓ API /api/stats 测试通过")
    
    # 测试 leaderboard 接口
    response = client.get('/api/leaderboard/t2v')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    print("✓ API /api/leaderboard/t2v 测试通过")
    
    # 测试 leaderboard with audio 接口
    response = client.get('/api/leaderboard/t2v?with_audio=true')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    print("✓ API /api/leaderboard/t2v?with_audio=true 测试通过")
    
    # 测试 i2v leaderboard 接口
    response = client.get('/api/leaderboard/i2v')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    print("✓ API /api/leaderboard/i2v 测试通过")
    return True

def test_page_loads():
    """测试页面加载"""
    app = create_app('development')
    client = app.test_client()
    
    # 测试首页
    response = client.get('/')
    assert response.status_code == 200
    assert '视频模型对比' in response.data.decode('utf-8')
    print("✓ 首页加载测试通过")
    
    # 测试排行榜页面
    response = client.get('/leaderboard/t2v')
    assert response.status_code == 200
    assert '文生视频 Leaderboard' in response.data.decode('utf-8')
    print("✓ 文生视频排行榜页面加载测试通过")
    
    # 测试对比页面
    response = client.get('/compare')
    assert response.status_code == 200
    assert '模型对比' in response.data.decode('utf-8')
    print("✓ 模型对比页面加载测试通过")
    
    # 测试图生视频排行榜
    response = client.get('/leaderboard/i2v')
    assert response.status_code == 200
    assert '图生视频 Leaderboard' in response.data.decode('utf-8')
    print("✓ 图生视频排行榜页面加载测试通过")
    return True

def test_data_consistency():
    """测试数据一致性"""
    app = create_app('development')
    with app.app_context():
        # 验证模型与提供商的关联
        models = Model.query.all()
        for model in models:
            assert model.provider is not None, f"模型 {model.display_name} 没有关联提供商"
        print("✓ 模型与提供商关联测试通过")
        
        # 验证排行榜条目与模型的关联
        entries = LeaderboardEntry.query.all()
        for entry in entries:
            assert entry.model is not None, f"排行榜条目 {entry.id} 没有关联模型"
        print("✓ 排行榜条目与模型关联测试通过")
        return True

def run_all_tests():
    """运行所有测试"""
    print("开始运行自动化测试...\n")
    
    tests = [
        test_database_connection,
        test_data_integrity,
        test_api_endpoints,
        test_page_loads,
        test_data_consistency
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            result = test()
            if result:
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} 测试失败: {str(e)}")
            failed += 1
        print()
    
    print(f"测试结果: {passed} 通过, {failed} 失败")
    
    if failed == 0:
        print("🎉 所有测试通过！")
    else:
        print("❌ 部分测试失败，请检查")

if __name__ == '__main__':
    # 运行所有测试
    run_all_tests()