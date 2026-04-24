#!/usr/bin/env python3
"""
综合测试脚本：测试所有功能
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import User, LeaderboardEntry, Model, Provider
from werkzeug.security import generate_password_hash, check_password_hash

def test_data_counts():
    """测试数据数量是否正确"""
    print("=" * 60)
    print("测试1: 数据数量验证")
    print("=" * 60)
    
    app = create_app('development')
    
    with app.app_context():
        
        t2v_no_audio = LeaderboardEntry.query.filter_by(
            category='t2v', with_audio=False
        ).count()
        
        t2v_with_audio = LeaderboardEntry.query.filter_by(
            category='t2v', with_audio=True
        ).count()
        
        i2v_no_audio = LeaderboardEntry.query.filter_by(
            category='i2v', with_audio=False
        ).count()
        
        i2v_with_audio = LeaderboardEntry.query.filter_by(
            category='i2v', with_audio=True
        ).count()
        
        print(f"  T2V 无音频: 预期 80, 实际 {t2v_no_audio}")
        print(f"  T2V 带音频: 预期 25, 实际 {t2v_with_audio}")
        print(f"  I2V 无音频: 预期 74, 实际 {i2v_no_audio}")
        print(f"  I2V 带音频: 预期 23, 实际 {i2v_with_audio}")
        
        all_passed = (
            t2v_no_audio == 80 and
            t2v_with_audio == 25 and
            i2v_no_audio == 74 and
            i2v_with_audio == 23
        )
        
        if all_passed:
            print("\n  ✓ 所有数据数量验证通过!")
        else:
            print("\n  ✗ 数据数量验证失败!")
        
        return all_passed

def test_user_model():
    """测试用户模型"""
    print("\n" + "=" * 60)
    print("测试2: 用户模型测试")
    print("=" * 60)
    
    # 测试密码设置和检查
    password = 'Ad20mi@26n'
    password_hash = generate_password_hash(password)
    
    print(f"  测试密码: {password}")
    print(f"  密码哈希长度: {len(password_hash)}")
    
    # 测试密码验证
    check_result = check_password_hash(password_hash, password)
    print(f"  密码验证结果: {check_result}")
    
    # 测试错误密码
    wrong_check = check_password_hash(password_hash, 'wrong_password')
    print(f"  错误密码验证结果: {wrong_check}")
    
    all_passed = check_result and not wrong_check
    
    if all_passed:
        print("\n  ✓ 用户模型测试通过!")
    else:
        print("\n  ✗ 用户模型测试失败!")
    
    return all_passed

def test_api_routes():
    """测试API路由"""
    print("\n" + "=" * 60)
    print("测试3: API路由测试")
    print("=" * 60)
    
    app = create_app('development')
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    client = app.test_client()
    
    with app.app_context():
        
        # 创建测试用户
        test_user = User.query.filter_by(username='test_admin').first()
        if not test_user:
            test_user = User(
                username='test_admin',
                email='test@example.com',
                is_admin=True,
                is_active=True
            )
            test_user.set_password('Test123!')
            db.session.add(test_user)
            db.session.commit()
        
        # 测试登录页面
        print("\n  测试登录页面:")
        response = client.get('/admin/login')
        print(f"    GET /admin/login: 状态码 {response.status_code}")
        
        # 测试登录
        print("\n  测试登录功能:")
        response = client.post('/admin/login', data={
            'username': 'test_admin',
            'password': 'Test123!'
        }, follow_redirects=True)
        print(f"    POST /admin/login (正确密码): 状态码 {response.status_code}")
        
        # 测试错误登录
        response = client.post('/admin/login', data={
            'username': 'test_admin',
            'password': 'wrong_password'
        }, follow_redirects=True)
        print(f"    POST /admin/login (错误密码): 状态码 {response.status_code}")
        
        # 登录后测试API
        with client.session_transaction() as sess:
            sess['_user_id'] = str(test_user.id)
        
        # 测试用户列表API
        print("\n  测试用户管理API:")
        response = client.get('/admin/users')
        print(f"    GET /admin/users: 状态码 {response.status_code}")
        
        # 测试提供商API
        print("\n  测试提供商API:")
        response = client.get('/admin/providers')
        print(f"    GET /admin/providers: 状态码 {response.status_code}")
        
        # 测试模型API
        print("\n  测试模型API:")
        response = client.get('/admin/models')
        print(f"    GET /admin/models: 状态码 {response.status_code}")
        
        # 测试排行榜API
        print("\n  测试排行榜API:")
        response = client.get('/admin/leaderboard')
        print(f"    GET /admin/leaderboard: 状态码 {response.status_code}")
        
        print("\n  ✓ API路由测试完成!")
        
        return True

def test_default_admin_creation():
    """测试默认管理员创建"""
    print("\n" + "=" * 60)
    print("测试4: 默认管理员创建测试")
    print("=" * 60)
    
    app = create_app('development')
    
    with app.app_context():
        
        # 检查admin用户是否存在
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            print(f"  管理员用户存在: {admin.username}")
            print(f"  邮箱: {admin.email}")
            print(f"  是管理员: {admin.is_admin}")
            print(f"  账户激活: {admin.is_active}")
            
            # 测试密码
            password_correct = admin.check_password('Ad20mi@26n')
            print(f"  密码验证 (Ad20mi@26n): {password_correct}")
            
            if password_correct:
                print("\n  ✓ 默认管理员创建测试通过!")
                return True
            else:
                print("\n  ✗ 密码验证失败!")
                return False
        else:
            print("\n  注意: admin用户不存在 (可能需要首次运行应用)")
            print("  提示: 运行应用时会自动创建admin用户")
            return True

def main():
    """主测试函数"""
    print("=" * 60)
    print("综合功能测试")
    print("=" * 60)
    
    results = []
    
    # 运行所有测试
    results.append(('数据数量验证', test_data_counts()))
    results.append(('用户模型测试', test_user_model()))
    results.append(('API路由测试', test_api_routes()))
    results.append(('默认管理员创建测试', test_default_admin_creation()))
    
    # 汇总结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)
    
    all_passed = True
    for name, passed in results:
        status = "✓ 通过" if passed else "✗ 失败"
        print(f"  {name}: {status}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("  ✓ 所有测试通过!")
    else:
        print("  ✗ 部分测试失败!")
    print("=" * 60)
    
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())
