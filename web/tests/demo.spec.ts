import { expect, test } from "@playwright/test"

const origin = process.env.TEST_UI_ORIGIN || "http://127.0.0.1:5173"

test("review before placing a demo order", async ({ page }) => {
  test.setTimeout(150000)
  await page.route("**/api/config", route => route.fulfill({ json: { ai: false } }))
  await page.goto(origin)
  await page.getByLabel("Message Genie").fill("something nice")
  await page.getByRole("button", { name: "Send" }).click()
  await expect(page.getByText(/What dish or cuisine/)).toBeVisible({ timeout: 30000 })
  await page.getByRole("textbox", { name: "Search" }).fill("Mysore Masala Dosa")
  await page.getByRole("button", { name: "Search" }).click()
  await page.getByRole("article").filter({ hasText: "Mysore Masala Dosa" })
    .first().getByRole("button").click()
  await page.getByRole("button", { name: "Preview order" }).click()
  await expect(page.getByRole("heading", { name: "Review order" })).toBeVisible({ timeout: 30000 })
  await expect(page.getByRole("alert")).toHaveCount(0)
  await page.getByRole("button", { name: "Yes, place order" }).click()
  await expect(page.getByRole("alert")).toContainText("Order placed", { timeout: 30000 })
  await expect(page.getByText(/Delivery .* ACCEPTED/)).toBeVisible({ timeout: 24000 })
  await page.reload()
  await page.getByRole("button", { name: "Orders" }).click()
  await expect(page.getByText(/1 × Mysore Masala Dosa/)).toBeVisible({ timeout: 15000 })
})
