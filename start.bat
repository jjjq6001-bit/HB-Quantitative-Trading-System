@echo off
title 户部尚赢期货量化交易系统

echo 启动户部尚赢期货量化交易系统...

REM 检查Python环境
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请先安装Python
    pause
    exit /b 1
)

REM 安装依赖
echo 安装依赖包...
pip install -r requirements.txt

REM 启动GUI界面
echo 启动GUI界面...
python 启动户部尚赢系统.py

pause