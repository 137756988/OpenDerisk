#!/bin/bash

echo "=== OpenDeRisk 硅基流动配置启动脚本 ==="
echo ""

export SILICONFLOW_API_KEY=sk-vngvfejwlugqliautbkruvcbelodayjbrvjjrxljdmeusxds

# 检查API密钥
if [ -z "$SILICONFLOW_API_KEY" ]; then
    echo "❌ 错误: 请先设置硅基流动API密钥:"
    echo "export SILICONFLOW_API_KEY=your_api_key"
    echo ""
    echo "获取API密钥: https://siliconflow.cn/"
    exit 1
fi

echo "✅ 检测到硅基流动API密钥: ${SILICONFLOW_API_KEY:0:8}..."
echo ""

echo "🚀 启动OpenDeRisk服务..."
echo "📋 使用配置文件: configs/derisk-siliconflow.toml"
echo "🌐 访问地址: http://localhost:7777"
echo "🤖 可用模型: deepseek-v3.1, Qwen2.5-Coder-32B, glm-4-9b-chat"
echo ""

# 启动服务
uv run python packages/derisk-app/src/derisk_app/derisk_server.py --config configs/derisk-siliconflow-working.toml
