# OpenDeRisk 当前活跃上下文

## 当前配置状态
- **活跃配置文件**: `configs/derisk-siliconflow-working.toml`
- **API提供商**: SiliconFlow (硅基流动)
- **主要模型**: deepseek-ai/DeepSeek-R1, deepseek-ai/DeepSeek-V3, Qwen/Qwen2.5-7B-Instruct
- **Embedding模型**: BAAI/bge-large-zh-v1.5

## 当前应用状态
- **AI-SRE应用**: 正常运行，使用 deepseek-ai/DeepSeek-R1
- **智能助手**: 正常运行，使用 deepseek-ai/DeepSeek-V3
- **知识助手**: 正常运行，使用 deepseek-ai/DeepSeek-R1

## 关键配置文件位置
1. **TOML模型配置**: `configs/derisk-siliconflow-working.toml`
2. **AI-SRE应用配置**: `packages/derisk-serve/src/derisk_serve/building/app/service/derisk_app_define/open_rca_app.json`
3. **原生应用配置**: `packages/derisk-serve/src/derisk_serve/building/app/service/derisk_app_define/native_app.json`

## 当前运行环境
- **服务端口**: 7777
- **数据库**: SQLite (pilot/meta_data/derisk.db)
- **日志位置**: logs/derisk_default.log, logs/chat.log
- **启动脚本**: start_siliconflow.sh

## 最近重要更改
- 修复了模型名称不匹配问题
- 统一了所有配置文件中的模型名称格式
- 使用完整的硅基流动API格式 (deepseek-ai/DeepSeek-R1)
