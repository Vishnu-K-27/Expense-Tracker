import { Pencil, Trash2 } from "lucide-react";
import { formatCurrency, formatDate } from "../../utils/formatters";
import EmptyState from "../common/EmptyState";
import { Receipt } from "lucide-react";

export default function ExpenseTable({ expenses, onEdit, onDelete }) {
  if (expenses.length === 0) {
    return (
      <EmptyState
        icon={Receipt}
        title="No expenses found"
        description="Try adjusting your filters, or add your first expense."
      />
    );
  }

  return (
    <div className="overflow-x-auto rounded-xl border border-gray-200 bg-white">
      <table className="w-full text-left text-sm">
        <thead className="border-b border-gray-100 bg-gray-50 text-xs uppercase text-gray-500">
          <tr>
            <th className="px-4 py-3">Description</th>
            <th className="px-4 py-3">Category</th>
            <th className="px-4 py-3">Date</th>
            <th className="px-4 py-3 text-right">Amount</th>
            <th className="px-4 py-3" />
          </tr>
        </thead>
        <tbody className="divide-y divide-gray-100">
          {expenses.map((expense) => (
            <tr key={expense.id} className="hover:bg-gray-50">
              <td className="px-4 py-3 font-medium text-gray-900">{expense.description}</td>
              <td className="px-4 py-3 text-gray-600">{expense.category}</td>
              <td className="px-4 py-3 text-gray-600">{formatDate(expense.date)}</td>
              <td className="px-4 py-3 text-right font-medium text-gray-900">
                {formatCurrency(expense.amount)}
              </td>
              <td className="px-4 py-3">
                <div className="flex justify-end gap-1">
                  <button
                    onClick={() => onEdit(expense)}
                    className="rounded-lg p-1.5 text-gray-400 hover:bg-gray-100 hover:text-brand-600"
                    aria-label="Edit expense"
                  >
                    <Pencil className="h-4 w-4" />
                  </button>
                  <button
                    onClick={() => onDelete(expense)}
                    className="rounded-lg p-1.5 text-gray-400 hover:bg-gray-100 hover:text-red-600"
                    aria-label="Delete expense"
                  >
                    <Trash2 className="h-4 w-4" />
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
