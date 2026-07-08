import ollama
import pandas as pd
import json

def analyze_numbers(numbers) -> str:
    """Takes a list of numbers (or a string that looks like one) and returns stats."""
    # If the model sent it as a string like "[78, 85, 92]", convert it to a real list
    if isinstance(numbers, str):
        numbers = json.loads(numbers)

    series = pd.Series(numbers)
    stats = {
        "count": int(series.count()),
        "mean": round(float(series.mean()), 2),
        "median": round(float(series.median()), 2),
        "min": float(series.min()),
        "max": float(series.max()),
        "std_dev": round(float(series.std()), 2),
    }
    return str(stats)
def calculator(expression: str) -> str:
    """Safely evaluates a basic math expression like '847 * 293'."""
    try:
        result = eval(expression, {"__builtins__": {}})
        return str(result)
    except Exception as e:
        return f"Error: {e}"



tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluates a basic math expression and returns the result.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "A math expression, e.g. '847 * 293'"
                    }
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_numbers",
            "description": "Computes statistics (mean, median, min, max, std dev) for a list of numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "numbers": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "List of numbers to analyze, e.g. [78, 85, 92, 60]"
                    }
                },
                "required": ["numbers"],
            },
        },
    },
]
messages = [{"role": "user", "content": "Analyze these exam scores: 78, 85, 92, 60, 74, 88, 95, 69"}]

response = ollama.chat(model="llama3.1", messages=messages, tools=tools)

if response["message"].get("tool_calls"):
    messages.append(response["message"])

    for call in response["message"]["tool_calls"]:
        name = call["function"]["name"]
        args = call["function"]["arguments"]
        print(f"  [Agent is calling: {name}({args})]")

        if name == "calculator":
            result = calculator(args["expression"])
        elif name == "analyze_numbers":
            result = analyze_numbers(args["numbers"])

        else:
            result = "Unknown tool"

        messages.append({"role": "tool", "content": result})

    final_response = ollama.chat(model="llama3.1", messages=messages, tools=tools)
    print("\nFinal answer:", final_response["message"]["content"])
else:
    print("\nFinal answer:", response["message"]["content"])