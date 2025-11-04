@echo off
chcp 65001 >nul
echo ============================================
echo 压缩包批量解压工具
echo ============================================
echo.

echo 正在激活 conda 环境: pdf2word
call conda activate pdf2word

echo.
echo 检查并安装必要的依赖包...
pip install py7zr -q

echo.
echo 开始运行解压程序...
echo.

python unzip_all.py

echo.
echo 按任意键退出...
pause >nul

