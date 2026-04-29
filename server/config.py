import os
# API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-api-key")
# 接口地址
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"
MODEL = "gpt-4o-mini"