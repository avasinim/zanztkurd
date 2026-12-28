export class BodyTooLargeError extends Error {
  constructor() {
    super("Request body exceeds the configured byte limit");
    this.name = "BodyTooLargeError";
  }
}

/**
 * Read and parse JSON without buffering an unbounded request body.
 * The declared Content-Length is an early-rejection hint; the stream byte
 * count is authoritative when the header is absent or inaccurate.
 */
export async function readBoundedJson<T = unknown>(request: Request, maxBytes: number): Promise<T> {
  if (!Number.isSafeInteger(maxBytes) || maxBytes < 1) {
    throw new RangeError("maxBytes must be a positive safe integer");
  }

  const declaredLength = request.headers.get("content-length");
  if (declaredLength !== null) {
    const parsedLength = Number(declaredLength);
    if (Number.isFinite(parsedLength) && parsedLength > maxBytes) {
      throw new BodyTooLargeError();
    }
  }

  const reader = request.body?.getReader();
  if (!reader) throw new SyntaxError("Request body is empty");

  const chunks: Uint8Array[] = [];
  let totalBytes = 0;
  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      totalBytes += value.byteLength;
      if (totalBytes > maxBytes) {
        try { await reader.cancel(); } catch { /* preserve the size error */ }
        throw new BodyTooLargeError();
      }
      chunks.push(value);
    }
  } finally {
    reader.releaseLock();
  }

  const bytes = new Uint8Array(totalBytes);
  let offset = 0;
  for (const chunk of chunks) {
    bytes.set(chunk, offset);
    offset += chunk.byteLength;
  }
  return JSON.parse(new TextDecoder().decode(bytes)) as T;
}
