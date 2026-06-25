/**
 * MaxRouter - Streaming Example (Node.js)
 *
 * Real-time token-by-token streaming response.
 */

import OpenAI from "openai";

const client = new OpenAI({
  apiKey: "YOUR_API_KEY",
  baseURL: "https://maxrouter.io/llm-api/v1",
});

async function streamChat(prompt, model = "gpt-4o") {
  const stream = await client.chat.completions.create({
    model,
    messages: [{ role: "user", content: prompt }],
    stream: true,
  });

  process.stdout.write(`[${model}] `);
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log();
}

async function main() {
  console.log("=== Streaming ===");
  await streamChat("Write a haiku about APIs.");

  console.log("\n=== Streaming with Claude ===");
  await streamChat("Explain what REST means in 2 sentences.", "claude-sonnet-4");
}

main().catch(console.error);
