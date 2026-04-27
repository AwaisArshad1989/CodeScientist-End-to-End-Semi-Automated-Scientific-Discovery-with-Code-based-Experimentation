from agents.ideator import generate_idea
from agents.planner import create_plan
from agents.builder import generate_code
from tools.executor import run_code
from agents.reporter import generate_report

def main():
    print("Step 1: Ideation")
    idea = generate_idea()
    print(idea)

    print("\nStep 2: Planning")
    plan = create_plan(idea)
    print(plan)

    print("\nStep 3: Code Generation")
    code = generate_code(plan)
    print(code)

    print("\nStep 4: Execution")
    result = run_code(code)
    print(result)

    print("\nStep 5: Reporting")
    report = generate_report(plan, result)
    print(report)

if __name__ == "__main__":
    main()