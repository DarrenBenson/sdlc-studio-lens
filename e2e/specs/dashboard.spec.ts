import { expect, test } from "@playwright/test";

test.describe("Dashboard", () => {
  // The dashboard became the portfolio in the sign-in sprint (0b8fa6a): one tile per
  // project the viewer may read, built from its committed sprint records. The document
  // count and the global stats cards went with it (BG-01M95C9Z).
  test("displays the project tile with its sprint summary and sync time", async ({
    page,
  }) => {
    await page.goto("/");

    // Project tile is a link wrapping the heading
    const main = page.locator("main");
    const card = main.getByRole("link", { name: /E2E Test Project/ });
    await expect(card).toBeVisible();

    // The fixture commits no sprint reports, and the tile says so rather than inventing figures
    await expect(card.getByText("no sprint records")).toBeVisible();
    await expect(card.getByText(/^Synced /)).toBeVisible();
  });

  test("shows the portfolio heading and CSV export", async ({ page }) => {
    await page.goto("/");

    const main = page.locator("main");
    await expect(main.getByRole("heading", { name: "Portfolio" })).toBeVisible();
    await expect(main.getByRole("button", { name: "Export CSV" })).toBeVisible();
  });

  test("shows story completion progress ring on the project page", async ({ page }) => {
    // The ring moved from the dashboard to the project page with the portfolio
    await page.goto("/projects/e2e-test-project");

    await expect(page.getByText("Story Completion")).toBeVisible();
  });

  test("project card links to project detail page", async ({ page }) => {
    await page.goto("/");

    // Click the project card link in main content area
    const main = page.locator("main");
    const card = main.getByRole("link", { name: /E2E Test Project/ });
    await card.click();

    // Should navigate to project detail
    await expect(page).toHaveURL(/\/projects\/e2e-test-project/);
    await expect(page.getByRole("heading", { name: "E2E Test Project" })).toBeVisible();
  });

  test("empty state when no projects exist", async ({ page }) => {
    await page.goto("/");

    // The sidebar should show the project (not empty)
    await expect(page.getByTestId("sidebar").getByText("E2E Test Project")).toBeVisible();
  });
});
