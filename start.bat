@echo off
echo 网易云音乐数据分析平台 - 启动脚本
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.7+
    pause
    exit /b 1
)

echo 正在启动应用...
python run.py

pause