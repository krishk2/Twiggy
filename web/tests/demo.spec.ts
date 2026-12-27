import { expect, test } from "@playwright/test"

test("review before placing a demo order", async ({ page }) => {
  test.setTimeout(90000)
  await page.goto("http://127.0.0.1:5173")
  await page.getByRole("textbox", { name: "Search" }).fill("Mysore Masala Dosa")
  await page.getByRole("button", { name: "Search" }).click()
  await page.getByRole("article").filter({ hasText: "Mysore Masala Dosa" })
    .first().getByRole("button").click()
  await page.getByRole("button", { name: "Preview order" }).click()
  await expect(page.getByRole("heading", { name: "Review order" })).toBeVisible()
  await expect(page.getByRole("alert")).toHaveCount(0)
  await page.getByRole("button", { name: "Yes, place order" }).click()
  await expect(page.getByRole("alert")).toContainText("Order placed")
  await page.reload()
  await page.getByRole("button", { name: "Orders" }).click()
  await expect(page.getByText(/1 × Mysore Masala Dosa/)).toBeVisible({ timeout: 15000 })
})
