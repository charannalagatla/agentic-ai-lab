def evaluate_math(expr):
    try:
        return eval(expr)
    except:
        return "Error in calculation"

def get_weather_info():
    return "Weather is 27°C, slightly cloudy"

def summarize_text_block(text):
    words = text.split()
    return " ".join(words[:6]) + ("..." if len(words) > 6 else "")