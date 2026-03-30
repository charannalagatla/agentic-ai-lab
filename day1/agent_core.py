def fetch_user_command():
    return input(">> ").strip().lower()


def decide_intent(user_text):
    if "hello" in user_text or "hi" in user_text:
        return "greeting"
    
    elif "date" in user_text:
        return "date_request"
    
    elif "calculate" in user_text:
        return "math_operation"
    elif "bye" in user_text:
        return "farewell"
    return "unknown"


import datetime

def perform_action(intent, user_text):
    
    if intent == "greeting":
        return "Hey! How can I help you?"
    
    elif intent == "date_request":
        today = datetime.datetime.now()
        return f"Today's date is {today.strftime('%d-%m-%Y')}"
    
    elif intent == "math_operation":
        try:
            expression = user_text.replace("calculate", "").strip()
            result = eval(expression)
            return f"Answer: {result}"
        except:
            return "Sorry, I couldn't calculate that."
    elif intent == "farewell":
        return "Bye! See you soon 👋"
    return "I didn't understand that."


def run_agent():
    print("Agent is active. Type 'exit' to stop.")
    
    while True:
        user_text = fetch_user_command()
        
        if user_text == "exit":
            print("Shutting down agent...")
            break
        
        intent = decide_intent(user_text)
        response = perform_action(intent, user_text)
        
        print(response)


if __name__ == "__main__":
    run_agent()