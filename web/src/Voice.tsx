import { useState } from "react"
type Recognition = {
  lang: string
  onresult: (event: { results: { transcript: string }[][] }) => void
  onerror: () => void
  onend: () => void
  start: () => void
}

export function Voice({ fill }: { fill: (text: string) => void }) {
  const [status, setStatus] = useState("")
  const Speech = (window as Window & { webkitSpeechRecognition?: new () => Recognition })
    .webkitSpeechRecognition
  if (!Speech) return null
  function listen(lang: string) {
    if (!Speech) return
    const mic = new Speech()
    mic.lang = lang
    mic.onresult = e => fill(e.results[0][0].transcript)
    mic.onerror = () => setStatus("Voice unavailable. Type your request.")
    mic.onend = () => setStatus(s => s === "Listening…" ? "" : s)
    setStatus("Listening…")
    mic.start()
  }
  return <details><summary>Dictate a message</summary>
    <small>Your browser may process audio online. Review before sending.</small>
    <button onClick={() => listen("en-IN")}>English</button>
    <button onClick={() => listen("hi-IN")}>हिन्दी</button> {status}</details>
}
