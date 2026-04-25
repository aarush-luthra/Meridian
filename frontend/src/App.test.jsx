import { fireEvent, render, screen } from "@testing-library/react";
import { vi } from "vitest";
import App from "./App";

vi.mock("./lib/api", () => ({
  login: vi.fn().mockResolvedValue({ access_token: "demo-token" }),
  fetchJson: vi.fn().mockImplementation((path) => {
    const responseMap = {
      "/suppliers": [{ id: 1 }],
      "/raw-material-lots": [{ id: 1 }, { id: 2 }],
      "/production-batches": [{ id: 1 }],
      "/finished-goods-lots": [{ id: 1 }],
      "/dispatches": [{ id: 1 }],
      "/inventory/overview": {
        expiry_alerts: [{ id: 1 }],
        fefo_recommendations: [{ id: 1 }]
      },
      "/analytics/dashboard": {
        supplier_quality_scores: [{ id: 1 }]
      }
    };

    return Promise.resolve(responseMap[path] ?? []);
  })
}));

describe("App", () => {
  it("renders the landing page hero", () => {
    render(<App />);

    expect(screen.getByText("Total visibility across every ingredient, batch, and delivery.")).toBeInTheDocument();
    expect(screen.getByRole("heading", { name: "Know What Went In. Know Where It Went." })).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Explore Meridian" })).toBeInTheDocument();
  });

  it("renders the supporting sections", () => {
    render(<App />);

    expect(screen.getByText("For the teams running production lot by lot")).toBeInTheDocument();
    expect(screen.getByText("Built for Audits, Recalls, and Daily Operations.")).toBeInTheDocument();
    expect(screen.getByText("Trace a lot fast, act with confidence")).toBeInTheDocument();
  });

  it("opens the sign-in panel and loads the workspace preview", async () => {
    render(<App />);

    fireEvent.click(screen.getByRole("button", { name: "Sign in" }));
    fireEvent.click(screen.getByRole("button", { name: "Sign in to Meridian" }));

    expect(await screen.findByText("Meridian Dashboard")).toBeInTheDocument();
    expect(screen.getByText("Lot-level operations, traceability, and compliance in one view")).toBeInTheDocument();
    expect(screen.getByText("Traceability Backbone")).toBeInTheDocument();
  });
});
