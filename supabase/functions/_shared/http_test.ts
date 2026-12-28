import { BodyTooLargeError, readBoundedJson } from "./http.ts";

Deno.test("readBoundedJson parses JSON within the byte limit", async () => {
  const request = new Request("https://example.test/translate", {
    method: "POST",
    body: JSON.stringify({ text: "کوردی", target: "en" }),
  });
  const result = await readBoundedJson<{ text: string; target: string }>(request, 128);
  if (result.text !== "کوردی" || result.target !== "en") {
    throw new Error("Parsed JSON did not match the request body");
  }
});

Deno.test("readBoundedJson rejects an oversized declared Content-Length", async () => {
  const request = new Request("https://example.test/translate", {
    method: "POST",
    headers: { "content-length": "129" },
    body: "{}",
  });
  try {
    await readBoundedJson(request, 128);
    throw new Error("Expected BodyTooLargeError");
  } catch (error) {
    if (!(error instanceof BodyTooLargeError)) throw error;
  }
});

Deno.test("readBoundedJson rejects an oversized streamed body without Content-Length", async () => {
  const request = new Request("https://example.test/translate", {
    method: "POST",
    body: JSON.stringify({ text: "x".repeat(256) }),
  });
  try {
    await readBoundedJson(request, 128);
    throw new Error("Expected BodyTooLargeError");
  } catch (error) {
    if (!(error instanceof BodyTooLargeError)) throw error;
  }
});

Deno.test("readBoundedJson rejects malformed JSON", async () => {
  const request = new Request("https://example.test/translate", {
    method: "POST",
    body: "{not-json",
  });
  try {
    await readBoundedJson(request, 128);
    throw new Error("Expected SyntaxError");
  } catch (error) {
    if (!(error instanceof SyntaxError)) throw error;
  }
});
