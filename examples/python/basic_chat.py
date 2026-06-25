"""
MaxRouter - Basic Chat Example (Python)

Uses the OpenAI SDK with MaxRouter as the backend.
"""

from openai import OpenAI

# Initialize client with MaxRouter base URL
client = OpenAI(
    api_key="YOUR_API_KEY",  # Get your key at https://makesence.dev/console
    base_url="https://maxrouter.io/llm-api/v1",
)


def chat(prompt: str, model: str = "gpt-4o") -> str:
    """Send a single prompt and return the response."""
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content


def multi_turn(model: str = "gpt-4o"):
    """Multi-turn conversation with context."""
    messages = [
        {"role": "system", "content": "You are a helpful coding assistant."},
    ]

    questions = [
        "What is the difference between a list and a tuple in Python?",
        "Which one is faster for iteration?",
        "Show me a code example of both.",
    ]

    for q in questions:
        messages.append({"role": "user", "content": q})
        response = client.chat.completions.create(
            model=model,
            messages=messages,
        )
        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        print(f"Q: {q}")
        print(f"A: {reply}\n")


def compare_models(prompt: str):
    """Compare responses from different models."""
    models = ["gpt-4o", "claude-sonnet-4", "gemini-2.5-flash"]

    for model in models:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
            )
            print(f"[{model}] {response.choices[0].message.content}\n")
        except Exception as e:
            print(f"[{model}] Error: {e}\n")


if __name__ == "__main__":
    # Single turn
    print("=== Single Turn ===")
    print(chat("Explain async/await in Python in one sentence."))

    # Multi turn
    print("\n=== Multi Turn ===")
    multi_turn()

    # Model comparison
    print("\n=== Model Comparison ===")
    compare_models("What is the best programming language for AI? Answer in one sentence.")
