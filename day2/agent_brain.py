from toolset import compute_expression, fetch_weather, condense_text


def capture_input():
    return input(">> ").strip().lower()


def choose_tool(user_text):
    if "calculate" in user_text:
        return "calculator"
    
    elif "weather" in user_text:
        return "weather"
    
    elif "summarize" in user_text:
        return "summarizer"
    
    elif "hello" in user_text or "hi" in user_text:
        return "greeting"
    
    return "unknown"


def execute_tool(tool, user_text):
    
    if tool == "calculator":
        expr = user_text.replace("calculate", "").strip()
        return f"Answer: {compute_expression(expr)}"
    
    elif tool == "weather":
        return fetch_weather()
    
    elif tool == "summarizer":
        text = user_text.replace("summarize", "").strip()
        return condense_text(text)
    
    elif tool == "greeting":
        return "Hello! 👋"
    
    return "I couldn't figure that out."


def run_agent():
    print("Tool-Agent Ready. Type 'exit' to stop.")
    
    while True:
        user_text = capture_input()
        
        if user_text == "exit":
            print("Agent stopped.")
            break
        
        tool = choose_tool(user_text)
        response = execute_tool(tool, user_text)
        
        print(response)


if __name__ == "__main__":
    run_agent()