import { test, expect } from "@playwright/test"

const origin = process.env.TEST_UI_ORIGIN || "http://127.0.0.1:5173"

test("a guest may add without receiving the host session", async ({ browser }) => {
  const guest = await browser.newContext()
  const page = await guest.newPage()
  const additions: string[] = []
  await page.route("**/api/guest", async route => {
    const request = route.request()
    expect(request.headers().authorization).toBeUndefined()
    expect(request.headers().code).toBe("host.invitation")
    const { dish } = request.postDataJSON()
    if (dish) additions.push(dish)
    await route.fulfill({ json: [
      { id: "D1", name: "Dosa", price: 180, veg_type: "veg", allergens: ["dairy"] },
    ] })
  })
  await page.goto(origin + "/#join=host.invitation")
  await expect(page.getByText("dairy")).toBeVisible()
  await page.getByRole("button", { name: /180/ }).click()
  await expect(page.getByRole("status")).toHaveText("Added one serving.")
  await expect(page.getByText("Preview order")).toHaveCount(0)
  expect(additions).toEqual(["D1"])
  await guest.close()
})
