import { apiRoot } from "./endpoint"

export async function request<T>(path: string, token = "", data?: object, method = "POST"): Promise<T> {
  const response = await fetch(apiRoot + path, {
    method: data ? method : "GET",
    headers: {
      "Content-Type": "application/json",
      ...(token && { Authorization: "Bearer " + token }),
    },
    body: JSON.stringify(data),
  })
  if (!response.ok) {
    const error = await response.json().catch(() => null)
    throw new Error(typeof error?.detail === "string" ? error.detail : "Request failed. Try again.")
  }
  return response.json()
}

export async function demo() {
  const { token } = await request<{ token: string }>("eval/token", "", {
    city: "Bengaluru", diet: "veg", allergens: ["peanut"], budget: 500,
  })
  return token
}
