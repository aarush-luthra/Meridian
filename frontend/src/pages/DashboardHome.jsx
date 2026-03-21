import React from 'react';
import { Link } from 'react-router-dom';

export default function DashboardHome({ dashboardData }) {
  return (
    <div className="p-6 md:p-10 max-w-7xl mx-auto text-white" style={{ fontFamily: '"Manrope", sans-serif' }}>
      
      {/* Step 1: Header and Quick Actions */}
      <div className="mb-10">
        <h1 className="text-3xl font-bold tracking-tight mb-6">Factory Overview</h1>
        
        <div className="flex flex-wrap gap-4">
          <Link to="/intake" className="bg-[#ff7457] text-[#151515] font-bold px-6 py-3 rounded-full hover:bg-orange-600 transition-colors shadow-sm">
            Log Material Intake
          </Link>
          <Link to="/production" className="bg-white/5 border border-white/10 text-[rgba(242,237,226,0.9)] font-semibold px-6 py-3 rounded-full hover:bg-white/10 transition-colors shadow-sm">
            Start Production Batch
          </Link>
          <Link to="/dispatch" className="bg-white/5 border border-white/10 text-[rgba(242,237,226,0.9)] font-semibold px-6 py-3 rounded-full hover:bg-white/10 transition-colors shadow-sm">
            Dispatch Goods
          </Link>
        </div>
      </div>

      {/* Step 2: Priority Action Items */}
      <div className="mb-12">
        <h2 className="text-xl font-semibold mb-4 text-[rgba(242,237,226,0.9)]">Priority Action Items</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          
          {/* Amber Alert */}
          <div className="bg-[#1a1a1a] border border-white/10 p-5 rounded-xl shadow-sm">
            <h3 className="font-bold text-amber-500 mb-2">Inventory Alert</h3>
            <p className="text-[rgba(242,237,226,0.7)] text-sm leading-relaxed">
              400kg of Organic Sugar (Lot RM-2024-08) expires in 12 days. Prioritize for upcoming batches.
            </p>
          </div>
          
          {/* Blue Alert */}
          <div className="bg-[#1a1a1a] border border-white/10 p-5 rounded-xl shadow-sm">
            <h3 className="font-bold text-blue-400 mb-2">Production Plan</h3>
            <p className="text-[rgba(242,237,226,0.7)] text-sm leading-relaxed">
              Demand spike detected for SKU_002. Suggested production target for this week: 850 units.
            </p>
          </div>
          
          {/* Red Alert */}
          <div className="bg-[#1a1a1a] border border-white/10 p-5 rounded-xl shadow-sm">
            <h3 className="font-bold text-red-500 mb-2">Supplier Warning</h3>
            <p className="text-[rgba(242,237,226,0.7)] text-sm leading-relaxed">
              Pending delivery from Fornec_4 has a high historical risk of delay. Verify inventory buffer for Cocoa.
            </p>
          </div>
          
        </div>
      </div>

      {/* Step 3: Operational Tracking Tables */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        
        {/* Table 1: Recent Intakes */}
        <div className="bg-[#1a1a1a] border border-white/10 rounded-xl overflow-hidden shadow-lg">
          <div className="flex justify-between items-center p-5 border-b border-white/10 bg-white/5">
            <h3 className="font-semibold text-[rgba(242,237,226,0.9)]">Recent Intakes</h3>
            <Link to="/intake" className="text-sm font-semibold text-[#ff7457] hover:text-orange-400 transition-colors">View All</Link>
          </div>
          <div className="overflow-x-auto">
            <table className="min-w-full text-left text-sm text-[rgba(242,237,226,0.9)]">
              <thead className="bg-[#141414] border-b border-white/10 text-[rgba(242,237,226,0.5)] uppercase tracking-wider text-xs">
                <tr>
                  <th className="px-5 py-3 font-semibold">Date</th>
                  <th className="px-5 py-3 font-semibold">Supplier</th>
                  <th className="px-5 py-3 font-semibold">Material</th>
                  <th className="px-5 py-3 font-semibold text-right">Qty</th>
                  <th className="px-5 py-3 font-semibold">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {[
                  { date: "Oct 24", supplier: "Fornec_3", material: "Cacau", qty: "1,200 kg", status: "QC Passed", color: "text-emerald-400" },
                  { date: "Oct 23", supplier: "Alphonso Agro", material: "Mango Pulp", qty: "500 kg", status: "Pending", color: "text-amber-400" },
                  { date: "Oct 22", supplier: "Fornec_8", material: "Açúcar", qty: "2,000 kg", status: "QC Passed", color: "text-emerald-400" },
                  { date: "Oct 21", supplier: "Fornec_1", material: "Aditivo", qty: "50 kg", status: "Rejected", color: "text-red-400" }
                ].map((row, i) => (
                  <tr key={i} className="hover:bg-white/5 transition-colors duration-150">
                    <td className="px-5 py-4 whitespace-nowrap">{row.date}</td>
                    <td className="px-5 py-4 whitespace-nowrap font-medium">{row.supplier}</td>
                    <td className="px-5 py-4 whitespace-nowrap">{row.material}</td>
                    <td className="px-5 py-4 whitespace-nowrap text-right">{row.qty}</td>
                    <td className={`px-5 py-4 whitespace-nowrap font-medium ${row.color}`}>{row.status}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Table 2: Active Production */}
        <div className="bg-[#1a1a1a] border border-white/10 rounded-xl overflow-hidden shadow-lg">
          <div className="flex justify-between items-center p-5 border-b border-white/10 bg-white/5">
            <h3 className="font-semibold text-[rgba(242,237,226,0.9)]">Active Production</h3>
            <Link to="/production" className="text-sm font-semibold text-[#ff7457] hover:text-orange-400 transition-colors">View All</Link>
          </div>
          <div className="overflow-x-auto">
            <table className="min-w-full text-left text-sm text-[rgba(242,237,226,0.9)]">
              <thead className="bg-[#141414] border-b border-white/10 text-[rgba(242,237,226,0.5)] uppercase tracking-wider text-xs">
                <tr>
                  <th className="px-5 py-3 font-semibold">Batch ID</th>
                  <th className="px-5 py-3 font-semibold">Product</th>
                  <th className="px-5 py-3 font-semibold text-right">Planned Qty</th>
                  <th className="px-5 py-3 font-semibold text-right">Est. Yield %</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {[
                  { id: "BCH-1024", product: "Mango Pickle 500g", qty: "800 jars", yield: "98.5%" },
                  { id: "BCH-1025", product: "Chocolate Spread", qty: "1,200 jars", yield: "96.2%" },
                  { id: "BCH-1026", product: "Spicy Mix", qty: "450 bags", yield: "99.1%" },
                  { id: "BCH-1027", product: "Cocoa Powder", qty: "600 boxes", yield: "94.0%" }
                ].map((row, i) => (
                  <tr key={i} className="hover:bg-white/5 transition-colors duration-150">
                    <td className="px-5 py-4 whitespace-nowrap font-medium text-[rgba(242,237,226,0.7)]">{row.id}</td>
                    <td className="px-5 py-4 whitespace-nowrap">{row.product}</td>
                    <td className="px-5 py-4 whitespace-nowrap text-right">{row.qty}</td>
                    <td className="px-5 py-4 whitespace-nowrap text-right text-[rgba(242,237,226,0.6)]">{row.yield}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

      </div>
    </div>
  );
}
