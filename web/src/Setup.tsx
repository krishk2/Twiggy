import type { Profile } from "./types"
import { request } from "./api"

export function Setup({ token, profile }: { token: string; profile?: Profile }) {
  return <form onSubmit={async event => {
    event.preventDefault()
    const form = new FormData(event.currentTarget)
    const data = { ...Object.fromEntries(form), allergens: form.getAll("allergens"),
      latitude: form.get("latitude") || null, longitude: form.get("longitude") || null,
      budget: Number(form.get("budget")) }
    try {
      if (profile && !confirm("Save changes and clear your cart?")) return
      await request("profile", token, data, profile ? "PATCH" : "PUT")
      location.reload()
    } catch (error) { alert(String(error)) }
  }}>
    <h1>Your preferences</h1>
    <label>City <select name="city" defaultValue={profile?.city}>
      {["Bengaluru", "Delhi", "Mumbai", "Chennai", "Hyderabad", "Pune"].map(c => <option key={c}>{c}</option>)}
    </select></label>
    <input required aria-label="Address" name="address" defaultValue={profile?.address} placeholder="Delivery address"/>
    <details><summary>Delivery coordinates for ETA</summary>
      <p>Leave both blank to use the city centre.</p>
      <label>Latitude <input name="latitude" type="number" step="any" min="-90" max="90"
        defaultValue={profile?.latitude ?? ""}/></label>
      <label>Longitude <input name="longitude" type="number" step="any" min="-180" max="180"
        defaultValue={profile?.longitude ?? ""}/></label>
    </details>
    <label>Diet <select name="diet" defaultValue={profile?.diet}>
      {["veg", "jain", "eggetarian", "nonveg"].map(d => <option key={d}>{d}</option>)}
    </select></label>
    <label>Budget ₹ <input name="budget" type="number" required min="1" defaultValue={profile?.budget ?? 500}/></label>
    <fieldset><legend>Allergens</legend>
      {["egg", "peanut", "tree_nut", "soy", "dairy", "gluten", "shellfish"].map(a =>
        <label key={a}><input type="checkbox" value={a} defaultChecked={profile?.allergens.includes(a)} name="allergens"/>{a} </label>)}
    </fieldset>
    <button>Save preferences</button>
  </form>
}
