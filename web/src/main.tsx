import { createRoot } from "react-dom/client"
import { createClient } from "@supabase/supabase-js"
import { App } from "./App"
import { Login } from "./Login"
import { demo, request } from "./api"
import "./style.css"

const root = createRoot(document.getElementById("root")!)
async function start() {
  const config = await request<{ url: string; key: string; ai: boolean }>("config")
  if (!config.url || !config.key) {
    const token = await demo()
    root.render(<main><header>Twiggy <small>Genie · Demo order</small></header>
      <App token={token} ai={false}/></main>)
    return
  }
  const { auth } = createClient(config.url, config.key)
  auth.onAuthStateChange((_, session) => {
    root.render(<main><header>Twiggy
      {session && <button onClick={() => auth.signOut()}>Sign out</button>}
    </header>{session ? <App key={session.user.id} token={session.access_token} ai={config.ai}/>
      : <Login auth={auth}/>}</main>)
  })
}
start().catch(() => root.render(<p>Couldn’t connect to Twiggy. Check the API and seed data.</p>))
