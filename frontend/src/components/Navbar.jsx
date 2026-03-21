import React, { useState, useRef, useEffect } from 'react';
import { NavLink, Link, useLocation } from 'react-router-dom';
import { ChevronDown } from 'lucide-react';

function NavDropdown({ label, items, matchPaths }) {
  const [isOpen, setIsOpen] = useState(false);
  const dropdownRef = useRef(null);
  const location = useLocation();

  const isActive = matchPaths.includes(location.pathname);

  useEffect(() => {
    function handleClickOutside(event) {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
        setIsOpen(false);
      }
    }
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  return (
    <div className="relative" ref={dropdownRef}>
      <button 
        onClick={() => setIsOpen(!isOpen)}
        className={`flex items-center gap-1 px-4 py-1.5 text-sm tracking-wide rounded-full font-semibold transition ${isActive ? 'bg-[rgba(255,255,255,0.08)] text-white' : 'text-[rgba(242,237,226,0.7)] hover:text-white hover:bg-[rgba(255,255,255,0.05)]'}`}
      >
        {label}
        <ChevronDown size={14} className={`transition-transform duration-200 mt-[1px] ${isOpen ? 'rotate-180' : ''}`} />
      </button>

      {isOpen && (
        <div className="absolute top-full left-0 mt-2 w-48 bg-[#1f1f1d] border border-white/10 rounded-xl shadow-xl overflow-hidden z-50 py-1">
          {items.map((item, idx) => (
            <Link 
              key={idx} 
              to={item.path} 
              onClick={() => setIsOpen(false)}
              className="block px-4 py-2 text-sm text-[rgba(242,237,226,0.8)] hover:text-white hover:bg-[rgba(255,255,255,0.05)] transition-colors"
            >
              {item.label}
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}

export default function Navbar({ onSignOut }) {
  return (
    <header className="topbar bg-[rgba(29,29,27,0.96)] z-50 sticky top-0 w-full !py-2 !px-6 md:!px-10 border-b border-white/10 shadow-sm">
      <div className="brand" aria-label="Meridian home">
        <div className="brand__mark !w-6 !h-7" aria-hidden="true">
          <span />
          <span />
        </div>
        <span className="brand__word text-white !text-3xl !tracking-tight !leading-none mt-1">meridian</span>
      </div>

      <div className="topbar__pill topbar__pill--nav !p-1 flex items-center gap-1">
        <NavLink to="/" className={({isActive}) => `px-4 py-1.5 text-sm tracking-wide rounded-full font-semibold transition ${isActive ? 'bg-[rgba(255,255,255,0.08)] text-white' : 'text-[rgba(242,237,226,0.7)] hover:text-white hover:bg-[rgba(255,255,255,0.05)]'}`}>
          Home
        </NavLink>
        
        <NavDropdown 
          label="Inbound" 
          matchPaths={['/intake', '/suppliers']}
          items={[
            { label: "Suppliers Profile", path: "/suppliers" },
            { label: "Material Intake", path: "/intake" }
          ]} 
        />

        <NavDropdown 
          label="Floor" 
          matchPaths={['/inventory', '/production']}
          items={[
            { label: "FEFO Inventory", path: "/inventory" },
            { label: "Production Batches", path: "/production" }
          ]} 
        />
        
        <NavDropdown 
          label="Outbound" 
          matchPaths={['/dispatch', '/forecast']}
          items={[
            { label: "Dispatch Logs", path: "/dispatch" },
            { label: "Demand Forecast", path: "/forecast" }
          ]} 
        />
        
        <NavDropdown 
          label="Audit" 
          matchPaths={['/traceability']}
          items={[
            { label: "Traceability Engine", path: "/traceability" }
          ]} 
        />
      </div>

      <div className="flex items-center">
        <button 
          className="px-4 py-1.5 text-sm tracking-wide rounded-full font-bold transition text-[#ff7457] border border-[#ff7457]/40 hover:bg-[#ff7457]/10" 
          type="button" 
          onClick={onSignOut}
        >
          Sign Out
        </button>
      </div>
    </header>
  );
}
