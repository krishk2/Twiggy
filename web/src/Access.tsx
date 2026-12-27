import { useState } from "react"
import { request } from "./api"

export function Access({ token }: { token: string }) {
  const [key, setKey] = useState("")
  const [note, setNote] = useState("")
  async function change(revoke: boolean) {
    try {
      const data = await request<{ token: string | null }>("access?revoke=" + revoke, token, {})
      setKey(data.token || "")
      setNote(revoke ? "Access revoked." : "Copy this token now. It expires in 24 hours.")
    } catch { setNote("Couldn’t update access. Sign in again.") }
  }
  return <details><summary>Connect an assistant</summary>
    <p>Use your Twiggy API address ending in /mcp with a Bearer token.
      Creating a new token disconnects previous assistants.</p>
    <button onClick={() => change(false)}>Create token</button>
    <button className="link" onClick={() => change(true)}>Revoke access</button>
    <p role="status">{note}</p>
    {key && <input aria-label="Assistant token" readOnly value={key} onFocus={e => e.target.select()}/>}
  </details>
}
