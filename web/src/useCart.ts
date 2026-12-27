import { useEffect, useState } from "react"
import type { Cart, Order, Preview } from "./types"
import type { Call } from "./useTools"

export function useCart(call: Call) {
  const [cart, setCart] = useState<Cart>({ lines: [], total: 0 })
  const [preview, setPreview] = useState<Preview>()
  const [receipt, setReceipt] = useState<Order>()
  useEffect(() => { call<Cart>("view_cart").then(c => c && setCart(c)) }, [call])
  async function edit(dish_id: string, quantity = 1, set_quantity = false) {
    setPreview(undefined)
    const result = await call<Cart>("add_to_cart", { dish_id, quantity, set_quantity })
    if (result) setCart(result)
  }
  async function approve() {
    if (!preview) return
    const { confirmation_id, second_confirmation_id } = preview
    const order = await call<Order>("place_order", { confirmation_id, second_confirmation_id })
    if (order?.second_confirmation_id) {
      return setPreview({ ...preview, second_confirmation_id: order.second_confirmation_id })
    }
    setPreview(undefined)
    if (order?.order_id) {
      setReceipt(order)
      setCart({ lines: [], total: 0 })
    }
  }
  return { cart, setCart, preview, setPreview, receipt, edit, approve }
}
