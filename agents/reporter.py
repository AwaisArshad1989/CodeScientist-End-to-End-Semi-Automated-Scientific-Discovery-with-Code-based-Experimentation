from tools.llm import call_llm

def generate_report(plan, result):
    prompt = f"""
    Plan:
    {plan}

    Result:
    {result}

    Write short report.
    """
    return call_llm(prompt)