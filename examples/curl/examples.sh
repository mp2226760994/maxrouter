#!/bin/bash
# MaxRouter - cURL Examples
# Base URL: https://maxrouter.io/llm-api

API_KEY="YOUR_API_KEY"
BASE_URL="https://maxrouter.io/llm-api/v1"

# ============================================
# 1. Basic Chat
# ============================================
echo "=== Basic Chat ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello!"}]
  }' | python3 -m json.tool

# ============================================
# 2. Streaming
# ============================================
echo -e "\n=== Streaming ==="
curl -sN "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Count from 1 to 5"}],
    "stream": true
  }'

# ============================================
# 3. Multi-turn Conversation
# ============================================
echo -e "\n=== Multi-turn ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a Python expert."},
      {"role": "user", "content": "How do I read a JSON file?"},
      {"role": "assistant", "content": "Use json.load() with open()."},
      {"role": "user", "content": "Show me an example."}
    ]
  }' | python3 -m json.tool

# ============================================
# 4. Function Calling
# ============================================
echo -e "\n=== Function Calling ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "What is the weather in Beijing?"}],
    "tools": [{
      "type": "function",
      "function": {
        "name": "get_weather",
        "description": "Get weather for a city",
        "parameters": {
          "type": "object",
          "properties": {
            "city": {"type": "string"}
          },
          "required": ["city"]
        }
      }
    }],
    "tool_choice": "auto"
  }' | python3 -m json.tool

# ============================================
# 5. Image Generation
# ============================================
echo -e "\n=== Image Generation ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Nano Banana",
    "messages": [{"role": "user", "content": "Draw a cat wearing sunglasses"}]
  }' | python3 -m json.tool

# ============================================
# 6. List Available Models
# ============================================
echo -e "\n=== List Models ==="
curl -s "$BASE_URL/models" \
  -H "Authorization: Bearer $API_KEY" | python3 -m json.tool

# ============================================
# 7. Using Different Models
# ============================================
echo -e "\n=== Claude ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-4",
    "messages": [{"role": "user", "content": "Say hello in 3 languages"}]
  }' | python3 -m json.tool

echo -e "\n=== Gemini ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-2.5-flash",
    "messages": [{"role": "user", "content": "What is 2+2?"}]
  }' | python3 -m json.tool
