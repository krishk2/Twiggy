export type Dish = {
  id: string
  name: string
  price: number
  rating: number
  veg_type: string
  allergens: string[]
}
export type Match = { name: string; dish: Dish; eta_minutes: number }
export type Cart = { lines: { dish: Dish; quantity: number }[]; total: number }
export type Preview = { confirmation_id: string; cart: Cart; second_confirmation_id?: string }
export type Order = { status: string; order_id?: string; second_confirmation_id?: string }
export type Profile = { latitude?: number; longitude?: number; address?: string; diet: string; city: string; budget: number; allergens: string[] }
