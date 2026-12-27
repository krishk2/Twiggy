import { useState } from "react"

type Props = { send: (message: string) => Promise<string>; last: string }
export function Conversation({ send, last }: Props) {
  const [turns, setTurns] = useState<string[]>([])
  async function submit(text: string) {
    if (!text.trim()) return
    setTurns(previous => [...previous, text])
    const reply = await send(text)
    setTurns(previous => [...previous, reply])
  }
  return <section className="chat">
    <h2>Ask Genie</h2>
    <p>Tell me what you’re craving, or ask me to update your cart.</p>
    <div aria-live="polite">{turns.map((text, i) =>
      <p key={i}><strong>{i % 2 ? "Genie" : "You"}</strong> {text}</p>)}</div>
    <form className="search" onSubmit={event => {
      event.preventDefault()
      void submit(String(new FormData(event.currentTarget).get("message")))
      event.currentTarget.reset()
    }}>
      <input name="message" aria-label="Message Genie" placeholder="Spicy food under ₹300" required/>
      <button>Send</button>
    </form>
    <small>{last && "Last action · " + last}</small>
  </section>
}
