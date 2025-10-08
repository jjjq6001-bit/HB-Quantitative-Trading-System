
import logging

logger = logging.getLogger(__name__)

def show_help():
    """增强版智能帮助系统"""
    print("\n❓ 户部尚赢量化分析系统 - 帮助中心")
    print("="*60)
    print("1. 快速开始指南")
    print("2. 功能模块说明")
    print("3. 常见问题解答 (FAQ)")
    print("4. 关于我们")
    print("5. 🔙 返回主菜单")

    choice = input("\n请选择帮助主题 (1-5): ").strip()

    if choice == '1':
        print("\n--- 快速开始指南 ---")
        print("1. 使用 '数据管理' -> '智能本地数据转换' 初始化数据。")
        print("2. 使用 '选股分析' 功能发现潜在股票。")
        print("3. 使用 '实时监控' 跟踪市场动态。")
    elif choice == '2':
        print("\n--- 功能模块说明 ---")
        print("- 数据管理: 负责数据的获���、存储和维护。")
        print("- 选股分析: 提供多种策略来筛选股票。")
        print("- 实时监控: 7x24小时监控市场，捕捉交易机会。")
        print("- 系统设置: 个性化配置系统参数和通知。")
    elif choice == '3':
        print("\n--- 常见问题解答 ---")
        print("Q: 数据无法下载怎么办？")
        print("A: 请检查网络连接和 '系统设置' -> '数据源配置'。")
        print("Q: 如何添加自己的选股策略？")
        print("A: 请参考开发者文档，或使用 '自定义选股' 功能。")
    elif choice == '4':
        print("\n--- 关于我们 ---")
        print("户部尚赢量化团队致力于打造顶尖的量化交易工具。")
        print("技术支持: support@example.com")
    elif choice == '5':
        return
    else:
        print("❌ 无效选择")
