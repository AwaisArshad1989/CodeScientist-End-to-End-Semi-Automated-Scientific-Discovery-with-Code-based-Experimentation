from tools.llm import call_llm

def generate_idea():
    prompt = """
    Generate ONE simple research idea about LLM agents.
    Rules:
    - Must be implementable using ONLY standard Python libraries.
    - Focus on logic, text processing, or simple simulations.
    - Avoid heavy frameworks like PyTorch, Transformers, or Rasa.
    """
    return call_llm(prompt)