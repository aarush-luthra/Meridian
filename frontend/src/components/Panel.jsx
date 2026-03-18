export default function Panel({ title, subtitle, children, actions }) {
  return (
    <section className="rounded-3xl border border-white/15 bg-white/90 p-5 shadow-panel backdrop-blur">
      <div className="mb-4 flex items-start justify-between gap-4">
        <div>
          <h2 className="font-display text-xl text-ink">{title}</h2>
          {subtitle ? <p className="mt-1 text-sm text-slate-600">{subtitle}</p> : null}
        </div>
        {actions}
      </div>
      {children}
    </section>
  );
}
