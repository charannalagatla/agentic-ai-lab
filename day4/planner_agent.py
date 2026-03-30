from tool_bank import extract_numbers, compute_average, summarize_result
from planner_logic import generate_plan


def get_input():
    return input(">> ").strip().lower()


def execute_plan(steps, query):
    data = None

    for step in steps:
        print(f"[STEP] Executing: {step}")

        if step == "extract_numbers":
            data = extract_numbers(query)
            print(f"[OUTPUT] Numbers extracted: {data}")

        elif step == "compute_average":
            data = compute_average(data)
            print(f"[OUTPUT] Average: {data}")

        elif step == "summarize_result":
            data = summarize_result(data)
            print(f"[OUTPUT] Summary: {data}")

    return data


def run():
    print("Planning Agent Ready. Type 'exit' to stop.\n")

    while True:
        query = get_input()

        if query == "exit":
            print("Stopping agent...")
            break

        plan = generate_plan(query)

        print(f"[PLAN] Steps: {plan}")

        result = execute_plan(plan, query)

        print(f"[FINAL OUTPUT] {result}")
        print("=" * 50)


if __name__ == "__main__":
    run()