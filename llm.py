import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

if not DEEPSEEK_API_KEY:
    raise ValueError("没有读取到 DEEPSEEK_API_KEY，请检查 .env 文件")

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com"
)


class LLMError(Exception):
    pass


def chat_with_deepseek(message: str) -> str:
    try:
        response = client.chat.completions.create(
            model=DEEPSEEK_MODEL,
            messages=[
                {"role": "system", "content": "你是一个专业、清晰、耐心的AI助手。"},
                {"role": "user", "content": message},
            ],
            max_tokens=512,
        )

        if not response.choices:
            raise LLMError("模型没有返回任何 choices")

        reply = response.choices[0].message.content

        if not reply:
            raise LLMError("模型返回内容为空")

        return reply

    except LLMError:
        raise
    except Exception as e:
        raise LLMError(f"调用 DeepSeek 失败: {str(e)}")