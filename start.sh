#!/bin/bash
# 户部尚赢期货量化交易系统启动脚本

echo "启动户部尚赢期货量化交易系统..."

# 检查Python环境
if ! command -v python3 &> /dev/null
then
    echo "错误: 未找到Python3，请先安装Python3"
    exit 1
fi

# 检查依赖
echo "检查依赖包..."
pip install -r requirements.txt

# 启动GUI界面
echo "启动GUI界面..."
python3 启动户部尚赢系统.py