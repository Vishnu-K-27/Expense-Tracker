import { Pencil, Trash2 } from "lucide-react";
import { formatCurrency, MONTH_NAMES } from "../../utils/formatters";

export default function BudgetCard({ budget, onEdit, onDelete }) {
  return (
    <div className="flex items-center justify-between rounded-xl border border-gray-200 bg-white p-4">
      <div>
        <p className="text-sm font-medium text-gray-900">
          {MONTH_NAMES[budget.month - 1]} {budget.year}
        </p>
        <p className="text-lg font-semibold text-gray-900">{formatCurrency(budget.amount)}</p>
      </div>
      <div className="flex gap-1">
        <button
          onClick={() => onEdit(budget)}
          className="rounded-lg p-1.5 text-gray-400 hover:bg-gray-100 hover:text-brand-600"
          aria-label="Edit budget"
        >
          <Pencil className="h-4 w-4" />
        </button>
        <button
          onClick={() => onDelete(budget)}
          className="rounded-lg p-1.5 text-gray-400 hover:bg-gray-100 hover:text-red-600"
          aria-label="Delete budget"
        >
          <Trash2 className="h-4 w-4" />
        </button>
      </div>
    </div>
  );
}
