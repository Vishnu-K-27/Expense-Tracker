import { useEffect, useState } from "react";
import { Download } from "lucide-react";
import Button from "../common/Button";
import { getCategories } from "../../services/expenseService";
import { MONTH_NAMES } from "../../utils/formatters";

// Filters are lifted up to the Expenses page, which owns the
// actual GET /expenses/?... call — this component just reports changes.
export default function ExpenseFilters({ filters, onChange, onExport }) {
  const [categories, setCategories] = useState([]);

  useEffect(() => {
    getCategories().then(({ categories }) => setCategories(categories));
  }, []);

  const update = (field) => (e) => onChange({ ...filters, [field]: e.target.value });

  return (
    <div className="flex flex-wrap items-end gap-3 rounded-xl border border-gray-200 bg-white p-4">
      <div>
        <label className="mb-1 block text-xs font-medium text-gray-500">Category</label>
        <select
          value={filters.category || ""}
          onChange={update("category")}
          className="rounded-lg border border-gray-300 px-3 py-1.5 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500"
        >
          <option value="">All</option>
          {categories.map((c) => (
            <option key={c.value} value={c.value}>
              {c.label}
            </option>
          ))}
        </select>
      </div>

      <div>
        <label className="mb-1 block text-xs font-medium text-gray-500">Month</label>
        <select
          value={filters.month || ""}
          onChange={update("month")}
          className="rounded-lg border border-gray-300 px-3 py-1.5 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500"
        >
          <option value="">All</option>
          {MONTH_NAMES.map((name, idx) => (
            <option key={name} value={idx + 1}>
              {name}
            </option>
          ))}
        </select>
      </div>

      <div>
        <label className="mb-1 block text-xs font-medium text-gray-500">Year</label>
        <input
          type="number"
          placeholder="2026"
          value={filters.year || ""}
          onChange={update("year")}
          className="w-24 rounded-lg border border-gray-300 px-3 py-1.5 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500"
        />
      </div>

      <Button variant="secondary" onClick={onExport} className="ml-auto">
        <Download className="h-4 w-4" />
        Export CSV
      </Button>
    </div>
  );
}
