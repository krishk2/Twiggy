import { useState } from "react"
import { stream } from "./stream"
import type { Cart, Dish, Match, Preview } from "./types"

export type Event = { tool?: string; arguments?: object; reply?: string; message?: string
  alternatives?: Match[]; matches?: Match[]; quantity?: number; usual?: Dish; cart?: Cart; preview?: Preview }

export function useChat(token: string, receive: (event: Event) => void) {
  const [events, setEvents] = useState<Event[]>([])
  const [busy, setBusy] = useState(false)
  function append(event: Event) {
    setEvents(list => [...list, event])
    receive(event)
  }
  async function send(message: string) {
    if (busy || !message.trim()) return
    append({ message })
    setBusy(true)
    try {
      await stream<Event>("chat", token, append, message)
    } catch {
      append({ reply: "Connection interrupted. Check your cart before trying again." })
    } finally {
      setBusy(false)
    }
  }
  return { events, busy, send }
}
