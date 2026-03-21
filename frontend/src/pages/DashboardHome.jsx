import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Truck, Factory, PackageOpen, ClipboardCheck } from 'lucide-react';
import Panel from "../components/Panel";
import DataTable from "../components/DataTable";

function formatDate(value) {
  if (!value) return "-";
  return new Date(value).toLocaleDateString("en-IN", {
    day: "2-digit", month: "short", year: "numeric"
  });
}

export default function DashboardHome({ dashboardData }) {
  const navigate = useNavigate();
  if (!dashboardData) return <div className="p-8">Loading Command Center...</div>;
  const { batches, dispatches, inventory, analytics } = dashboardData;

  return (
    <main className="dashboard-page flex-1 w-full">
      <header className="dashboard-topbar">
        <div>
          <p className="dashboard-kicker">Meridian Dashboard</p>
          <h1>Command Center</h1>
        </div>
      </header>

      {/* Quick Actions Grid matching landing page "role cards" or "workspace-card" */}
      <section className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-[92rem] mx-auto mb-16">
        <button onClick={() => navigate('/intake')} className="workspace-card flex flex-col items-center justify-center text-center group cursor-pointer hover:border-white/20 transition-all pt-10 pb-8 relative overflow-hidden">
           <div className="mb-4 text-[#a4f0c3] group-hover:scale-110 transition-transform relative z-10">
             <ClipboardCheck size={48} />
           </div>
           <strong className="text-[1.8rem] text-white relative z-10 font-bold">Log Material Intake</strong>
           <div className="absolute inset-0 bg-gradient-to-t from-[rgba(164,240,195,0.1)] to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
        </button>

        <button onClick={() => navigate('/production')} className="workspace-card flex flex-col items-center justify-center text-center group cursor-pointer hover:border-white/20 transition-all pt-10 pb-8 relative overflow-hidden">
           <div className="mb-4 text-[#ff7457] group-hover:scale-110 transition-transform relative z-10">
             <Factory size={48} />
           </div>
           <strong className="text-[1.8rem] text-white relative z-10 font-bold">Start Production Batch</strong>
           <div className="absolute inset-0 bg-gradient-to-t from-[rgba(255,116,87,0.1)] to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
        </button>

        <button onClick={() => navigate('/dispatch')} className="workspace-card flex flex-col items-center justify-center text-center group cursor-pointer hover:border-white/20 transition-all pt-10 pb-8 relative overflow-hidden">
           <div className="mb-4 text-[#f5f0e6] group-hover:scale-110 transition-transform relative z-10">
             <Truck size={48} />
           </div>
           <strong className="text-[1.8rem] text-white relative z-10 font-bold">Dispatch Finished Goods</strong>
           <div className="absolute inset-0 bg-gradient-to-t from-[rgba(245,240,230,0.1)] to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
        </button>
      </section>

      {/* Existing Detailed Panels Layout Below */}
      <section className="dashboard-grid pb-20">
        <Panel title="Quality & Signals" subtitle="Expiry, FEFO, and supplier metrics.">
          <div className="dashboard-signal-list">
            <div className="dashboard-signal">
              <span>Expiry alerts</span>
              <strong className="text-white">{inventory.expiry_alerts.length}</strong>
            </div>
            <div className="dashboard-signal">
              <span>FEFO recommendations</span>
              <strong className="text-white">{inventory.fefo_recommendations.length}</strong>
            </div>
            <div className="dashboard-signal">
              <span>Supplier records</span>
              <strong className="text-white">{analytics.supplier_quality_scores.length}</strong>
            </div>
          </div>
        </Panel>

        <Panel title="Recent Dispatches" subtitle="Track outbound lot movement.">
          <DataTable
            columns={[
              { key: "invoice_number", label: "Invoice" },
              { key: "dispatch_date", label: "Date", render: (row) => formatDate(row.dispatch_date) },
              { key: "quantity_shipped", label: "Qty" },
            ]}
            rows={dispatches.slice(0, 5)}
            emptyMessage="No dispatches yet."
          />
        </Panel>

        <Panel title="Batch Yield" subtitle="Production linkage and yield.">
          <DataTable
            columns={[
              { key: "batch_name", label: "Batch" },
              { key: "product_name", label: "Product" },
              { key: "quantity_produced", label: "Produced" }
            ]}
            rows={batches.slice(0, 5)}
            emptyMessage="No production yet."
          />
        </Panel>
      </section>
    </main>
  );
}
