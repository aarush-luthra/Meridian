import { useRef, useState } from "react";
import { BrowserRouter as Router, Routes, Route, Navigate } from "react-router-dom";
import Navbar from "./components/common/Navbar";
import Layout from "./components/common/Layout";
import DashboardHome from "./pages/DashboardHome";
import TraceabilityDashboard from "./components/traceability/TraceabilityDashboard";
import NewGRN from "./components/grn/NewGRN";
import DataTable from "./components/common/DataTable";
import Panel from "./components/common/Panel";
import { fetchJson, login } from "./lib/api";

const navigation = [
  { label: "Workflows", target: "workflows" },
  { label: "Compliance", target: "platform" },
  { label: "Platform", target: "access" }
];

const logos = [
  "suppliers",
  "rm lots",
  "batches",
  "fg lots",
  "dispatches",
  "traceability",
  "qc",
  "documents",
  "exports",
  "inventory",
  "fefo",
  "expiry",
  "waste",
  "analytics",
  "recall ready"
];

const roleCards = [
  {
    title: "Supplier Intake",
    copy:
      "Capture supplier records, FSSAI details, incoming ingredient lots, and supporting documents in one factory-friendly intake flow.",
    tone: "slate"
  },
  {
    title: "Production Traceability",
    copy:
      "Link raw material lots to batches and finished goods so every jar can be traced back to what went in, when, and from whom.",
    tone: "mint"
  },
  {
    title: "Quality and Compliance",
    copy:
      "Run QC hold and release workflows, store supplier reports, and generate audit-ready PDF registers without chasing paper trails.",
    tone: "sand"
  },
  {
    title: "Inventory and Dispatch",
    copy:
      "Track lot balances, dispatch history, FEFO priorities, expiry risk, and waste so stock decisions stay grounded in reality.",
    tone: "pearl"
  }
];

const featureBullets = [
  "Built for small pickle and food manufacturers who need traceability without heavyweight ERP complexity.",
  "Designed around the real factory flow: supplier, raw lot, batch, finished goods, dispatch, then traceability.",
  "Focused on recall readiness, audit speed, stock discipline, and clear lot-level accountability."
];

function formatDate(value) {
  if (!value) {
    return "-";
  }

  return new Date(value).toLocaleDateString("en-IN", {
    day: "2-digit",
    month: "short",
    year: "numeric"
  });
}

