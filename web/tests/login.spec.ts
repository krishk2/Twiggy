import { expect, test } from "@playwright/test"

const origin = process.env.TEST_UI_ORIGIN || "http://127.0.0.1:5173"

test("Supabase sign-in and sign-out with a simulated Auth endpoint", async ({ page }) => {
  const user = { id: "00000000-0000-4000-8000-000000000001", email: "test@example.com" }
  await page.route("**/api/config", route => route.fulfill({ json: {
    url: origin, key: "sb_publishable_example", ai: false,
  } }))
  await page.route("**/auth/v1/**", route => route.fulfill({ json: {
    access_token: "local-test", refresh_token: "refresh", expires_in: 3600, user,
  } }))
  await page.route("**/api/profile", route => route.fulfill({ json: {
    city: "Pune", diet: "jain", address: "Test address", budget: 450, allergens: ["soy"],
  } }))
  await page.route("**/api/tools/**", route => route.fulfill({ json: {
    result: [], lines: [], total: 0,
  } }))
  await page.goto(origin)
  await page.getByLabel("Email").fill(user.email)
  await page.getByLabel("Password").fill("sample-password")
  await page.getByText("Sign in", { exact: true }).click()
  await page.getByText("Profile", { exact: true }).click()
  await expect(page.getByLabel("Address")).toHaveValue("Test address")
  await page.getByText("Sign out").click()
  await expect(page.getByLabel("Email")).toBeVisible()
})
