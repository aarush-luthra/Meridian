import React from "react";
import { render, screen, fireEvent, act } from "@testing-library/react";
import { describe, it, expect, vi } from "vitest";
import App from "./App";
import { login, fetchJson } from "./lib/api";

// Mock the API calls
vi.mock("./lib/api", () => ({
  login: vi.fn(),
  fetchJson: vi.fn(),
}));

// Mock scrollIntoView
window.HTMLElement.prototype.scrollIntoView = vi.fn();

describe("App", () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("renders the landing page hero", () => {
    render(<App />);

    expect(screen.getByText("Total visibility across every ingredient, batch, and delivery.")).toBeInTheDocument();
    expect(screen.getByRole("heading", { name: "Know What Went In. Know Where It Went." })).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Explore Meridian" })).toBeInTheDocument();
  });

  it("opens the sign-in panel when clicking Demo Access", () => {
    render(<App />);

    const demoButton = screen.getByRole("button", { name: "Open Demo Access" });
    fireEvent.click(demoButton);

    expect(screen.getByRole("heading", { name: "Sign in without leaving the landing page" })).toBeInTheDocument();
  });

  it("handles login flow successfully", async () => {
    login.mockResolvedValueOnce({ access_token: "test_token" });

    // Provide a mocked response that contains required arrays to avoid undefined error
    fetchJson.mockImplementation(async (url) => {
      if (url === '/inventory/overview') {
        return { expiry_alerts: [], fefo_recommendations: [] };
      }
      if (url === '/analytics/dashboard') {
         return { supplier_quality_scores: [], batch_yield_analysis: [], dispatch_trends: [] };
      }
      return [];
    });

    render(<App />);

    // Open sign in
    fireEvent.click(screen.getByRole("button", { name: "Open Demo Access" }));

    // Submit form
    const submitButton = screen.getByRole("button", { name: "Sign in to Meridian" });

    await act(async () => {
      fireEvent.click(submitButton);
    });

    expect(login).toHaveBeenCalledWith("admin@meridian.local", "admin123");
  });
});
