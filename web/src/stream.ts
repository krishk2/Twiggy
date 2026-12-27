import { apiRoot } from "./endpoint"

export async function stream<T>(path: string, token: string, receive: (value: T) => void,
                                message?: string, signal?: AbortSignal) {
  const response = await fetch(apiRoot + path, {
    method: message ? "POST" : "GET",
    headers: { Authorization: "Bearer " + token, "Content-Type": "application/json" },
    body: message && JSON.stringify({ message }),
    signal,
  })
  if (!response.ok || !response.body) throw new Error("Stream unavailable")
  const reader = response.body.pipeThrough(new TextDecoderStream()).getReader()
  let buffer = ""
  while (true) {
    const { value, done } = await reader.read()
    if (done) break
    buffer += value
    const lines = buffer.split("\n")
    buffer = lines.pop() ?? ""
    for (const line of lines) {
      if (line.trim()) receive(JSON.parse(line.replace(/^data: /, "")))
    }
  }
}
