import type { SupabaseClient } from "@supabase/supabase-js"
import { useState } from "react"

export function Login({ auth }: { auth: SupabaseClient["auth"] }) {
  const [notice, setNotice] = useState("")
  return <form onSubmit={async event => {
    event.preventDefault()
    const values = new FormData(event.currentTarget)
    const credentials = { email: String(values.get("email")), password: String(values.get("password")) }
    const action = (event.nativeEvent as SubmitEvent).submitter?.id
    if (action === "recover") {
      if (!credentials.email) return setNotice("Enter your email first.")
      const { error } = await auth.resetPasswordForEmail(credentials.email, { redirectTo: location.origin })
      return setNotice(error?.message || "Check your email for a password reset link.")
    }
    const signUp = action === "register"
    const result = signUp ? await auth.signUp({ ...credentials, options: { emailRedirectTo: location.origin } }) : await auth.signInWithPassword(credentials)
    setNotice(result.error?.message ?? "Check your inbox to finish signing up.")
  }}>
    <h1>Welcome to Twiggy</h1>
    <input required name="email" type="email" placeholder="Email" aria-label="Email"/>
    <input required name="password" type="password" placeholder="Password" aria-label="Password"/>
    <button>Sign in</button>
    <button id="register">Create account</button>
    <button className="link" id="recover" formNoValidate>Forgot password?</button>
    <p role="status">{notice}</p>
  </form>
}
