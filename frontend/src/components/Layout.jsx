import React from 'react';
import { Outlet } from 'react-router-dom';
import Navbar from './Navbar';

export default function Layout({ onSignOut }) {
  return (
    <div className="flex flex-col min-h-screen bg-[rgba(23,23,21,1)] font-sans text-[var(--text-main)] w-full">
      <Navbar onSignOut={onSignOut} />
      <main className="flex-1 w-full bg-transparent overflow-y-auto">
        <div className="w-full h-full max-w-[100vw] overflow-x-hidden">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
