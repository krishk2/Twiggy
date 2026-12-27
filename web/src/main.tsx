import { createRoot } from "react-dom/client"
import { createClient } from "@supabase/supabase-js"
import { Guest } from "./Guest"
import { App } from "./App"
import { Login } from "./Login"
import { demo, request } from "./api"
import { Recovery } from "./Recovery"
import "./style.css"
import "./account.css"

const root = createRoot(document.getElementById("root")!)
async function start() {
  if (location.hash.startsWith("#join=")) {
    root.render(<Guest code={location.hash.slice(6)}/>)
    return
  }
  const config = await request<{ url: string; key: string; ai: boolean }>("config")
  if (!config.url || !config.key) {
    let token = sessionStorage.getItem("twiggy-demo")
    if (token) {
      try { await request("profile", token) } catch { token = null }
    }
    token ||= await demo()
    sessionStorage.setItem("twiggy-demo", token)
    root.render(<main><header>Twiggy <small>Genie · Demo order</small></header>
      <App token={token} ai={false}/></main>)
    return
  }
  const { auth } = createClient(config.url, config.key)
  let recovering = false
  auth.onAuthStateChange((event, session) => {
    if (event === "PASSWORD_RECOVERY") recovering = true
    if (recovering && session) return root.render(<main><Recovery auth={auth}/></main>)
    root.render(<main><header>Twiggy
      {session && <button onClick={() => auth.signOut()}>Sign out</button>}
    </header>{session ? <App key={session.user.id} token={session.access_token} ai={config.ai}/>
      : <Login auth={auth}/>}</main>)
  })
}
start().catch(() => root.render(<p>Couldn’t connect to Twiggy. Check the API and seed data.</p>))
