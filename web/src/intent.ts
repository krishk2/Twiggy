export function readIntent(text: string) {
  const lower = text.trim().toLowerCase()
  const price = lower.match(/(under|below|up to)\s*₹?\s*(\d+)/)
  const minutes = lower.match(/(\d+)\s*min/)
  const dish = lower.match(/paneer|biryani|dosa|rice|idli|noodles|chicken|prawn|dessert/)
  const limit = price ? Number(price[2]) - Number(price[1] !== "up to") : undefined
  const filters = {
    query: dish?.[0] ?? (price || minutes || lower.includes("spicy") ? "" : lower),
    min_spice: lower.includes("spicy") ? 4 : 0,
    max_price: limit,
    max_eta: minutes ? Number(minutes[1]) : undefined,
  }
  return { lower, filters, limit }
}
