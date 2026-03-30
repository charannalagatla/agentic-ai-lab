def llm_decision_engine(user_query):
    """
    Simulates how an LLM decides which tool to use.
    """

    if any(word in user_query for word in ["add", "calculate", "+", "-", "*", "/"]):
        return "math_tool"
    
    elif "weather" in user_query:
        return "weather_tool"
    
    elif "summarize" in user_query or "summary" in user_query:
        return "summary_tool"
    
    elif "hello" in user_query:
        return "greet"
    
    return "unknown"