#!/bin/bash

echo "=== OpenDeRisk 启动脚本 ==="
echo ""

export SILICONFLOW_API_KEY=sk-vngvfejwlugqliautbkruvcbelodayjbrvjjrxljdmeusxds

# 检查环境变量
if [ -z "$SILICONFLOW_API_KEY" ]; then
    echo "❌ 错误: 未设置 SILICONFLOW_API_KEY 环境变量"
    echo ""
    echo "请先设置环境变量:"
    echo "export SILICONFLOW_API_KEY=your_api_key_here"
    echo ""
    echo "获取API密钥: https://siliconflow.cn/"
    exit 1
fi

echo "✅ 环境变量检查通过"
echo "🔑 API密钥: ${SILICONFLOW_API_KEY:0:10}...${SILICONFLOW_API_KEY: -4}"
echo ""

echo "🚀 启动 OpenDeRisk 服务..."
echo "📁 配置文件: configs/derisk-simple.toml"  
echo "🌐 访问地址: http://localhost:7777"
echo ""

# 启动服务
uv run python packages/derisk-app/src/derisk_app/derisk_server.py --config configs/derisk-simple.toml