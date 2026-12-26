import type { Cart, Preview } from "./types"

type Props = {
  cart: Cart
  preview?: Preview
  remove: (id: string) => void
  review: () => void
  approve: () => void
  back: () => void
}

export function CartPanel({ cart, preview, remove, review, approve, back }: Props) {
  return <aside>
    <h2>{preview ? "Review order" : "Your cart"}</h2>
    {!cart.lines.length && <p>Add a dish to get started.</p>}
    {cart.lines.map(({ dish, quantity }) => <article key={dish.id}>
      <div>{quantity} × {dish.name}<br/>₹{quantity * dish.price}</div>
      {!preview && <button className="link" onClick={() => remove(dish.id)}>Remove</button>}
    </article>)}
    <h3>Total ₹{cart.total}</h3>
    {preview ? <>
      {preview.second_confirmation_id && <p>Over ₹2,000. Confirm this amount again.</p>}
      <button onClick={approve}>Yes, place order</button>
      <button className="link" onClick={back}>Go back</button>
    </> : <button disabled={!cart.lines.length} onClick={review}>Preview order</button>}
  </aside>
}
