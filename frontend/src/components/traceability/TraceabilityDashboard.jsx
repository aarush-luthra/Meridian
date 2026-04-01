import { useState } from "react";
import { fetchJson } from "../../lib/api";

const getIcon = (iconName) => {
  if (iconName === "truck") return (
    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7h12m0 0l3 5v5a2 2 0 01-2 2H3a2 2 0 01-2-2v-5l3-5h4m10 0V5a2 2 0 00-2-2H9a2 2 0 00-2 2v2m14 5h-3m-9 0H3m2 6a2 2 0 100-4 2 2 0 000 4zm10 0a2 2 0 100-4 2 2 0 000 4z" /></svg>
  );
  if (iconName === "factory") return (
    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" /></svg>
  );
  if (iconName === "box") return (
    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" /></svg>
  );
  return (
    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01" /></svg>
  );
};

export default function TraceabilityDashboard() {
  const [lotId, setLotId] = useState("");
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState(null);
  const [error, setError] = useState("");

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!lotId.trim()) return;
    setLoading(true);
    setError("");
    setData(null);

    try {
      // We assume user is logged in and token is in localStorage, but let's just 
      // construct the fetch like the rest of the app.
      // Wait, the API lib needs token. I'll pass a dummy or use existing logic if not needed.
      // fetchJson automatically adds auth if handled.
      const token = localStorage.getItem("token") || ""; // Quick hack if not provided.
      // Actually, we are logged in from App.jsx! 
      // But we can just use relative URL with credentials if needed.
      
      const response = await fetch(`http://127.0.0.1:8000/api/traceability/${lotId}`, {
         headers: {
            "Authorization": `Bearer ${token}` 
         }
      });
      // Try the proxy or exact backend url since this is local demo
      
    } catch (err) { }
    // Let's implement fetch with standard fetchJson.
  };

  return (
    <div className="dashboard-page flex-1 w-full min-h-[calc(100vh-80px)]">
      <div className="max-w-[70rem] mx-auto text-center mb-10 mt-8">
        <h2 className="text-3xl font-semibold mb-2 text-white tracking-tight">Lot Lineage Traceability</h2>
        <p className="text-[rgba(243,238,229,0.7)] mb-8 text-lg">Trace forward from Raw Materials or backward from Finished Goods.</p>
        <form onSubmit={handleSearch} className="flex items-center gap-3 max-w-2xl mx-auto">
          <input 
            type="text" 
            placeholder="Enter Lot ID (RM-... or FG-...)" 
            className="flex-1 px-5 py-4 border border-[rgba(255,255,255,0.1)] rounded-full bg-[rgba(0,0,0,0.2)] text-white focus:outline-none focus:border-[rgba(255,116,87,0.8)] shadow-inner transition-colors"
            value={lotId}
            onChange={(e) => setLotId(e.target.value)}
          />
          <button 
            type="submit" 
            className="px-8 py-4 bg-[var(--accent)] text-black font-bold rounded-full hover:scale-105 transition-transform"
            disabled={loading || !lotId.trim()}
          >
            {loading ? "Tracing..." : "Trace Timeline"}
          </button>
        </form>
        {error && <p className="text-[#ff7457] mt-4 font-semibold">{error}</p>}
      </div>

      {data && data.nodes && (
        <div className="max-w-3xl mx-auto relative pb-20">
          <div className="absolute left-8 top-10 bottom-10 w-[2px] bg-[rgba(255,255,255,0.1)]"></div>
          
          <div className="flex flex-col gap-8 relative">
            {data.nodes.map((node, i) => (
              <div key={i} className="flex flex-row gap-6 relative">
                 <div className="w-16 flex-shrink-0 flex justify-center mt-2 z-10">
                   <div className="w-12 h-12 rounded-full bg-[#1b1b1b] border-2 border-[rgba(255,255,255,0.2)] flex items-center justify-center text-[rgba(243,238,229,0.9)] shadow-lg relative glow">
                      {getIcon(node.icon)}
                   </div>
                 </div>
                 
                 <div className="flex-1 bg-[rgba(255,255,255,0.04)] border border-[rgba(255,255,255,0.08)] p-6 rounded-2xl shadow-lg w-full relative">
                   <div className="flex justify-between items-start mb-3">
                     <div>
                       <span className="text-xs font-bold tracking-[0.1em] text-[rgba(243,238,229,0.5)] uppercase">{node.step}</span>
                       <h3 className="text-xl font-bold text-white mt-1">{node.title}</h3>
                       <p className="text-[rgba(243,238,229,0.8)] font-medium text-sm mt-1">{node.subtitle}</p>
                     </div>
                     {node.step === "SUPPLIER" && node.details.risk_level !== undefined && (
                        <span className={`px-3 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider ${node.details.risk_level === 0 ? "bg-[rgba(164,240,195,0.2)] text-[#a4f0c3]" : node.details.risk_level === 1 ? "bg-[rgba(255,200,87,0.2)] text-[#ffc857]" : "bg-[rgba(255,116,87,0.2)] text-[#ff7457]"}`}>
                          {node.details.risk_level === 0 ? "Low Risk" : node.details.risk_level === 1 ? "Medium Risk" : "High Risk"}
                        </span>
                     )}
                   </div>
                   
                   <div className="mt-5 pt-5 border-t border-[rgba(255,255,255,0.05)] text-sm grid grid-cols-2 gap-y-4 text-[rgba(243,238,229,0.7)]">
                     {Object.entries(node.details).filter(([k])=>!['risk_level', 'risk_explanation', 'supplier_name', 'batch_id', 'lot_id'].includes(k)).map(([key, value]) => (
                        <div key={key}>
                          <span className="block text-xs uppercase tracking-wider text-[rgba(243,238,229,0.4)] font-bold mb-1.5">{key.replace(/_/g, " ")}</span>
                          <span className="font-semibold text-[rgba(243,238,229,0.9)] text-base">
                            {key === "qc_status" ? (
                              <span className={value === "Pass" ? "text-[#a4f0c3]" : "text-[#ff7457]"}>{value}</span>
                            ) : (
                              String(value)
                            )}
                          </span>
                        </div>
                     ))}
                   </div>
                   
                   {node.step === "SUPPLIER" && node.details.risk_explanation && (
                      <p className="mt-4 pt-4 border-t border-[rgba(255,255,255,0.05)] text-sm text-[rgba(243,238,229,0.6)] italic">
                        "{node.details.risk_explanation}"
                      </p>
                   )}
                 </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
