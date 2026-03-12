from typing import List
from prompts import (
    STYLE_PROMPTS,
    HUMANIZER_PROMPT,
    GRAMMAR_PROMPT,
    AI_SOFTENER_PROMPT
)


def build_instruction_block(
    style: str,
    humanize: bool = False,
    grammar: bool = False,
    ai_soften: bool = False
) -> str:
    """
    Build a structured instruction block based on
    selected style and optional refinements.
    """

    instructions: List[str] = []

    # Add style directive
    style_prompt = STYLE_PROMPTS.get(style)
    if style_prompt:
        instructions.append(style_prompt.strip())

    # Add enhancement modules
    if humanize:
        instructions.append(HUMANIZER_PROMPT.strip())

    if grammar:
        instructions.append(GRAMMAR_PROMPT.strip())

    if ai_soften:
        instructions.append(AI_SOFTENER_PROMPT.strip())

    # Combine cleanly
    return "\n\n".join(instructions)


