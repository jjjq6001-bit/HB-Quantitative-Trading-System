#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
户部尚赢期货量化交易系统 - 测试脚本
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.append('.')

def test_imports():
    """测试模块导入"""
    print("测试模块导入...")
    
    try:
        import main
        print("✅ main模块导入成功")
    except Exception as e:
        print(f"❌ main模块导入失败: {e}")
        return False
    
    try:
        from 户部尚赢期货量化交易系统 import MainApplication
        print("✅ GUI主界面模块导入成功")
    except Exception as e:
        print(f"❌ GUI主界面模块导入失败: {e}")
        return False
    
    try:
        from 启动系统 import check_dependencies
        print("✅ 启动系统模块导入成功")
    except Exception as e:
        print(f"❌ 启动系统模块导入失败: {e}")
        return False
    
    try:
        from core.backtest_pro.professional_backtest_system import ProfessionalBacktestSystem
        print("✅ 专业回测系统模块导入成功")
    except Exception as e:
        print(f"⚠️ 专业回测系统模块导入失败: {e}")
        print("   专业回测系统为可选模块，不影响主系统运行")
    
    return True

def test_config():
    """测试配置文件"""
    print("\n测试配置文件...")
    
    try:
        import json
        with open('system_config.json', 'r', encoding='utf-8') as f:
            config = json.load(f)
        print("✅ 配置文件读取成功")
        print(f"   数据源URL: {config.get('data_source', {}).get('eastmoney_api_url', 'N/A')}")
        print(f"   线程数: {config.get('performance', {}).get('thread_count', 'N/A')}")
    except Exception as e:
        print(f"❌ 配置文件读取失败: {e}")
        return False
    
    return True

def test_requirements():
    """测试依赖包"""
    print("\n测试依赖包...")
    
    try:
        with open('requirements.txt', 'r', encoding='utf-8') as f:
            requirements = f.read()
        print("✅ 依赖文件读取成功")
        print(f"   依赖包数量: {len(requirements.splitlines())}")
    except Exception as e:
        print(f"❌ 依赖文件读取失败: {e}")
        return False
    
    return True

def main():
    """主函数"""
    print("户部尚赢期货量化交易系统 - 测试脚本")
    print("=" * 50)
    
    # 测试模块导入
    if not test_imports():
        print("\n❌ 模块导入测试失败")
        return
    
    # 测试配置文件
    if not test_config():
        print("\n❌ 配置文件测试失败")
        return
    
    # 测试依赖包
    if not test_requirements():
        print("\n❌ 依赖包测试失败")
        return
    
    print("\n✅ 所有测试通过！系统可以正常运行")
    print("\n启动系统命令:")
    print("  python 启动系统.py")

if __name__ == "__main__":
    main()