function Dashboard({ dashboardData, onSignOut }) {
  const {
    suppliers,
    lots,
    batches,
    finishedGoods,
    dispatches,
    inventory,
    analytics
  } = dashboardData;

  const statCards = [
    { label: "Suppliers", value: suppliers.length },
    { label: "Raw Material Lots", value: lots.length },
    { label: "Production Batches", value: batches.length },
    { label: "Finished Goods Lots", value: finishedGoods.length },
    { label: "Dispatches", value: dispatches.length },
    { label: "Expiry Alerts", value: inventory.expiry_alerts.length }
  ];

  return (
    <main className="dashboard-page">
      <header className="dashboard-topbar">
        <div>
          <p className="dashboard-kicker">Meridian Dashboard</p>
          <h1>Lot-level operations, traceability, and compliance in one view</h1>
        </div>

        <button className="dashboard-signout" type="button" onClick={onSignOut}>
          Sign out
        </button>
      </header>

      <section className="dashboard-stats">
        {statCards.map((card) => (
          <article key={card.label} className="dashboard-stat">
            <span>{card.label}</span>
            <strong>{card.value}</strong>
          </article>
        ))}
      </section>

      <section className="dashboard-grid">
        {/* Traceability & Intake Section */}
        <div style={{ gridColumn: '1 / -1', marginBottom: '1rem', display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          <TraceabilityDashboard />
          <NewGRN suppliers={suppliers} />
        </div>

        <Panel
          title="Traceability Backbone"
          subtitle="Core production records available in the current Meridian workspace."
        >
          <DataTable
            columns={[
              { key: "lot_code", label: "Raw Lot" },
              { key: "ingredient_name", label: "Ingredient" },
              { key: "received_at", label: "Received", render: (row) => formatDate(row.received_at) },
              { key: "storage_location", label: "Storage" }
            ]}
            rows={lots.slice(0, 5)}
            emptyMessage="No raw material lots available yet."
          />
        </Panel>

        <Panel
          title="Quality and Shelf-Life Signals"
          subtitle="Expiry, FEFO, and supplier quality metrics surfaced for action."
        >
          <div className="dashboard-signal-list">
            <div className="dashboard-signal">
              <span>Expiry alerts</span>
              <strong>{inventory.expiry_alerts.length}</strong>
            </div>
            <div className="dashboard-signal">
              <span>FEFO recommendations</span>
              <strong>{inventory.fefo_recommendations.length}</strong>
            </div>
            <div className="dashboard-signal">
              <span>Supplier quality records</span>
              <strong>{analytics.supplier_quality_scores.length}</strong>
            </div>
          </div>
        </Panel>

        <Panel
          title="Finished Goods and Dispatch"
          subtitle="Latest finished lots and downstream movement."
        >
          <DataTable
            columns={[
              { key: "lot_code", label: "FG Lot" },
              { key: "product_name", label: "Product" },
              { key: "quantity_available", label: "Available" },
              { key: "unit", label: "Unit" }
            ]}
            rows={finishedGoods.slice(0, 5)}
            emptyMessage="No finished goods lots available yet."
          />
        </Panel>

        <Panel
          title="Recent Dispatches"
          subtitle="Track outbound lot movement and customer delivery activity."
        >
          <DataTable
            columns={[
              { key: "invoice_number", label: "Invoice" },
              { key: "dispatch_date", label: "Date", render: (row) => formatDate(row.dispatch_date) },
              { key: "quantity_shipped", label: "Quantity" },
              { key: "transporter_details", label: "Transporter" }
            ]}
            rows={dispatches.slice(0, 5)}
            emptyMessage="No dispatches recorded yet."
          />
        </Panel>

        <Panel
          title="Batch Yield and Output"
          subtitle="Production linkage and yield visibility across recent runs."
        >
          <DataTable
            columns={[
              { key: "batch_name", label: "Batch" },
              { key: "product_name", label: "Product" },
              { key: "production_date", label: "Date", render: (row) => formatDate(row.production_date) },
              { key: "quantity_produced", label: "Produced" }
            ]}
            rows={batches.slice(0, 5)}
            emptyMessage="No production batches available yet."
          />
        </Panel>

        <Panel
          title="Suppliers"
          subtitle="Supplier registry with traceability-linked upstream partners."
        >
          <DataTable
            columns={[
              { key: "name", label: "Supplier" },
              { key: "ingredient_types_supplied", label: "Ingredient Types" },
              { key: "fssai_license_number", label: "FSSAI License" }
            ]}
            rows={suppliers.slice(0, 5)}
            emptyMessage="No suppliers available yet."
          />
        </Panel>
      </section>
    </main>
  );
}

function BrandMark() {
  return (
    <div className="brand" aria-label="Hear home">
      <div className="brand__mark" aria-hidden="true">
        <span />
        <span />
      </div>
      <span className="brand__word">meridian</span>
    </div>
  );
}

function DotField() {
  return (
    <div className="dot-field" aria-hidden="true">
      {Array.from({ length: 180 }).map((_, index) => (
        <span key={index} className="dot-field__dot" />
      ))}
    </div>
  );
}

export default function App() {
  const [showSignin, setShowSignin] = useState(false);
  const [authLoading, setAuthLoading] = useState(false);
  const [token, setToken] = useState("");
  const [authStatus, setAuthStatus] = useState("");
  const [dashboardData, setDashboardData] = useState(null);
  const [authForm, setAuthForm] = useState({
    email: "admin@meridian.local",
    password: "admin123"
  });
  const signInRef = useRef(null);

  function scrollToSection(sectionId) {
    const element = document.getElementById(sectionId);
    if (typeof element?.scrollIntoView === "function") {
      element.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function openSignIn() {
    setShowSignin(true);
    window.requestAnimationFrame(() => {
      if (typeof signInRef.current?.scrollIntoView === "function") {
        signInRef.current.scrollIntoView({ behavior: "smooth", block: "center" });
      }
      signInRef.current?.querySelector("input")?.focus();
    });
  }

  async function handleLogin(event) {
    event.preventDefault();
    setAuthLoading(true);
    setAuthStatus("");

    try {
      const data = await login(authForm.email, authForm.password);
      setToken(data.access_token);

      const [suppliers, lots, batches, finishedGoods, dispatches, inventory, analytics] =
        await Promise.all([
          fetchJson("/suppliers", data.access_token),
          fetchJson("/raw-material-lots", data.access_token),
          fetchJson("/production-batches", data.access_token),
          fetchJson("/finished-goods-lots", data.access_token),
          fetchJson("/dispatches", data.access_token),
          fetchJson("/inventory/overview", data.access_token),
          fetchJson("/analytics/dashboard", data.access_token)
        ]);

      setDashboardData({
        suppliers,
        lots,
        batches,
        finishedGoods,
        dispatches,
        inventory,
        analytics
      });

      setAuthStatus("Signed in successfully. Redirecting to the Meridian dashboard.");
    } catch (error) {
      setAuthStatus(error.message || "Sign in failed.");
    } finally {
      setAuthLoading(false);
    }
  }

  function handleSignOut() {
    setToken("");
    setDashboardData(null);
    setShowSignin(false);
    setAuthStatus("");
    scrollToSection("top");
  }

  if (token && dashboardData) {
    return (
      <Router>
        <Routes>
          <Route element={<Layout onSignOut={handleSignOut} />}>
            <Route path="/" element={<DashboardHome dashboardData={dashboardData} />} />
            <Route path="/traceability" element={<TraceabilityDashboard />} />
            <Route path="/intake" element={
                 <div className="max-w-[70rem] mx-auto p-6 md:p-10 mt-8">
                    <h2 className="text-3xl font-semibold mb-8 text-white tracking-tight">Material Intake Workflow</h2>
                    <NewGRN suppliers={dashboardData.suppliers} />
                 </div>
            } />
            <Route path="/suppliers" element={
                 <div className="p-6 md:p-10 max-w-7xl mx-auto">
                    <h2 className="text-3xl font-bold tracking-tight mb-2 text-white">Suppliers Registry</h2>
                    <p className="text-[rgba(242,237,226,0.6)] mb-8">Manage active suppliers and regulatory compliance records.</p>
                    <DataTable
                        columns={[
                          { key: "name", label: "Supplier" },
                          { key: "ingredient_types_supplied", label: "Ingredient Types" },
                          { key: "fssai_license_number", label: "FSSAI License" }
                        ]}
                        rows={dashboardData.suppliers}
                        emptyMessage="No suppliers available yet."
                    />
                 </div>
            } />
            <Route path="/inventory" element={
                 <div className="p-6 md:p-10 max-w-7xl mx-auto">
                    <h2 className="text-3xl font-bold tracking-tight mb-2 text-white">FEFO Inventory</h2>
                    <p className="text-[rgba(242,237,226,0.6)] mb-8">First-Expire-First-Out stock rotation and risk signals.</p>
                    <DataTable
                        columns={[
                          { key: "lot_code", label: "Raw Lot" },
                          { key: "ingredient_name", label: "Ingredient" },
                          { key: "received_at", label: "Received", render: (row) => formatDate(row.received_at) },
                          { key: "storage_location", label: "Storage" }
                        ]}
                        rows={dashboardData.lots}
                        emptyMessage="No raw material lots available yet."
                    />
                 </div>
            } />
            <Route path="/production" element={
                 <div className="p-6 md:p-10 max-w-7xl mx-auto">
                    <h2 className="text-3xl font-bold tracking-tight mb-2 text-white">Production Floor</h2>
                    <p className="text-[rgba(242,237,226,0.6)] mb-8">Execute batch runs and consume raw material lots.</p>
                    <DataTable
                        columns={[
                          { key: "batch_name", label: "Batch" },
                          { key: "product_name", label: "Product" },
                          { key: "production_date", label: "Date", render: (row) => formatDate(row.production_date) },
                          { key: "quantity_produced", label: "Produced" }
                        ]}
                        rows={dashboardData.batches}
                        emptyMessage="No production batches available yet."
                    />
                 </div>
            } />
            <Route path="/dispatch" element={
                 <div className="p-6 md:p-10 max-w-7xl mx-auto">
                    <h2 className="text-3xl font-bold tracking-tight mb-2 text-white">Dispatch & Shipping</h2>
                    <p className="text-[rgba(242,237,226,0.6)] mb-8">Record outbound transactions linking Finished Goods to clients.</p>
                    <DataTable
                        columns={[
                          { key: "invoice_number", label: "Invoice" },
                          { key: "dispatch_date", label: "Date", render: (row) => formatDate(row.dispatch_date) },
                          { key: "quantity_shipped", label: "Quantity" },
                          { key: "transporter_details", label: "Transporter" }
                        ]}
                        rows={dashboardData.dispatches}
                        emptyMessage="No dispatches recorded yet."
                    />
                 </div>
            } />
            <Route path="/forecast" element={
                 <div className="p-6 md:p-10 max-w-7xl mx-auto">
                    <h2 className="text-3xl font-bold tracking-tight mb-2 text-white">Demand Forecasting</h2>
                    <p className="text-[rgba(242,237,226,0.6)] mb-8">Machine Learning projections for inventory planning.</p>
                    <div className="bg-white/5 border border-white/10 p-12 rounded-xl flex items-center justify-center">
                        <p className="text-white/60 text-lg">⚠️ Insufficient baseline data to render 90-day forecast. Execute ML Engine Script 6.</p>
                    </div>
                 </div>
            } />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </Router>
    );
  }

  return (
    <main className="page-shell">
      <section className="hero" id="top">
        <header className="topbar">
          <BrandMark />

          <div className="topbar__pill topbar__pill--nav">
            {navigation.map((item) => (
              <a
                key={item.label}
                href={`#${item.target}`}
                onClick={(event) => {
                  event.preventDefault();
                  scrollToSection(item.target);
                }}
              >
                {item.label}
              </a>
            ))}
          </div>

          <div className="topbar__pill topbar__pill--actions">
            <button className="button button--ghost" type="button" onClick={openSignIn}>
              Sign in
            </button>
            <button
              className="button button--primary"
              type="button"
              onClick={() => scrollToSection("access")}
            >
              Contact Us
            </button>
          </div>
        </header>

        <div className="hero__inner">
          <p className="eyebrow">Total visibility across every ingredient, batch, and delivery.</p>
          <h1>Know What Went In. Know Where It Went.</h1>
          <p className="hero__copy">
            Meridian helps small pickle and packaged food manufacturers track ingredient
            lots, production batches, finished goods, dispatches, quality checks, and
            compliance records in one practical system.
          </p>
          <div className="hero__actions">
            <button
              className="button button--primary hero__cta"
              type="button"
              onClick={() => scrollToSection("workflows")}
            >
            Explore Meridian
            </button>
            <button
              className="button button--ghost hero__cta hero__cta--ghost"
              type="button"
              onClick={openSignIn}
            >
              Open Demo Access
            </button>
          </div>

          <div
            ref={signInRef}
            className={`signin-panel${showSignin ? " is-visible" : ""}`}
            id="access"
          >
            <div className="signin-panel__copy">
              <p className="eyebrow">Demo Workspace Access</p>
              <h2>Sign in without leaving the landing page</h2>
              <p>
                Use the seeded Meridian demo credentials to open a live preview of
                suppliers, lots, batches, dispatches, and expiry signals.
              </p>
            </div>

            <form className="signin-form" onSubmit={handleLogin}>
              <label>
                <span>Email</span>
                <input
                  type="email"
                  value={authForm.email}
                  onChange={(event) =>
                    setAuthForm((current) => ({
                      ...current,
                      email: event.target.value
                    }))
                  }
                />
              </label>

              <label>
                <span>Password</span>
                <input
                  type="password"
                  value={authForm.password}
                  onChange={(event) =>
                    setAuthForm((current) => ({
                      ...current,
                      password: event.target.value
                    }))
                  }
                />
              </label>

              <button className="button button--primary signin-form__submit" type="submit">
                {authLoading ? "Signing in..." : "Sign in to Meridian"}
              </button>

              <p className={`signin-form__status${token ? " is-success" : ""}`}>
                {authStatus || "Default demo credentials are already filled in."}
              </p>
            </form>
          </div>
        </div>
      </section>

      <section className="signal-section" id="workflows">
        <div className="logo-strip" aria-label="Key Meridian capabilities">
          {logos.map((logo, index) => (
            <span key={`${logo}-${index}`}>{logo}</span>
          ))}
        </div>

        <div className="section-divider" />

        <DotField />

        <div className="statement">
          <h2>
            <span>Beyond Registers.</span>
            <span className="statement__accent" aria-hidden="true" />
            <span>Into Readiness.</span>
          </h2>
        </div>
      </section>

      <section className="roles-section" id="platform">
        <div className="section-heading">
          <p className="eyebrow eyebrow--dark">Built Around the Factory Workflow</p>
          <h2>For the teams running production lot by lot</h2>
          <p>
            Meridian follows the way smaller manufacturers already work, then makes
            traceability, compliance, and stock control easier to run every day.
          </p>
        </div>

        <div className="role-grid">
          {roleCards.map((card) => (
            <article
              key={card.title}
              className={`role-card role-card--${card.tone}`}
            >
              <h3>{card.title}</h3>
              <p>{card.copy}</p>
              <div className="role-card__orbit" aria-hidden="true" />
            </article>
          ))}
        </div>
      </section>

      <section className="architecture-section">
        <div className="architecture-copy">
          <p className="eyebrow">The Meridian Backbone</p>
          <h2>Built for Audits, Recalls, and Daily Operations.</h2>

          <div className="architecture-copy__list">
            {featureBullets.map((item) => (
              <p key={item}>{item}</p>
            ))}
          </div>
        </div>

        <article className="feature-card">
          <div className="feature-card__dots" aria-hidden="true">
            <span className="is-accent" />
            <span />
            <span />
            <span />
          </div>
          <h3>Trace a lot fast, act with confidence</h3>
          <p>
            Move from supplier to raw material, batch, finished goods, and dispatch
            history without piecing together spreadsheets during a quality incident.
          </p>
        </article>
      </section>

    </main>
  );
}
