export default function DataTable({ columns, rows, emptyMessage = "No records found." }) {
  if (!rows.length) {
    return (
      <div className="rounded-xl border border-dashed border-white/20 p-8 text-center text-sm text-[rgba(242,237,226,0.6)] bg-white/5">
        {emptyMessage}
      </div>
    );
  }

  return (
    <div className="overflow-x-auto rounded-xl border border-white/10 bg-[#1a1a1a] shadow-lg" style={{ fontFamily: '"Manrope", sans-serif' }}>
      <table className="min-w-full text-left text-sm text-[rgba(242,237,226,0.9)]">
        <thead className="bg-white/5 border-b border-white/10">
          <tr>
            {columns.map((column) => (
              <th key={column.key} className="px-6 py-4 font-semibold text-[rgba(242,237,226,0.5)] uppercase tracking-wider text-xs">
                {column.label}
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-white/5">
          {rows.map((row, index) => (
            <tr key={row.id || index} className="hover:bg-white/5 transition-colors duration-200">
              {columns.map((column) => (
                <td key={column.key} className="px-6 py-4">
                  {column.render ? column.render(row) : row[column.key]}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
