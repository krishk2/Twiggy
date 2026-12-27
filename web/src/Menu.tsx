import { useEffect, useState } from "react"
import type { Match } from "./types"
import type { Call } from "./useTools"
export function Menu({ call, ai, add, chat }: { chat: (show: (rows: Match[]) => void) => React.ReactNode; call: Call; ai: boolean; add: (id: string) => void }) {
  const [matches, setMatches] = useState<Match[]>()
  async function search(message: string) {
    const result = await call<{ result: Match[] }>(ai && message ? "suggest" : "search_restaurants",
      ai && message ? { message } : { query: message })
    setMatches(result?.result)
  }
  useEffect(() => { void search("") }, [call])
  return <section>
    <h1>What sounds good?</h1>
    {chat(setMatches)}
    <form className="search" onSubmit={e => {
      e.preventDefault()
      void search(String(new FormData(e.currentTarget).get("q")))
    }}>
      <input name="q" aria-label="Search" placeholder={ai ? "Ask Genie for a meal…" : "Try dosa or paneer"}/>
      <button>Search</button>
    </form>
    {!matches?.length && matches && <p>No matching dishes for this profile.</p>}
    {matches?.map(({ dish: d, name, eta_minutes }) => <article key={d.id}>
      <div><small>{name} · {eta_minutes} min · ★ {d.rating}</small><h3>{d.name}</h3>
        <small>{d.veg_type} · {d.allergens.join(", ") || "No listed allergens"}</small></div>
      <button onClick={() => add(d.id)}>+ ₹{d.price}</button>
    </article>)}
  </section>
}
