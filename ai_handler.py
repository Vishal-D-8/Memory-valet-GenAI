# utils/ai_handler.py
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

def generate_ai_response(mode, context, user_query):
    """
    Handles three modes:
    1. Memory Analysis
    2. Chat with Memory
    3. Reimagine (Poem/Story/Dialogues)
    """
    SYSTEM_PROMPT = f"""
    You are 'Memory Valet', an AI that understands and reimagines human memories.
    Use empathy, emotional tone and creativity.
    """

    prompt = f"""
    Uploaded memories:
    {context[:8000]}

    Mode: {mode}
    User Request: {user_query}

    Instructions:
    - In Memory Analysis mode → summarize and detect emotions, key themes, and dates.
    - In Chat mode → answer naturally, referencing memory content.
    - In Reimagine mode → creatively transform the memory into a poem, story, or dialogue.
    Be expressive and emotionally intelligent.
    """

    response = client.chat.completions.create(
        model="deepseek-ai/DeepSeek-V3.2-Exp:novita",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.8,
        max_tokens=1000
    )
    return response.choices[0].message.content
