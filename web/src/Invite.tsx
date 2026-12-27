import { useState } from "react"
import { request } from "./api"

export function Invite({ token }: { token: string }) {
  const [url, setUrl] = useState("")
  async function change(revoke: boolean) {
    try {
      const { code } = await request<{ code: string }>("group?revoke=" + revoke, token, {})
      setUrl(code ? location.origin + "/#join=" + code : "")
    } catch (error) {
      alert(String(error))
    }
  }
  return <details>
    <summary>Start a group order</summary>
    <p>Add a dish first. Anyone with the link can add from that restaurant for 15 minutes.
      Refresh before reviewing. Only you can check out.</p>
    <button onClick={() => change(false)}>Create new link</button>
    <button onClick={() => change(true)}>Revoke link</button>
    {url && <input aria-label="Guest link" value={url} readOnly onFocus={e => e.target.select()}/>}
    <button onClick={() => location.reload()}>Refresh cart</button>
  </details>
}
