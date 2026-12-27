import { expect, test } from "@playwright/test"

const origin = process.env.TEST_UI_ORIGIN || "http://127.0.0.1:5173"

test("recovery returns to the UI and requires a fresh login", async ({ page }) => {
  const user = { id: "00000000-0000-4000-8000-000000000001", email: "test@example.com" }
  await page.route("**/api/config", route => route.fulfill({ json: {
    url: origin, key: "sb_publishable_example", ai: false,
  } }))
  const actions: string[] = []
  await page.route("**/auth/v1/**", route => {
    const req = route.request()
    const url = new URL(req.url())
    actions.push(req.method() + " " + url.pathname)
    if (url.pathname.endsWith("/recover")) expect(url.searchParams.get("redirect_to")).toBe(origin)
    return route.fulfill({ json: user })
  })
  await page.goto(origin)
  await page.getByLabel("Email").fill(user.email)
  await page.getByText("Forgot password?").click()
  await expect(page.getByRole("status")).toContainText("password reset link")
  await page.goto(origin + "/?callback#access_token=test&refresh_token=test&expires_in=3600&token_type=bearer&type=recovery")
  await page.getByLabel("New password").fill("local-fake-password")
  await page.getByText("Save and sign in again").click()
  await expect(page.getByLabel("Email")).toBeVisible()
  expect(actions).toContain("PUT /auth/v1/user")
  expect(actions).toContain("POST /auth/v1/logout")
})
