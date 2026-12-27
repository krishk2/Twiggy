import { useEffect, useState } from "react"
import { request } from "./api"
import { Orders } from "./Orders"
import { Access } from "./Access"
import { Setup } from "./Setup"
import { Shop } from "./Shop"
import type { Profile } from "./types"

export function App({ token, ai }: { token: string; ai: boolean }) {
  const [profile, setProfile] = useState<Profile | null>()
  const [tab, setTab] = useState("Menu")
  const [error, setError] = useState("")
  useEffect(() => {
    request<Profile | null>("profile", token).then(setProfile).catch(e => setError(e.message))
  }, [token])
  if (error) return <p role="alert">{error}</p>
  if (profile === undefined) return <p>Getting your menu…</p>
  if (!profile) return <Setup token={token}/>
  const demo = token.startsWith("tw_")
  return <>
    <nav>{["Menu", "Orders", "Profile"].map(name =>
      <button key={name} aria-pressed={name === tab} onClick={() => setTab(name)}>{name}</button>)}</nav>
    {tab === "Menu" && <Shop token={token} profile={profile} ai={ai}/>}
    {tab === "Orders" && <Orders token={token}/>}
    {tab === "Profile" && (demo
      ? <p>Demo · {profile.city} · {profile.diet} · ₹{profile.budget} · Avoid {profile.allergens.join(", ")}</p>
      : <><Access token={token}/><Setup token={token} profile={profile}/></>)}
  </>
}
