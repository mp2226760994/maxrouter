/**
 * MaxRouter - Basic Chat Example (Node.js)
 *
 * Uses the OpenAI SDK with MaxRouter as the backend.
 */

import OpenAI from "openai";

const client = new OpenAI({
  apiKey: "YOUR_API_KEY", // Get your key at https://makesence.dev/console
  baseURL: "https://maxrouter.io/llm-api/v1",
});

async function chat(prompt, model = "gpt-4o") {
  const response = await client.chat.completions.create({
    model,
    messages: [{ role: "user", content: prompt }],
  });
  return response.choices[0].message.content;
}

async function multiTurn(model = "gpt-4o") {
  const messages = [
    { role: "system", content: "You are a helpful coding assistant." },
  ];

  const questions = [
    "What is the difference between let and const in JavaScript?",
    "Which one should I use by default?",
  ];

  for (const q of questions) {
    messages.push({ role: "user", content: q });
    const response = await client.chat.completions.create({ model, messages });
    const reply = response.choices[0].message.content;
    messages.push({ role: "assistant", content: reply });
    console.log(`Q: ${q}`);
    console.log(`A: ${reply}\n`);
  }
}

async function main() {
  console.log("=== Single Turn ===");
  const answer = await chat("Explain closures in JavaScript in one sentence.");
  console.log(answer);

  console.log("\n=== Multi Turn ===");
  await multiTurn();
}

main().catch(console.error);
