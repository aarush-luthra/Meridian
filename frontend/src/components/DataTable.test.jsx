import { render, screen } from "@testing-library/react";
import DataTable from "./DataTable";

describe("DataTable", () => {
  it("renders an empty state", () => {
    render(<DataTable columns={[{ key: "name", label: "Name" }]} rows={[]} emptyMessage="Nothing here." />);
    expect(screen.getByText("Nothing here.")).toBeInTheDocument();
  });

  it("renders row values", () => {
    render(
      <DataTable
        columns={[{ key: "name", label: "Name" }, { key: "role", label: "Role" }]}
        rows={[{ id: 1, name: "Anita", role: "Operator" }]}
      />
    );
    expect(screen.getByText("Anita")).toBeInTheDocument();
    expect(screen.getByText("Operator")).toBeInTheDocument();
  });
});
