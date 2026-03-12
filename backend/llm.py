import os
from openai import OpenAI
from dotenv import load_dotenv
from prompts import (
    BASE_SYSTEM_PROMPT,
    STYLE_PROMPTS,
    HUMANIZER_PROMPT,
    GRAMMAR_PROMPT,
    AI_SOFTENER_PROMPT
)

# Load environment variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# ==============================
# 🔹 Build Final Instruction Block
# ==============================
def build_instruction_block(style, humanize, grammar, ai_soften):
    instructions = []

    # Style instruction
    style_prompt = STYLE_PROMPTS.get(style)
    if style_prompt:
        instructions.append(style_prompt)

    # Optional enhancements
    if humanize:
        instructions.append(HUMANIZER_PROMPT)

    if grammar:
        instructions.append(GRAMMAR_PROMPT)

    if ai_soften:
        instructions.append(AI_SOFTENER_PROMPT)

    return "\n\n".join(instructions)


# ==============================
# 🔹 Main LLM Generator
# ==============================
def generate_text(prompt, style, humanize, grammar, ai_soften):
    """
    Generates text using OpenAI Chat Model.
    Single API call for performance and cost efficiency.
    """

    try:
        instruction_block = build_instruction_block(
            style, humanize, grammar, ai_soften
        )

        messages = [
            {
                "role": "system",
                "content": BASE_SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"""
User Input:
{prompt}

Instructions:
{instruction_block}
"""
            }
        ]

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,   # Balanced creativity
            max_tokens=1000,
            top_p=1,
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print("LLM Error:", e)
        return "⚠️ AI generation failed. Please try again."

