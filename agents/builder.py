from tools.llm import call_llm

def generate_code(plan):
    prompt = f"""
    Write ONLY Python code for this plan.

    Rules:
    - Use ONLY Python Standard Libraries (or numpy).
    - DO NOT use transformers, torch, rasa, or any other heavy ML libraries.
    - No explanations, no markdown.
    - Must run directly.
    - Print final output.

    Plan:
    {plan}
    """
    return call_llm(prompt)