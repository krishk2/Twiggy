import { apiRoot } from "./endpoint"
import { useEffect, useState } from "react"
import type { Dish } from "./types"

export function Guest({ code }: { code: string }) {
  const [menu, setMenu] = useState<Dish[]>([])
  const [status, setStatus] = useState("Opening invitation...")
  async function submit(dish = "") {
    try {
      const response = await fetch(apiRoot + "guest", {
        method: "POST", headers: { "Content-Type": "application/json", code },
        body: JSON.stringify({ dish }),
      })
      if (!response.ok) throw new Error()
      setMenu(await response.json())
      setStatus(dish ? "Added one serving." : "Check allergens before adding.")
    } catch {
      setStatus("Invitation expired or the host's cart cannot accept this dish.")
    }
  }
  useEffect(() => { void submit() }, [code])
  return <main><h1>Join a group order</h1><p role="status">{status}</p>
    {menu.map(d => <article key={d.id}>
      <div>{d.name} · {d.veg_type}<p>{d.allergens.join(", ") || "No listed allergens"}</p></div>
      <button onClick={() => submit(d.id)}>+ ₹{d.price}</button>
    </article>)}</main>
}
