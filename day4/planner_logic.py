def generate_plan(user_query):
    """
    Creates a step-by-step plan for the task.
    """

    steps = []

    if "average" in user_query:
        steps.append("extract_numbers")
        steps.append("compute_average")

    if "summarize" in user_query:
        steps.append("summarize_result")

    return steps