import type { SupabaseClient } from "@supabase/supabase-js"
import { useState } from "react"

export function Login({ auth }: { auth: SupabaseClient["auth"] }) {
  const [notice, setNotice] = useState("")
  return <form onSubmit={async event => {
    event.preventDefault()
    const values = new FormData(event.currentTarget)
    const credentials = { email: String(values.get("email")), password: String(values.get("password")) }
    const signUp = (event.nativeEvent as SubmitEvent).submitter?.id === "register"
    const result = signUp ? await auth.signUp(credentials) : await auth.signInWithPassword(credentials)
    setNotice(result.error?.message ?? "Check your inbox to finish signing up.")
  }}>
    <h1>Welcome to Twiggy</h1>
    <input required name="email" type="email" placeholder="Email" aria-label="Email"/>
    <input required name="password" type="password" placeholder="Password" aria-label="Password"/>
    <button>Sign in</button>
    <button id="register">Create account</button>
    <p role="status">{notice}</p>
  </form>
}
