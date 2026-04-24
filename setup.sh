#!/bin/bash
# Playwright 环境快速设置脚本

echo "🎭 Playwright 环境设置"
echo "===================="

# 检查 Python
if ! command -v python &> /dev/null; then
    echo "❌ 未找到 Python，请先安装 Python 3.8+"
    exit 1
fi

echo "✅ Python 版本: $(python --version)"

# 安装依赖
echo ""
echo "📦 安装依赖..."
pip install -r requirements.txt

# 安装浏览器
echo ""
echo "🌐 安装浏览器驱动..."
playwright install

# 验证安装
echo ""
echo "✨ 验证安装..."
python -m playwright --version

echo ""
echo "✅ 设置完成！"
echo ""
echo "快速开始："
echo "  pytest test_basic.py --headed    # 运行基础测试（有界面）"
echo "  pytest --ui-mode                # UI 模式（推荐学习使用）"
echo "  playwright codegen              # 录制测试代码"
