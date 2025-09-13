# OpenDeRisk 技术上下文

## 核心技术栈

### 后端架构
- **主框架**: FastAPI (高性能异步Web框架)
- **编程语言**: Python 3.10+
- **包管理**: uv (现代Python包管理器)
- **项目结构**: Monorepo工作空间

### 前端架构
- **主框架**: Next.js 14+ (React全栈框架)
- **编程语言**: TypeScript
- **UI组件**: Ant Design + 自定义组件
- **状态管理**: React Hooks + Context API
- **国际化**: i18next

### AI/ML集成
- **模型类型**: LLM (大语言模型) + Embedding + Reranker
- **支持提供商**: 
  - SiliconFlow (主要)
  - OpenAI
  - DeepSeek
  - Qwen
  - 本地模型 (vLLM, llama.cpp)
- **模型管理**: 动态模型加载和切换
- **代理架构**: 多智能体协作框架

### 数据存储
- **关系数据库**: SQLite (开发) / MySQL (生产)
- **向量数据库**: Chroma (RAG检索)
- **文件存储**: 本地文件系统
- **缓存**: 内存缓存 + 模型缓存

### 部署基础设施
- **容器化**: Docker + docker-compose
- **Web服务器**: Uvicorn (ASGI)
- **反向代理**: Nginx (可选)
- **数据库迁移**: Alembic

## 开发工具链
- **代码质量**: flake8, isort, black
- **版本控制**: Git
- **依赖管理**: uv.lock
- **IDE支持**: VS Code, PyCharm
- **调试**: 内置日志系统
