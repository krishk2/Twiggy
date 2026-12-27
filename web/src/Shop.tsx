import { Conversation } from "./Conversation"
import { Invite } from "./Invite"
import { Menu } from "./Menu"
import { CartPanel } from "./CartPanel"
import type { Preview, Profile } from "./types"
import { useCart } from "./useCart"
import { useTools } from "./useTools"

export function Shop({ token, profile, ai }: { token: string; profile: Profile; ai: boolean }) {
  const { call, busy, notice, last } = useTools(token)
  const { cart, setCart, preview, setPreview, receipt, edit, approve } = useCart(call)
  return <>
    <p>{profile.city} · {profile.diet} · ₹{profile.budget} budget
      {profile.allergens.length > 0 && " · Avoid " + profile.allergens.join(", ")}</p>
    <div role="status">{busy ? "Working…" : notice || (last && "Last action · " + last)}</div>
    {receipt && <p role="alert">Order placed · {receipt.order_id}. Open Orders for tracking.</p>}
    {!token.startsWith("tw_") && <Invite token={token}/>}
    <fieldset className="layout" disabled={busy}>
      <Menu call={call} ai={ai} add={edit} chat={show =>
        <Conversation token={token} order={receipt?.order_id} add={edit} receive={event => {
          if (event.message) setPreview(undefined)
          if (event.alternatives) show(event.alternatives, event.quantity, true)
          else if (event.matches) show(event.matches, event.quantity)
          if (event.cart) setCart(event.cart)
          if (event.preview) setPreview(event.preview)
        }}/>} />
      <CartPanel cart={preview?.cart ?? cart} preview={preview} address={profile.address || profile.city} remove={(id, count) => edit(id, count, true)}
        review={async () => setPreview(await call<Preview>("preview_order"))}
        approve={approve} back={() => setPreview(undefined)}/>
    </fieldset>
  </>
}
