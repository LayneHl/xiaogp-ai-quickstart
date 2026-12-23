"""XiaoGP AI (小钢炮 AI) OpenAI-compatible Chat Completions example.

Docs: https://xiaogp.cn/api-docs (CN) | https://xiaogp.com/api-docs (Global)
"""
import os
from openai import OpenAI

# Use https://xiaogp.cn/v1 in Mainland China, or https://xiaogp.com/v1 globally.
BASE_URL = os.getenv("XIAOGP_BASE_URL", "https://xiaogp.cn/v1")
API_KEY = os.environ["XIAOGP_API_KEY"]  # Create at https://xiaogp.cn/account/keys

client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

# 1. List available chat models dynamically
models = client.models.list()
print("Available models:", [m.id for m in models.data[:10]])

# 2. Send a chat completion request
model_id = os.getenv("XIAOGP_MODEL", models.data[0].id)
resp = client.chat.completions.create(
    model=model_id,
    messages=[
        {"role": "system", "content": "You are a concise, helpful engineering assistant."},
        {"role": "user", "content": "用三句话总结统一 AI 模型 API 网关的核心价值。"},
    ],
)
print(resp.choices[0].message.content)
