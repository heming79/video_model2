#!/usr/bin/env python3
"""
数据导出脚本：从 MySQL 数据库导出所有表的数据到 JSON 文件
"""
import json
import os
from datetime import datetime
import pymysql
from dotenv import load_dotenv

load_dotenv()

# MySQL 数据库配置
MYSQL_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': int(os.getenv('DB_PORT', '3306')),
    'user': os.getenv('DB_USER', 'model_analyze'),
    'password': os.getenv('DB_PASSWORD', 'model_anal2026yze'),
    'db': os.getenv('DB_NAME', 'model_analyze'),
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

def export_data():
    """从 MySQL 导出数据"""
    print("开始从 MySQL 导出数据...")
    
    # 连接 MySQL 数据库
    conn = pymysql.connect(**MYSQL_CONFIG)
    
    try:
        cursor = conn.cursor()
        
        # 导出 users 表
        print("导出 users 表...")
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        
        # 导出 providers 表
        print("导出 providers 表...")
        cursor.execute("SELECT * FROM providers")
        providers = cursor.fetchall()
        
        # 导出 models 表
        print("导出 models 表...")
        cursor.execute("SELECT * FROM models")
        models = cursor.fetchall()
        
        # 导出 leaderboard_entries 表
        print("导出 leaderboard_entries 表...")
        cursor.execute("SELECT * FROM leaderboard_entries")
        leaderboard_entries = cursor.fetchall()
        
        # 导出 compare_data 表
        print("导出 compare_data 表...")
        cursor.execute("SELECT * FROM compare_data")
        compare_data = cursor.fetchall()
        
        # 处理日期时间格式
        def process_datetime(obj):
            for key, value in obj.items():
                if isinstance(value, datetime):
                    obj[key] = value.isoformat()
            return obj
        
        # 处理所有数据
        users = [process_datetime(user) for user in users]
        providers = [process_datetime(provider) for provider in providers]
        models = [process_datetime(model) for model in models]
        leaderboard_entries = [process_datetime(entry) for entry in leaderboard_entries]
        compare_data = [process_datetime(data) for data in compare_data]
        
        # 保存到 JSON 文件
        export_data = {
            'users': users,
            'providers': providers,
            'models': models,
            'leaderboard_entries': leaderboard_entries,
            'compare_data': compare_data
        }
        
        output_file = 'data_export.json'
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        
        print(f"数据导出完成，保存到 {output_file}")
        print(f"导出统计:")
        print(f"- users: {len(users)}")
        print(f"- providers: {len(providers)}")
        print(f"- models: {len(models)}")
        print(f"- leaderboard_entries: {len(leaderboard_entries)}")
        print(f"- compare_data: {len(compare_data)}")
        
    finally:
        conn.close()

if __name__ == "__main__":
    export_data()