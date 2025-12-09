#!/usr/bin/env python3
"""
数据库查看工具
用于查看项目中的各个 SQLite 数据库
"""

import sqlite3
import sys
import os
from datetime import datetime
import json

# 数据库文件列表
DATABASES = {
    'stock_analysis': 'stock_analysis.db',
    'stock_monitor': 'stock_monitor.db',
    'smart_monitor': 'smart_monitor.db',
    'sector_strategy': 'sector_strategy.db',
    'portfolio_stocks': 'portfolio_stocks.db',
    'main_force_batch': 'main_force_batch.db',
    'longhubang': 'longhubang.db'
}


def get_table_info(db_path):
    """获取数据库表信息"""
    if not os.path.exists(db_path):
        return None
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 获取所有表名
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    
    table_info = {}
    for table in tables:
        # 获取表结构
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        
        # 获取记录数
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        
        table_info[table] = {
            'columns': columns,
            'count': count
        }
    
    conn.close()
    return table_info


def list_databases():
    """列出所有数据库"""
    print("=" * 60)
    print("📊 项目数据库列表")
    print("=" * 60)
    
    for name, db_file in DATABASES.items():
        if os.path.exists(db_file):
            size = os.path.getsize(db_file)
            size_mb = size / (1024 * 1024)
            print(f"✅ {name:20s} -> {db_file:25s} ({size_mb:.2f} MB)")
        else:
            print(f"❌ {name:20s} -> {db_file:25s} (不存在)")
    
    print("=" * 60)


def show_database_info(db_name):
    """显示指定数据库的详细信息"""
    if db_name not in DATABASES:
        print(f"❌ 错误：数据库 '{db_name}' 不存在")
        print(f"可用数据库：{', '.join(DATABASES.keys())}")
        return
    
    db_path = DATABASES[db_name]
    
    if not os.path.exists(db_path):
        print(f"❌ 数据库文件不存在：{db_path}")
        return
    
    print(f"\n{'=' * 60}")
    print(f"📊 数据库：{db_name} ({db_path})")
    print(f"{'=' * 60}\n")
    
    table_info = get_table_info(db_path)
    
    if not table_info:
        print("⚠️  数据库中没有表")
        return
    
    for table_name, info in table_info.items():
        print(f"📋 表名：{table_name}")
        print(f"   记录数：{info['count']}")
        print(f"   字段：")
        for col in info['columns']:
            col_name, col_type = col[1], col[2]
            print(f"     - {col_name:20s} ({col_type})")
        print()


def query_database(db_name, table_name=None, limit=10):
    """查询数据库数据"""
    if db_name not in DATABASES:
        print(f"❌ 错误：数据库 '{db_name}' 不存在")
        return
    
    db_path = DATABASES[db_name]
    
    if not os.path.exists(db_path):
        print(f"❌ 数据库文件不存在：{db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # 获取所有表
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    
    if not tables:
        print("⚠️  数据库中没有表")
        conn.close()
        return
    
    # 如果没有指定表，显示所有表的数据
    if table_name is None:
        table_name = tables[0]
        if len(tables) > 1:
            print(f"ℹ️  未指定表名，使用第一个表：{table_name}")
            print(f"   可用表：{', '.join(tables)}\n")
    
    if table_name not in tables:
        print(f"❌ 表 '{table_name}' 不存在")
        print(f"可用表：{', '.join(tables)}")
        conn.close()
        return
    
    # 获取表结构
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = [col[1] for col in cursor.fetchall()]
    
    # 查询数据
    query = f"SELECT * FROM {table_name} LIMIT {limit}"
    cursor.execute(query)
    rows = cursor.fetchall()
    
    print(f"\n{'=' * 60}")
    print(f"📋 表：{table_name} (显示前 {len(rows)} 条记录)")
    print(f"{'=' * 60}\n")
    
    if not rows:
        print("⚠️  表中没有数据")
        conn.close()
        return
    
    # 显示表头
    print(" | ".join([f"{col:20s}" for col in columns]))
    print("-" * (len(columns) * 23))
    
    # 显示数据
    for row in rows:
        values = []
        for col in columns:
            value = row[col]
            if isinstance(value, str) and len(value) > 20:
                value = value[:17] + "..."
            values.append(str(value)[:20] if value is not None else "NULL")
        print(" | ".join([f"{val:20s}" for val in values]))
    
    # 获取总记录数
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    total = cursor.fetchone()[0]
    
    print(f"\n📊 总记录数：{total} (显示前 {limit} 条)")
    
    conn.close()


def interactive_mode():
    """交互式模式"""
    print("\n" + "=" * 60)
    print("🔍 数据库查看工具 - 交互模式")
    print("=" * 60)
    
    while True:
        print("\n可用操作：")
        print("  1. list       - 列出所有数据库")
        print("  2. info <db>  - 查看数据库信息")
        print("  3. query <db> [table] [limit] - 查询数据")
        print("  4. exit       - 退出")
        
        try:
            cmd = input("\n请输入命令: ").strip().split()
            
            if not cmd:
                continue
            
            if cmd[0] == 'exit' or cmd[0] == 'quit':
                print("👋 再见！")
                break
            
            elif cmd[0] == 'list':
                list_databases()
            
            elif cmd[0] == 'info':
                if len(cmd) < 2:
                    print("❌ 请指定数据库名称")
                    print(f"可用数据库：{', '.join(DATABASES.keys())}")
                else:
                    show_database_info(cmd[1])
            
            elif cmd[0] == 'query':
                if len(cmd) < 2:
                    print("❌ 请指定数据库名称")
                else:
                    db_name = cmd[1]
                    table_name = cmd[2] if len(cmd) > 2 else None
                    limit = int(cmd[3]) if len(cmd) > 3 else 10
                    query_database(db_name, table_name, limit)
            
            else:
                print(f"❌ 未知命令：{cmd[0]}")
        
        except KeyboardInterrupt:
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 错误：{e}")


def main():
    """主函数"""
    if len(sys.argv) == 1:
        # 交互式模式
        interactive_mode()
    elif len(sys.argv) == 2:
        cmd = sys.argv[1]
        if cmd == 'list':
            list_databases()
        else:
            print("用法：")
            print("  python3 view_database.py                    # 交互模式")
            print("  python3 view_database.py list               # 列出所有数据库")
            print("  python3 view_database.py info <db_name>     # 查看数据库信息")
            print("  python3 view_database.py query <db_name> [table] [limit]  # 查询数据")
    elif len(sys.argv) >= 3:
        cmd = sys.argv[1]
        db_name = sys.argv[2]
        
        if cmd == 'info':
            show_database_info(db_name)
        elif cmd == 'query':
            table_name = sys.argv[3] if len(sys.argv) > 3 else None
            limit = int(sys.argv[4]) if len(sys.argv) > 4 else 10
            query_database(db_name, table_name, limit)
        else:
            print(f"❌ 未知命令：{cmd}")
    else:
        print("用法：")
        print("  python3 view_database.py                    # 交互模式")
        print("  python3 view_database.py list               # 列出所有数据库")
        print("  python3 view_database.py info <db_name>     # 查看数据库信息")
        print("  python3 view_database.py query <db_name> [table] [limit]  # 查询数据")


if __name__ == "__main__":
    main()

