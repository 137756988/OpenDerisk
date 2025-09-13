# OpenDeRisk 项目概要

## 项目定位
OpenDeRisk 是一个 AI 原生风险智能系统，致力于为每个应用系统提供 7×24H 的 AI 数字运维助手(AI-SRE)。

## 核心愿景
为每个应用系统提供一个 7×24H 的 AI 系统数字管家，能与真人进行协同，7×24H 处理业务问题，形成深度护航与防护网。

## 主要特性
1. **DeepResearch RCA**: 通过深度分析日志、链路追踪和代码快速定位问题根因
2. **可视化证据链**: 完全可视化诊断过程和证据链，使诊断清晰明了
3. **多智能体协作**: SRE-Agent、Code-Agent、ReportAgent、Vis-Agent、Data-Agent 协作
4. **开放开源架构**: 完全开放开源的架构，相关框架和代码可在开源项目中开箱即用

## 技术架构
- **架构模式**: 多智能体架构
- **后端**: FastAPI + Python
- **前端**: Next.js + TypeScript
- **数据库**: SQLite (开发) / MySQL (生产)
- **AI模型**: 支持多种LLM提供商 (SiliconFlow, OpenAI, DeepSeek等)
- **容器化**: Docker + docker-compose

## 目标场景
- 故障根因分析 (RCA)
- 7×24H 智能运维
- 代码分析和诊断
- 可视化运维报告
- 多数据源智能分析
