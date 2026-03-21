import React, { useState } from 'react';

export default function NewGRN({ suppliers = [] }) {
  const [selectedSupplier, setSelectedSupplier] = useState('');
  const [productType, setProductType] = useState('');
  const [quantity, setQuantity] = useState('');
  
  const [loading, setLoading] = useState(false);
  const [riskDetected, setRiskDetected] = useState(null);
  const [message, setMessage] = useState("");
  const [acknowledged, setAcknowledged] = useState(false);

  const evaluateAndSubmit = async (e) => {
    e.preventDefault();
    
    // If warning was triggered and acknowledged, handle final save
    if (riskDetected === true) {
       if (!acknowledged) return;
       console.log("Saving high risk intake to DB");
       setRiskDetected(null);
       setAcknowledged(false);
       alert("Intake Logged Successfully (High Risk Acknowledged)!");
       return;
    }
    
    // Otherwise, evaluate risk
    setLoading(true);
    setRiskDetected(null);
    setAcknowledged(false);
    
    try {
      const supplierObj = suppliers.find(s => String(s.id) === String(selectedSupplier));
      const supplierName = supplierObj ? supplierObj.name : "Fornecedor Padrao";
      
      const response = await fetch(`http://127.0.0.1:8000/api/v1/intake/evaluate-risk`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
           nome_fornecedor: supplierName,
           tipo_produto: productType,
           pais: "Brasil",
           quantidade: Number(quantity),
           valor_compra: Number(quantity) * 25.5,
           prazo_medio_dias: 14
        })
      });
      
      const data = await response.json();
      setRiskDetected(data.risk_detected);
      setMessage(data.message);
      
      if (!data.risk_detected) {
         console.log("Low risk, saving intake to DB automatically...");
         setTimeout(() => alert(data.message), 300);
      }
    } catch (err) {
      console.error("Evaluation failed", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-8 bg-[#1a1a1a] rounded-xl shadow-md border border-white/10 text-white">
      <h2 className="text-xl font-semibold mb-6">Raw Material Intake</h2>
      
      <form onSubmit={evaluateAndSubmit} className="space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div>
            <label className="block text-sm font-medium mb-2 text-white/70">Select Supplier</label>
            <select 
              value={selectedSupplier}
              onChange={(e) => setSelectedSupplier(e.target.value)}
              className="block w-full rounded-md border-white/20 p-3 bg-white/5 focus:border-[#ff7457] focus:ring-[#ff7457] text-white"
              required
            >
              <option value="" className="text-black">Choose a supplier...</option>
              {suppliers.map(s => (
                <option key={s.id} value={s.id} className="text-black">{s.name}</option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium mb-2 text-white/70">Product Type</label>
            <select 
              value={productType}
              onChange={(e) => setProductType(e.target.value)}
              className="block w-full rounded-md border-white/20 p-3 bg-white/5 focus:border-[#ff7457] focus:ring-[#ff7457] text-white"
              required
            >
              <option value="" className="text-black">Select product...</option>
              <option value="Cacau em Pó" className="text-black">Cacau em Pó</option>
              <option value="Manteiga de Cacau" className="text-black">Manteiga de Cacau</option>
              <option value="Açúcar Orgânico" className="text-black">Açúcar Orgânico</option>
              <option value="Leite em Pó" className="text-black">Leite em Pó</option>
              <option value="Embalagem" className="text-black">Embalagem</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium mb-2 text-white/70">Quantity (kg)</label>
            <input 
              type="number"
              value={quantity}
              onChange={(e) => setQuantity(e.target.value)}
              className="block w-full rounded-md border-white/20 shadow-sm p-3 bg-white/5 focus:border-[#ff7457] focus:ring-[#ff7457] text-white"
              placeholder="e.g. 500"
              required
            />
          </div>
        </div>
        
        {riskDetected === false && (
          <div className="flex items-center space-x-2 mt-4 transition-all">
             <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-[#a4f0c3]/20 text-[#a4f0c3] border border-[#a4f0c3]/30">
               ✓ {message}
             </span>
          </div>
        )}

        {riskDetected === true && (
          <div className="mt-4 p-4 rounded-md bg-red-900/40 border border-red-500/50 transition-all">
             <div className="flex items-start">
               <div className="flex-shrink-0">
                 <span className="text-red-400 text-xl">⚠️</span>
               </div>
               <div className="ml-3">
                 <h3 className="text-sm font-bold text-red-200">{message}</h3>
               </div>
             </div>
             
             <div className="mt-4 flex items-center">
               <input 
                 id="acknowledge" 
                 type="checkbox" 
                 checked={acknowledged}
                 onChange={(e) => setAcknowledged(e.target.checked)}
                 className="h-4 w-4 rounded border-white/30 bg-white/5 text-[#ff7457] focus:ring-[#ff7457]"
               />
               <label htmlFor="acknowledge" className="ml-2 block text-sm font-medium text-white/80">
                 I acknowledge the risk
               </label>
             </div>
          </div>
        )}
        
        <div className="pt-4">
            <button 
              type="submit" 
              disabled={loading || (!selectedSupplier || !productType || !quantity) || (riskDetected && !acknowledged)}
              className="w-full md:w-auto inline-flex justify-center flex-col items-center py-3 px-8 border border-transparent rounded-full shadow-sm text-sm font-medium text-black bg-white hover:bg-gray-200 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            >
              {loading ? "Evaluating AI Risk..." : riskDetected ? "Save Intake Log" : "Evaluate Risk & Submit"}
            </button>
        </div>
      </form>
    </div>
  );
}
