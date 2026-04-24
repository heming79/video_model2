#!/usr/bin/env python3
"""
测试admin API
"""

import sys
import os
import logging
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

logging.getLogger('sqlalchemy.engine').setLevel(logging.WARNING)

from app import create_app, db
from app.models import User

def test_admin():
    app = create_app('production')
    
    with app.app_context():
        # 检查admin用户
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            print("创建admin用户...")
            admin = User(
                username='admin',
                email='admin@example.com',
                is_admin=True,
                is_active=True
            )
            admin.set_password('Ad20mi@26n')
            db.session.add(admin)
            db.session.commit()
        
        print("=" * 80)
        print("Admin用户信息:")
        print("=" * 80)
        print(f"  用户名: {admin.username}")
        print(f"  邮箱: {admin.email}")
        print(f"  是管理员: {admin.is_admin}")
        print(f"  密码验证 (Ad20mi@26n): {admin.check_password('Ad20mi@26n')}")
        
        # 测试客户端
        client = app.test_client()
        
        print("\n" + "=" * 80)
        print("测试登录页面:")
        print("=" * 80)
        
        response = client.get('/admin/login')
        print(f"  GET /admin/login: 状态码 {response.status_code}")
        
        # 测试登录
        print("\n" + "=" * 80)
        print("测试登录功能:")
        print("=" * 80)
        
        response = client.post('/admin/login', data={
            'username': 'admin',
            'password': 'Ad20mi@26n'
        }, follow_redirects=True)
        print(f"  POST /admin/login (正确密码): 状态码 {response.status_code}")
        
        # 测试错误登录
        response = client.post('/admin/login', data={
            'username': 'admin',
            'password': 'wrong_password'
        }, follow_redirects=True)
        print(f"  POST /admin/login (错误密码): 状态码 {response.status_code}")
        
        # 登录后测试
        with client.session_transaction() as sess:
            sess['_user_id'] = str(admin.id)
        
        print("\n" + "=" * 80)
        print("测试管理页面 (登录后):")
        print("=" * 80)
        
        response = client.get('/admin/')
        print(f"  GET /admin/: 状态码 {response.status_code}")
        
        # 测试API
        print("\n" + "=" * 80)
        print("测试API端点:")
        print("=" * 80)
        
        response = client.get('/api/stats')
        print(f"  GET /api/stats: 状态码 {response.status_code}")
        if response.status_code == 200:
            import json
            data = json.loads(response.data)
            print(f"    数据: {data}")
        
        response = client.get('/api/providers')
        print(f"  GET /api/providers: 状态码 {response.status_code}")
        
        response = client.get('/api/models')
        print(f"  GET /api/models: 状态码 {response.status_code}")
        
        response = client.get('/api/leaderboard')
        print(f"  GET /api/leaderboard: 状态码 {response.status_code}")
        
        print("\n" + "=" * 80)
        print("测试Admin API (需要登录):")
        print("=" * 80)
        
        response = client.get('/admin/users')
        print(f"  GET /admin/users: 状态码 {response.status_code}")
        
        response = client.get('/admin/providers')
        print(f"  GET /admin/providers: 状态码 {response.status_code}")
        
        response = client.get('/admin/models')
        print(f"  GET /admin/models: 状态码 {response.status_code}")
        
        response = client.get('/admin/leaderboard')
        print(f"  GET /admin/leaderboard: 状态码 {response.status_code}")
        
        print("\n" + "=" * 80)
        print("测试完成!")
        print("=" * 80)

if __name__ == '__main__':
    test_admin()
