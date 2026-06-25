# LLM API Best Practices

Practical tips for building reliable AI applications with MaxRouter.

## 1. Implement Fallback Logic

Never depend on a single model. Use MaxRouter's multi-model support to handle failures gracefully.

```python
from openai import OpenAI

client = OpenAI(api_key="YOUR_KEY", base_url="https://maxrouter.io/llm-api/v1")

FALLBACK_MODELS = ["gpt-4o", "claude-sonnet-4", "gemini-2.5-flash"]

def chat_with_fallback(prompt, models=FALLBACK_MODELS):
    for model in models:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                timeout=30,
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"{model} failed: {e}, trying next...")
    raise RuntimeError("All models failed")
```

## 2. Use Streaming for Better UX

Streaming reduces perceived latency from 5-10 seconds to under 1 second.

```python
stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": prompt}],
    stream=True,
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## 3. Set Reasonable Timeouts

```python
response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
    timeout=30,        # 30 second timeout
    max_tokens=4096,   # Limit output length
)
```

## 4. Cache Responses

Avoid redundant API calls by caching identical requests.

```python
import hashlib
import json

def cache_key(prompt, model):
    return hashlib.md5(f"{model}:{prompt}".encode()).hexdigest()

# Use Redis, SQLite, or in-memory dict for caching
cache = {}

def cached_chat(prompt, model="gpt-4o"):
    key = cache_key(prompt, model)
    if key in cache:
        return cache[key]
    
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    result = response.choices[0].message.content
    cache[key] = result
    return result
```

## 5. Monitor Token Usage

Track your spending by monitoring usage data from responses.

```python
response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
    stream=True,
    stream_options={"include_usage": True},
)

for chunk in response:
    if chunk.usage:
        print(f"Tokens used: {chunk.usage.total_tokens}")
        print(f"  Prompt: {chunk.usage.prompt_tokens}")
        print(f"  Completion: {chunk.usage.completion_tokens}")
```

## 6. Choose Models by Task

| Task | Recommended Model | Why |
|------|-------------------|-----|
| Simple Q&A | gpt-4o-mini | Fast, cheap |
| Complex coding | claude-sonnet-4 | Best code quality |
| Long documents | gemini-2.5-flash | 1M context window |
| Image analysis | gpt-4o | Best multimodal |
| High volume | deepseek-v3.2 | Lowest cost |
| Reasoning | o3-mini | Specialized |

## 7. Handle Rate Limits

```python
import time

def chat_with_retry(prompt, max_retries=3):
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}],
            )
            return response.choices[0].message.content
        except Exception as e:
            if "rate" in str(e).lower() and attempt < max_retries - 1:
                wait = 2 ** attempt  # Exponential backoff
                time.sleep(wait)
            else:
                raise
```
