import { useEffect, useState } from "react"
import { request } from "./api"
import { Setup } from "./Setup"
import { Shop } from "./Shop"
import type { Profile } from "./types"

export function App({ token, ai }: { token: string; ai: boolean }) {
  const [profile, setProfile] = useState<Profile | null>()
  const [error, setError] = useState("")
  useEffect(() => {
    request<Profile | null>("profile", token).then(setProfile).catch(e => setError(e.message))
  }, [token])
  if (error) return <p role="alert">{error}</p>
  if (profile === undefined) return <p>Getting your menu…</p>
  if (!profile) return <Setup token={token}/>
  return <Shop token={token} profile={profile} ai={ai}/>
}
