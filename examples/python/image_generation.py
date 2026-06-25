"""
MaxRouter - Image Generation Example (Python)

Generate images using the chat completions API.
"""

from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://maxrouter.io/llm-api/v1",
)


def generate_image(prompt: str, model: str = "Nano Banana"):
    """Generate an image from a text prompt."""
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    content = response.choices[0].message.content
    print(f"Response: {content[:200]}...")
    return content


def generate_image_with_options(prompt: str, size: str = "2K", ratio: str = "16:9"):
    """Generate image with size and aspect ratio options."""
    response = client.chat.completions.create(
        model="Nano Banana",
        messages=[{"role": "user", "content": prompt}],
        extra_body={"image_size": size, "aspect_ratio": ratio},
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    print("=== Text to Image ===")
    generate_image("A shiba inu wearing an astronaut suit, cartoon style")

    print("\n=== Image with Options ===")
    generate_image_with_options("A futuristic city at sunset", size="2K", ratio="16:9")
