<p align="center">
  <img src="assets/logo.png" alt="MaxRouter" width="120">
</p>

<h1 align="center">MaxRouter</h1>

<p align="center">
  <strong>One API key for every LLM.</strong><br>
  GPT-5.5, Claude, Gemini, DeepSeek, Grok — unified endpoint, smart routing, automatic failover.
</p>

<p align="center">
  <a href="https://makesence.dev">Website</a> •
  <a href="https://ai.silom.cn/console/dashboard?affCode=40ub8d5o">China / 国内</a> •
  <a href="https://s.apifox.cn/8d296eac-09cb-4a76-9ede-36a1722d6389">API Docs</a> •
  <a href="https://makesence.dev/console/modelGround">Model List</a>
</p>

---

## Why MaxRouter?

Managing 5 LLM providers means 5 sets of API keys, 5 billing dashboards, 5 SDKs, and 5 different error formats.

MaxRouter gives you **one endpoint, one API key, one billing** — and routes your requests to the best model automatically.

```
Your App → MaxRouter → OpenAI / Anthropic / Google / DeepSeek / xAI / ...
```

## Quick Start

### 1. Get your API key

Sign up at [maxrouter.io](https://makesence.dev) and create an API key in the console.

### 2. Make your first request

```bash
curl https://maxrouter.io/llm-api/v1/chat/completions \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

### 3. Use with any OpenAI-compatible SDK

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://maxrouter.io/llm-api/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(response.choices[0].message.content)
```

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: "YOUR_API_KEY",
  baseURL: "https://maxrouter.io/llm-api/v1",
});

const response = await client.chat.completions.create({
  model: "gpt-4o",
  messages: [{ role: "user", content: "Hello!" }],
});
console.log(response.choices[0].message.content);
```

## Features

| Feature | Description |
|---------|-------------|
| **180+ Models** | GPT-5.5, Claude 4, Gemini 3, DeepSeek, Grok, Qwen, and more |
| **OpenAI Compatible** | Drop-in replacement — same API format, same SDKs |
| **Streaming** | Real-time token-by-token SSE responses |
| **Function Calling** | Tool use and structured output |
| **Image Generation** | Text-to-image and image editing via chat completions |
| **Anthropic Format** | Native Anthropic API format support |
| **Auto Failover** | Automatic retry and model fallback on errors |
| **Pay As You Go** | No monthly fees on the free tier — pay only for tokens used |

## Supported Providers

| Provider | Models |
|----------|--------|
| **OpenAI** | gpt-5.5, gpt-5.4, gpt-5.4-mini, gpt-4o, gpt-4o-mini, o3-mini |
| **Anthropic** | claude-opus-4, claude-sonnet-4, claude-haiku-4.5 |
| **Google** | gemini-3.5-flash, gemini-2.5-pro, gemini-2.5-flash |
| **xAI** | grok-4, grok-3, grok-3-mini |
| **DeepSeek** | deepseek-v3.2, deepseek-r1 |
| **Alibaba** | qwen-3.5-plus, qwen-3-coder |
| **Moonshot** | kimi-k2.5, kimi-k2.6 |

Full model list: [maxrouter.io/console/modelGround](https://makesence.dev/console/modelGround)

## Pricing Tiers

| | Free | Pro | Enterprise |
|---|---|---|---|
| **Models** | 50+ | 120+ | 180+ |
| **Requests** | 60/min | 300/min | Unlimited |
| **Tokens** | 100K/min | 500K/min | Unlimited |
| **Discount** | Standard | 5% off | 15% off |
| **Support** | Community | Priority | Dedicated |
| **Price** | Free | $0.10/mo | Contact us |

Model-specific pricing: [maxrouter.io/console/modelGround](https://makesence.dev/console/modelGround)

## Use Cases

### Coding Assistants
Power your IDE plugins (Cursor, Cline, Claude Code) with any model through a single API key.

```python
# Use Claude for coding, GPT-4o for review — same client
client.chat.completions.create(model="claude-sonnet-4", messages=coding_prompt)
client.chat.completions.create(model="gpt-4o", messages=review_prompt)
```

### Multi-Model Fallback
Never go down. If one provider fails, MaxRouter automatically routes to the next.

### Cost Optimization
Switch between models based on task complexity — use expensive models for hard problems, cheap models for simple ones.

```python
# Hard problem → GPT-5.5
if is_complex(task):
    model = "gpt-5.5"
else:
    model = "deepseek-v3.2"  # 20x cheaper
```

## Documentation

- [API Reference](https://s.apifox.cn/8d296eac-09cb-4a76-9ede-36a1722d6389) — Full API documentation
- [Claude Usage Guide](https://s.apifox.cn/8d296eac-09cb-4a76-9ede-36a1722d6389/9020806m0) — Connect Claude Code via MaxRouter
- [Codex Usage Guide](https://s.apifox.cn/8d296eac-09cb-4a76-9ede-36a1722d6389/9020807m0) — Connect OpenAI Codex via MaxRouter
- [OpenClaw Usage Guide](https://s.apifox.cn/8d296eac-09cb-4a76-9ede-36a1722d6389/9020808m0) — Connect OpenClaw via MaxRouter

## Examples

See the [examples/](examples/) directory for complete code samples:

- [Python: Basic Chat](examples/python/basic_chat.py)
- [Python: Streaming](examples/python/streaming.py)
- [Python: Function Calling](examples/python/function_calling.py)
- [Python: Image Generation](examples/python/image_generation.py)
- [Node.js: Basic Chat](examples/node/basic_chat.js)
- [Node.js: Streaming](examples/node/streaming.js)
- [cURL Examples](examples/curl/examples.sh)

## Base URL

```
https://maxrouter.io/llm-api
```

All endpoints follow the OpenAI API format:
- `POST /v1/chat/completions` — Chat completions
- `GET /v1/models` — List available models

## Contributing

Found a bug? Have a model request? Open an [issue](https://github.com/mp2226760994/maxrouter/issues).

## License

MIT

---

<p align="center">
  Made by <a href="https://makesence.dev">MaxRouter</a> — One API key for every LLM.<br>
  <a href="https://ai.silom.cn/console/dashboard?affCode=40ub8d5o">China / 国内用户入口</a>
</p>
