import { Cancel } from "./Cancel"
import { useEffect, useState } from "react"
import { request } from "./api"
import type { Order, Cart } from "./types"
type Purchase = Order & Cart & { placed: number }
export function Orders({ token }: { token: string }) {
  const [orders, setOrders] = useState<Purchase[]>([])
  const [notice, setNotice] = useState("Loading orders…")
  async function refresh() {
    try {
      const rows = await request<Purchase[]>("orders", token)
      setOrders(rows)
      setNotice(rows.length ? "" : "Your first order will appear here.")
    } catch { setNotice("Couldn’t refresh your orders.") }
  }
  useEffect(() => {
    void refresh()
    const timer = setInterval(refresh, 5000)
    return () => clearInterval(timer)
  }, [token])
  return <section><h1>Your orders</h1><p role="status">{notice}</p>
    {orders.map(order => <aside key={order.order_id}>
      <small>{new Date(order.placed * 1000).toLocaleString()} · ₹{order.total}</small>
      <h2 aria-live="polite">{order.status.replaceAll("_", " ")}</h2>
      {order.lines.map(l => <p key={l.dish.id}>{l.quantity} × {l.dish.name}</p>)}
      <Cancel token={token} order={order} refresh={refresh}/>
    </aside>)}
  </section>
}
