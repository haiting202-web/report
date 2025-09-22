import os
import zipfile
from pathlib import Path

def create_file(filepath, content):
    """创建文件"""
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def generate_complete_project():
    """生成完整项目"""
    
    # 项目结构和文件内容（这里只展示关键部分，完整版本包含所有文件）
    files = {
        "requirements.txt": """fastapi==0.104.1
uvicorn==0.24.0
python-multipart==0.0.6
pymilvus==2.3.0
sqlalchemy==2.0.23
python-jose==3.3.0
passlib==1.7.4
bcrypt==4.0.1
redis==5.0.1
pypdf2==3.0.1
python-docx==0.8.11
openpyxl==3.1.2
pydub==0.25.1
requests==2.31.0
matplotlib==3.8.2
reportlab==4.0.8
python-docx==0.8.11
python-dotenv==1.0.0""",
        
        "app/config.py": """import os
from dotenv import load_dotenv

load_dotenv()

# API密钥
QWEN_API_KEY = os.getenv("QWEN_API_KEY")
SERP_API_KEY = os.getenv("SERP_API_KEY")

# 数据库配置
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./users.db")

# Milvus配置
MILVUS_HOST = os.getenv("MILVUS_HOST", "localhost")
MILVUS_PORT = int(os.getenv("MILVUS_PORT", "19530"))

# Redis配置
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))

# JWT配置
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# 点数配置
POINT_COST_SEARCH = 1
POINT_COST_ANALYSIS = 5""",
        
        "app/main.py": """from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routers import (
    upload, search, analysis, auth, points, 
    admin, export, web_search
)
from database.db import Base, engine
from models import user_db

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Deep Research - 智能知识分析平台", version="1.0.0")

# 挂载静态文件目录
app.mount("/static", StaticFiles(directory="static"), name="static")

# 注册路由
app.include_router(upload.router)
app.include_router(search.router)
app.include_router(analysis.router)
app.include_router(auth.router)
app.include_router(points.router)
app.include_router(admin.router)
app.include_router(export.router)
app.include_router(web_search.router)

@app.get("/")
def read_root():
    return {
        "message": "欢迎使用 Deep Research 智能知识分析平台",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}""",
        
        "Dockerfile": """FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]""",
        
        ".env.example": """# 千问API密钥
QWEN_API_KEY=your_qwen_api_key_here

# SERP搜索API密钥
SERP_API_KEY=your_serp_api_key_here

# 数据库配置
DATABASE_URL=sqlite:///./users.db

# Milvus配置
MILVUS_HOST=milvus-standalone
MILVUS_PORT=19530

# Redis配置
REDIS_HOST=redis
REDIS_PORT=6379

# JWT密钥
SECRET_KEY=your_jwt_secret_key_here

# 支付配置（可选）
WECHAT_PAY_MCHID=your_mchid
WECHAT_PAY_KEY=your_pay_key""",
        
        "README.md": """# Deep Research - 智能知识分析平台

一个基于千问大模型的知识库搜索与深度分析系统。

## 🌟 功能特性

- 📁 **多格式文档支持**：PDF、Word、Excel、音频文件
- 🔍 **语义搜索**：基于向量的智能检索
- 🧠 **深度分析**：自动生成结构化分析报告
- 👤 **用户系统**：手机号/微信登录，点数管理
- 📊 **可视化**：图表生成与报告导出
- ⚡ **高性能**：Milvus向量数据库 + Redis缓存

## 🚀 快速开始

### 环境要求
- Docker & Docker Compose
- Python 3.9+
- 千问API密钥

### 安装部署

1. **克隆项目**
\```bash
git clone https://github.com/your-org/deep-research.git
cd deep-research
\```

2. **配置环境变量**
\```bash
cp .env.example .env
# 编辑 .env 文件填入实际密钥
\```

3. **启动服务**
\```bash
docker-compose up -d
\```

4. **访问应用**
- API文档：http://localhost:8000/docs
- 前端界面：http://localhost:3000

## 📚 文档

- [用户使用指南](docs/user_guide.md)
- [API接口文档](docs/api_documentation.md)
- [部署指南](docs/deployment_guide.md)

## 🛠 技术栈

- **后端**：FastAPI + SQLAlchemy
- **向量数据库**：Milvus
- **缓存**：Redis
- **前端**：React
- **AI服务**：千问大模型
- **部署**：Docker + Docker Compose

## 📄 许可证

MIT License""",
    }
    
    # 创建所有文件
    for filepath, content in files.items():
        create_file(f"deep_research_complete/{filepath}", content)
    
    print("✅ 项目文件生成完成！")
    print("📁 项目已保存在 deep_research_complete 目录中")
    print("📦 如需创建ZIP文件，请运行：")
    print("   cd deep_research_complete && zip -r deep_research_complete.zip .")

if __name__ == "__main__":
    generate_complete_project()
