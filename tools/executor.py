def clean_code(code):
    # Remove markdown backticks if present
    if "```python" in code:
        code = code.split("```python")[1].split("```")[0]
    elif "```" in code:
        code = code.split("```")[1].split("```")[0]
    return code.strip()

def run_code(code):
    code = clean_code(code)

    print("\n--- DEBUG: Executing Code ---")
    print(code)
    print("----------------------------\n")

    try:
        # Use a local dict for exec to avoid polluting global namespace
        local_vars = {}
        exec(code, {"print": print, "__builtins__": __builtins__}, local_vars)
        return "Execution Successful"
    except Exception as e:
        return f"Error: {str(e)}"