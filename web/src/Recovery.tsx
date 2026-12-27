import type { SupabaseClient } from "@supabase/supabase-js"
import { useState } from "react"

export function Recovery({ auth }: { auth: SupabaseClient["auth"] }) {
  const [error, setError] = useState("")
  return <form onSubmit={async event => {
    event.preventDefault()
    const password = String(new FormData(event.currentTarget).get("password"))
    const result = await auth.updateUser({ password })
    if (result.error) return setError(result.error.message)
    await auth.signOut()
    location.replace("/")
  }}>
    <h1>Reset password</h1>
    <input type="password" aria-label="New password" name="password" placeholder="New password"
      autoComplete="new-password" minLength={8} required/>
    <button>Save and sign in again</button>
    <p role="status">{error}</p>
  </form>
}
