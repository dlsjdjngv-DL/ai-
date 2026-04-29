## 简介
基于大模型的自动化代码审查系统，支持 Git Hook 自动触发。

## 安装

# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动服务
cd server
uvicorn main:app --reload

# 3. 设置hook
cp ../hooks/pre-commit .git/hooks/
chmod +x .git/hooks/pre-commit

# 4. 提交测试
git add .
git commit -m "test"