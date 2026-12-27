import { useState } from "react"
import { request } from "./api"
import type { Order } from "./types"

export function Cancel({ token, order, refresh }: {
  token: string; order: Order; refresh: () => void
}) {
  const [note, setNote] = useState("")
  async function cancel() {
    if (!confirm("Cancel this order?")) return
    try {
      await request("tools/cancel_order", token, { order_id: order.order_id })
      setNote("Order cancelled.")
    } catch { setNote("Cancellation unavailable. Check the latest status.") }
    refresh()
  }
  return <div>
    <small>Order {order.order_id}</small>
    {["PLACED", "ACCEPTED"].includes(order.status) &&
      <button className="link" onClick={cancel}>Cancel order</button>}
    <p role="status">{note}</p>
  </div>
}
