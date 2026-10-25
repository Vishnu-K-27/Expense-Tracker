import { Link } from "react-router-dom";
import { formatCurrency, formatDate } from "../../utils/formatters";
import EmptyState from "../common/EmptyState";
import { Receipt } from "lucide-react";

export default function RecentExpenses({ expenses }) {
  if (!expenses || expenses.length === 0) {
    return (
      <EmptyState
        icon={Receipt}
        title="No expenses yet"
        description="Once you add expenses, the most recent ones will show up here."
      />
    );
  }

  return (
    <div className="overflow-hidden rounded-xl border border-gray-200 bg-white">
      <div className="flex items-center justify-between border-b border-gray-100 px-5 py-3">
        <h3 className="text-sm font-semibold text-gray-900">Recent expenses</h3>
        <Link to="/expenses" className="text-xs font-medium text-brand-600 hover:text-brand-700">
          View all
        </Link>
      </div>
      <ul className="divide-y divide-gray-100">
        {expenses.slice(0, 5).map((expense) => (
          <li key={expense.id} className="flex items-center justify-between px-5 py-3">
            <div>
              <p className="text-sm font-medium text-gray-900">{expense.description}</p>
              <p className="text-xs text-gray-500">
                {expense.category} · {formatDate(expense.date)}
              </p>
            </div>
            <p className="text-sm font-semibold text-gray-900">{formatCurrency(expense.amount)}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}
