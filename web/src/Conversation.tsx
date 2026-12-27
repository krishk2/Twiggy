import { useState } from "react"
import { Delivery } from "./Delivery"
import { Voice } from "./Voice"
import { useChat, type Event } from "./useChat"

type Props = { token: string; order?: string; add: (id: string) => void; receive: (e: Event) => void }
export function Conversation({ token, order, add, receive }: Props) {
  const [text, fill] = useState("")
  const { events, busy, send } = useChat(token, receive)
  const hour = new Date().getHours()
  const suggestion = hour < 11 ? "idli" : hour < 16 ? "rice" : hour < 19 ? "dosa" : "biryani"
  return <section className="chat">
    <h2>Ask Genie</h2>
    <small>Try "my usual", "make it two", "swap dosa for idli" or "reset filters".</small>
    <button onClick={() => fill(suggestion)}>Try {suggestion} now</button>
    <div aria-live="polite">{events.map((e, i) => e.tool ?
      <details key={i}><summary>{e.tool}</summary><code>{JSON.stringify(e.arguments)}</code></details> :
      <p key={i}><strong>{e.message ? "You" : "Genie"}</strong> {e.message || e.reply}
        {e.reply && "speechSynthesis" in window &&
          <button onClick={() => speechSynthesis.speak(new SpeechSynthesisUtterance(e.reply))}>
            Listen</button>}
        {e.usual && <button onClick={() => add(e.usual!.id)}>Add again</button>}</p>)}</div>
    {order && <Delivery key={order} token={token} id={order}/>}
    <form className="search" onSubmit={event => {
      event.preventDefault()
      void send(text)
      fill("")
    }}>
      <input aria-label="Message Genie" value={text} maxLength={500} required
        onChange={e => fill(e.target.value)} placeholder="Spicy food under INR 300"/>
      <button disabled={busy}>{busy ? "Working..." : "Send"}</button>
    </form>
    <Voice fill={fill}/>
  </section>
}
