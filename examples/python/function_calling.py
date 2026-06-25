"""
MaxRouter - Function Calling Example (Python)

Let the model decide when to call your custom functions.
"""

import json
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://maxrouter.io/llm-api/v1",
)

# Define your tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name"},
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Temperature unit",
                    },
                },
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_docs",
            "description": "Search documentation for a topic",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"},
                },
                "required": ["query"],
            },
        },
    },
]

# Mock function implementations
def get_weather(city: str, unit: str = "celsius") -> dict:
    return {"city": city, "temp": 22 if unit == "celsius" else 72, "unit": unit, "condition": "sunny"}

def search_docs(query: str) -> dict:
    return {"query": query, "results": [f"Result 1 for '{query}'", f"Result 2 for '{query}'"]}

FUNCTION_MAP = {"get_weather": get_weather, "search_docs": search_docs}


def chat_with_tools(user_message: str, model: str = "gpt-4o"):
    """Chat with function calling support."""
    messages = [{"role": "user", "content": user_message}]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=tools,
        tool_choice="auto",
    )

    choice = response.choices[0]

    # If the model wants to call a function
    if choice.finish_reason == "tool_calls":
        for tool_call in choice.message.tool_calls:
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments)
            print(f"Calling {func_name}({func_args})")

            result = FUNCTION_MAP[func_name](**func_args)

            messages.append(choice.message)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result),
            })

        # Get final response with tool results
        final = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools,
        )
        print(f"Response: {final.choices[0].message.content}")
    else:
        print(f"Response: {choice.message.content}")


if __name__ == "__main__":
    print("=== Weather Query ===")
    chat_with_tools("What's the weather like in Tokyo?")

    print("\n=== Doc Search ===")
    chat_with_tools("How do I use streaming in the OpenAI API?")

    print("\n=== No Tool Needed ===")
    chat_with_tools("What is 2 + 2?")
