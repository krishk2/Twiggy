import { readIntent } from "./intent"
import type { Cart, Match, Preview } from "./types"
import type { Call } from "./useTools"

export function dialogue(cart: Cart, call: Call, update: (c: Cart) => void,
                         show: (m: Match[]) => void, review: (p?: Preview) => void) {
  return async (message: string) => {
    const { lower, filters } = readIntent(message)
    if (/^(yes|confirm|order|checkout|preview)$/.test(lower)) {
      if (!cart.lines.length) return "Which dish would you like to add?"
      review(await call<Preview>("preview_order"))
      return "Check the cart and use the confirmation button to place your order."
    }
    if (/^(make it (two|2)|do kar do)$/.test(lower)) {
      if (cart.lines.length !== 1) return "Which dish should I change? Use its quantity controls."
      const result = await call<Cart>("add_to_cart", {
        dish_id: cart.lines[0].dish.id, quantity: 2, set_quantity: true,
      })
      if (!result) return "That edit wasn’t available. Please check your budget."
      update(result)
      return "Updated to two servings. Your total is ₹" + result.total + "."
    }
    if (/^(something nice|food|hi|hello)$/.test(lower)) return "What dish are you in the mood for?"
    const matches = (await call<{ result: Match[] }>("search_restaurants", filters))?.result || []
    show(matches)
    return matches.length ? "Choose a dish below to add it to your cart." : "No matches. Which dish should I try?"
  }
}
