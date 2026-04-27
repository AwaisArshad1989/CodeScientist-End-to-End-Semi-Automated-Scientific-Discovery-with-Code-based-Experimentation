from tools.llm import call_llm

def create_plan(idea):
    prompt = f"""
    Convert this idea into a SIMPLE execution plan.

    Rules:
    - Only 3-5 steps
    - Must be executable in Python
    - No timelines
    - No training

    Idea:
    {idea}
    """
    return call_llm(prompt)