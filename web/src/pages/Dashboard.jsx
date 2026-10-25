import { useEffect, useState } from "react";
import { Wallet, Receipt, PiggyBank } from "lucide-react";
import SummaryCard from "../components/dashboard/SummaryCard";
import CategoryChart from "../components/dashboard/CategoryChart";
import BudgetProgress from "../components/dashboard/BudgetProgress";
import RecentExpenses from "../components/dashboard/RecentExpenses";
import Loading from "../components/common/Loading";
import { getSummary } from "../services/summaryService";
import { getExpenses } from "../services/expenseService";
import { formatCurrency } from "../utils/formatters";

// The Dashboard never computes totals itself — it only reshapes what
// Django's /summary/ and /expenses/ endpoints already calculated.
export default function Dashboard() {
  const [summary, setSummary] = useState(null);
  const [expenses, setExpenses] = useState([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const now = new Date();
    const load = async () => {
      setIsLoading(true);
      const [{ summary: s }, { expenses: e }] = await Promise.all([
        getSummary({ month: now.getMonth() + 1, year: now.getFullYear() }),
        getExpenses({ ordering: "-date" }),
      ]);
      setSummary(s);
      setExpenses(e);
      setIsLoading(false);
    };
    load();
  }, []);

  if (isLoading) return <Loading label="Loading your dashboard..." />;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-xl font-semibold text-gray-900">Dashboard</h1>
        <p className="text-sm text-gray-500">Your spending overview for this month.</p>
      </div>

      <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
        <SummaryCard
          label="Total spent"
          value={formatCurrency(summary?.total_expenses)}
          icon={Wallet}
        />
        <SummaryCard label="Expenses logged" value={summary?.expense_count ?? 0} icon={Receipt} />
        <SummaryCard
          label="Budget remaining"
          value={
            summary?.budget_remaining !== null && summary?.budget_remaining !== undefined
              ? formatCurrency(summary.budget_remaining)
              : "—"
          }
          icon={PiggyBank}
          tone={summary?.budget_exceeded ? "danger" : "success"}
        />
      </div>

      <BudgetProgress
        budget={summary?.budget}
        totalExpenses={summary?.total_expenses}
        budgetExceeded={summary?.budget_exceeded}
      />

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-gray-200 bg-white p-5">
          <h3 className="mb-2 text-sm font-semibold text-gray-900">Spending by category</h3>
          <CategoryChart breakdown={summary?.category_breakdown} />
        </div>
        <RecentExpenses expenses={expenses} />
      </div>
    </div>
  );
}
