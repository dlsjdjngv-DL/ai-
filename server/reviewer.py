import requests
from config import OPENAI_API_KEY, OPENAI_API_URL, MODEL

def review_code(diff_text: str) -> str:
    if not diff_text.strip():
        return "没有检测到代码变更"

    prompt = f"""
你是一个专业代码审查工程师，请审查以下代码变更：

重点检查：
1. Bug风险
2. 性能问题
3. 安全漏洞
4. 代码规范

请输出：
【问题】
【建议】

代码如下：
{diff_text[:6000]}
"""

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "你是高级代码审查专家"},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    try:
        response = requests.post(OPENAI_API_URL, headers=headers, json=data, timeout=60)
        result = response.json()

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return f"AI调用失败: {str(e)}"