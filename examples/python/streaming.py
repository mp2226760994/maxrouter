"""
MaxRouter - Streaming Example (Python)

Real-time token-by-token streaming response.
"""

from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://maxrouter.io/llm-api/v1",
)


def stream_chat(prompt: str, model: str = "gpt-4o"):
    """Stream a response token by token."""
    stream = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    )

    print(f"[{model}] ", end="", flush=True)
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


def stream_with_usage(prompt: str, model: str = "gpt-4o"):
    """Stream with token usage tracking."""
    stream = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        stream=True,
        stream_options={"include_usage": True},
    )

    full_response = []
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            full_response.append(content)
            print(content, end="", flush=True)
        if chunk.usage:
            print(f"\n\n[Tokens] prompt: {chunk.usage.prompt_tokens}, "
                  f"completion: {chunk.usage.completion_tokens}, "
                  f"total: {chunk.usage.total_tokens}")


if __name__ == "__main__":
    print("=== Basic Streaming ===")
    stream_chat("Write a haiku about programming.")

    print("\n=== Streaming with Usage ===")
    stream_with_usage("Explain what an API gateway is in 3 sentences.")
