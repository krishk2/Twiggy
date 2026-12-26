import { request } from "./api"

export function Setup({ token }: { token: string }) {
  return <form onSubmit={async event => {
    event.preventDefault()
    const form = new FormData(event.currentTarget)
    const data = { ...Object.fromEntries(form), allergens: form.getAll("allergens"),
      budget: Number(form.get("budget")) }
    try {
      await request("profile", token, data, "PUT")
      location.reload()
    } catch (error) { alert(String(error)) }
  }}>
    <h1>Your preferences</h1>
    <label>City <select name="city">
      {["Bengaluru", "Delhi", "Mumbai", "Chennai", "Hyderabad", "Pune"].map(c => <option key={c}>{c}</option>)}
    </select></label>
    <input required aria-label="Address" name="address" placeholder="Delivery address"/>
    <label>Diet <select name="diet">
      {["veg", "jain", "eggetarian", "nonveg"].map(d => <option key={d}>{d}</option>)}
    </select></label>
    <label>Budget ₹ <input name="budget" type="number" required min="1" defaultValue="500"/></label>
    <fieldset><legend>Allergens</legend>
      {["egg", "peanut", "tree_nut", "soy", "dairy", "gluten", "shellfish"].map(a =>
        <label key={a}><input type="checkbox" value={a} name="allergens"/>{a} </label>)}
    </fieldset>
    <button>Save preferences</button>
  </form>
}
