import { expect, test } from "@playwright/test"

const origin = process.env.TEST_UI_ORIGIN || "http://127.0.0.1:5173"

test("optional meals stay outside the cart until selected", async ({ page }) => {
  await page.route("**/api/config", route => route.fulfill({ json: { ai: false } }))
  await page.goto(origin)
  await page.getByRole("article").first().waitFor()
  await page.getByLabel("Message Genie").fill("paneer biryani for two")
  await page.getByRole("button", { name: "Send" }).click()
  await expect(page.getByRole("heading", { name: /Alternatives/ })).toBeVisible()
  await expect(page.locator("aside article")).toHaveCount(0)
  const first = page.locator("section article").first()
  const name = await first.locator("h3").innerText()
  expect(name).toMatch(/paneer/i)
  await first.getByRole("button", { name: /2 servings/ }).click()
  await expect(page.locator("aside article")).toContainText("2 × " + name)
  await page.getByRole("button", { name: "Preview order" }).click()
  await expect(page.getByRole("heading", { name: "Review order" })).toBeVisible()
})
