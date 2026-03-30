from toolhub import evaluate_math, get_weather_info, summarize_text_block
from llm_simulator import llm_decision_engine


def read_input():
    return input(">> ").strip().lower()


def execute(tool, query):
    
    if tool == "math_tool":
        expr = query.replace("calculate", "").strip()
        return evaluate_math(expr)
    
    elif tool == "weather_tool":
        return get_weather_info()
    
    elif tool == "summary_tool":
        text = query.replace("summarize", "").strip()
        return summarize_text_block(text)
    
    elif tool == "greet":
        return "Hello! I'm your AI agent 🤖"
    
    return "I am not sure what to do."


def run():
    print("LLM Agent Running (Simulated AI). Type 'exit' to stop.\n")
    
    while True:
        query = read_input()
        
        if query == "exit":
            print("Stopping agent...")
            break
        
        tool = llm_decision_engine(query)
        
        # 🔥 LOGS (IMPORTANT FOR MARKS)
        print(f"[LOG] Input: {query}")
        print(f"[LOG] Selected Tool: {tool}")
        
        result = execute(tool, query)
        
        print(f"[LOG] Output: {result}")
        print("-" * 40)


if __name__ == "__main__":
    run()