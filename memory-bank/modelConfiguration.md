# OpenDeRisk 模型配置完全指南

## 🎯 配置系统概述

OpenDeRisk 使用双层配置系统：
1. **TOML 模型配置文件** - 定义可用的模型和连接参数
2. **JSON 应用配置文件** - 定义各个应用使用哪些模型

## 📁 配置文件位置详解

### 1. TOML 模型配置文件
**位置**: `configs/` 目录
- `derisk-siliconflow-working.toml` - 当前使用的硅基流动配置
- `derisk-proxy-deepseek.toml` - DeepSeek官方API配置
- `derisk-local.toml` - 本地模型配置示例

### 2. JSON 应用配置文件  
**位置**: `packages/derisk-serve/src/derisk_serve/building/app/service/derisk_app_define/`
- `open_rca_app.json` - AI-SRE相关应用配置
- `native_app.json` - 智能助手、知识助手配置

## 🔧 TOML 模型配置详解

### 配置文件结构
```toml
[system]
language = "${env:DERISK_LANG:-zh}"
api_keys = []
encrypt_key = "your_secret_key"

[service.web]
host = "0.0.0.0"
port = 7777
main_app_code = "ai_sre"

[service.web.database]
type = "sqlite"
path = "pilot/meta_data/derisk.db"

[models]

# LLM 模型配置
[[models.llms]]
name = "deepseek-ai/DeepSeek-R1"           # 模型标识名称
provider = "proxy/openai"                  # 提供商类型
api_base = "https://api.siliconflow.cn/v1" # API 基础URL
api_key = "${env:SILICONFLOW_API_KEY}"     # API密钥

# Embedding 模型配置
[[models.embeddings]]
name = "BAAI/bge-large-zh-v1.5"
provider = "proxy/openai"
api_base = "https://api.siliconflow.cn/v1"
api_url = "https://api.siliconflow.cn/v1/embeddings"  # Embedding专用URL
api_key = "${env:SILICONFLOW_API_KEY}"
```

### 关键配置参数说明
- **name**: 模型的唯一标识，必须与JSON配置文件中的模型名称匹配
- **provider**: 模型提供商类型
  - `proxy/openai` - OpenAI兼容API
  - `proxy/siliconflow` - 硅基流动原生（目前有注册问题）
  - `proxy/deepseek` - DeepSeek官方API
  - `local/vllm` - 本地vLLM服务
- **api_base**: API基础URL
- **api_key**: API密钥，支持环境变量

## 📱 JSON 应用配置详解

### 1. AI-SRE 应用配置 (open_rca_app.json)
```json
{
  "app_code": "ai-sre",
  "app_name": "AI-SRE(DeRisk)",
  "llm_config": {
    "llm_strategy": "priority",
    "llm_strategy_value": [
      "deepseek-ai/DeepSeek-R1"  // 优先使用的模型列表
    ]
  }
}
```

### 2. 原生应用配置 (native_app.json)
```json
{
  "app_code": "chat_normal",
  "app_name": "智能助手",
  "layout": {
    "chat_in_layout": [{
      "param_type": "model",
      "param_default_value": "deepseek-ai/DeepSeek-V3"  // 默认模型
    }]
  },
  "llm_config": {
    "llm_strategy": "priority",
    "llm_strategy_value": [
      "deepseek-ai/DeepSeek-V3",        // 主要模型
      "Qwen/Qwen2.5-7B-Instruct"       // 备选模型
    ]
  }
}
```

## 🚀 模型配置修改指南

### 步骤1: 修改 TOML 配置文件
1. 编辑 `configs/derisk-siliconflow-working.toml`
2. 添加或修改模型配置
3. 确保模型名称格式正确（如：`deepseek-ai/DeepSeek-R1`）

### 步骤2: 修改 JSON 应用配置文件  
1. 根据需要修改的应用，编辑对应的JSON文件
2. 更新 `llm_strategy_value` 数组中的模型名称
3. 确保模型名称与TOML文件中的 `name` 字段完全匹配

### 步骤3: 重启服务
```bash
pkill -f derisk_server.py
bash start_siliconflow.sh
```

### 步骤4: 验证配置
```bash
curl http://localhost:7777/api/v1/model/types
```

## 📋 应用与模型配置对应表

| 应用名称 | 配置文件 | 当前模型 | 配置位置 |
|---------|---------|---------|---------|
| AI-SRE(DeRisk) | open_rca_app.json | deepseek-ai/DeepSeek-R1 | llm_strategy_value |
| 智能助手 | native_app.json | deepseek-ai/DeepSeek-V3 | llm_strategy_value |
| 知识助手 | native_app.json | deepseek-ai/DeepSeek-R1 | llm_strategy_value |
| Reporter(Kevin) | open_rca_app.json | deepseek-ai/DeepSeek-V3 | llm_strategy_value |
| Coder(Magic) | open_rca_app.json | deepseek-ai/DeepSeek-R1 | llm_strategy_value |
| DevOps(Devid) | open_rca_app.json | deepseek-ai/DeepSeek-R1 | llm_strategy_value |

## ⚠️ 重要注意事项

### 1. 模型名称一致性
- TOML配置文件中的 `name` 字段必须与JSON配置文件中的模型名称完全匹配
- 推荐使用完整的模型名称格式（如：`deepseek-ai/DeepSeek-R1`）

### 2. API 格式兼容性
- 硅基流动API要求使用完整模型名称
- 不同提供商的模型名称格式可能不同

### 3. 优先级策略
- `llm_strategy_value` 数组中的模型按优先级排序
- 系统会从前到后尝试可用模型

### 4. 环境变量
- API密钥通过环境变量管理，确保安全性
- 重启服务后环境变量生效

## 🛠️ 常见问题和解决方案

### 问题1: "No model service available"
**原因**: 模型名称不匹配
**解决**: 检查TOML和JSON配置文件中的模型名称是否一致

### 问题2: "Model does not exist"  
**原因**: API端模型名称错误
**解决**: 使用正确的API提供商模型名称格式

### 问题3: "Authentication Fails"
**原因**: API密钥错误或过期
**解决**: 检查环境变量中的API密钥

### 问题4: 模型切换不生效
**原因**: 未重启服务
**解决**: 修改配置后必须重启服务
