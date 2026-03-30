import datetime

def compute_expression(expr):
    try:
        return eval(expr)
    except:
        return "Invalid calculation"

def fetch_weather(city="hyderabad"):
    # Mocked weather (no API needed)
    return f"Weather in {city} is 28°C with clear skies"

def condense_text(text):
    words = text.split()
    if len(words) <= 5:
        return text
    return " ".join(words[:5]) + "..."