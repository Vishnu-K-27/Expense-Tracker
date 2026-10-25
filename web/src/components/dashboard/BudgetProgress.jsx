import { formatCurrency } from "../../utils/formatters";

export default function BudgetProgress({ budget, totalExpenses, budgetExceeded }) {
  if (budget === null || budget === undefined) {
    return (
      <div className="rounded-xl border border-dashed border-gray-300 bg-white p-5 text-sm text-gray-500">
        No budget set for this month yet.
      </div>
    );
  }

  const percentUsed = Math.min((Number(totalExpenses) / Number(budget)) * 100, 100);

  return (
    <div className="rounded-xl border border-gray-200 bg-white p-5">
      <div className="mb-2 flex items-center justify-between text-sm">
        <span className="font-medium text-gray-700">
          {formatCurrency(totalExpenses)} of {formatCurrency(budget)}
        </span>
        <span className={budgetExceeded ? "font-medium text-red-600" : "text-gray-500"}>
          {budgetExceeded ? "Over budget" : `${percentUsed.toFixed(0)}% used`}
        </span>
      </div>
      <div className="h-2.5 w-full overflow-hidden rounded-full bg-gray-100">
        <div
          className={`h-full rounded-full transition-all ${
            budgetExceeded ? "bg-red-500" : "bg-brand-500"
          }`}
          style={{ width: `${percentUsed}%` }}
        />
      </div>
    </div>
  );
}
