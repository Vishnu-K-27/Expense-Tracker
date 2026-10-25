import { useEffect, useState } from "react";
import { Plus } from "lucide-react";
import Button from "../components/common/Button";
import Modal from "../components/common/Modal";
import Loading from "../components/common/Loading";
import ExpenseTable from "../components/expenses/ExpenseTable";
import ExpenseFilters from "../components/expenses/ExpenseFilters";
import ExpenseForm from "../components/expenses/ExpenseForm";
import DeleteExpenseDialog from "../components/expenses/DeleteExpenseDialog";
import { useDebounce } from "../hooks/useDebounce";
import { useToast } from "../hooks/useToast";
import {
  getExpenses,
  createExpense,
  updateExpense,
  deleteExpense,
  exportCSV,
} from "../services/expenseService";

export default function Expenses() {
  const { showToast } = useToast();
  const [expenses, setExpenses] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [filters, setFilters] = useState({ category: "", month: "", year: "" });
  const debouncedFilters = useDebounce(filters, 300);

  const [formOpen, setFormOpen] = useState(false);
  const [editingExpense, setEditingExpense] = useState(null);
  const [deletingExpense, setDeletingExpense] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);

  // Every filter change re-queries Django rather than filtering locally —
  // the backend is the source of truth for what matches.
  const loadExpenses = async () => {
    setIsLoading(true);
    const { expenses: data } = await getExpenses(debouncedFilters);
    setExpenses(data);
    setIsLoading(false);
  };

  useEffect(() => {
    loadExpenses();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [debouncedFilters]);

  const openAddForm = () => {
    setEditingExpense(null);
    setFormOpen(true);
  };

  const openEditForm = (expense) => {
    setEditingExpense(expense);
    setFormOpen(true);
  };

  const handleSubmit = async (data) => {
    setIsSubmitting(true);
    const payload = { ...data, amount: Number(data.amount) };
    const { error } = editingExpense
      ? await updateExpense(editingExpense.id, payload)
      : await createExpense(payload);
    setIsSubmitting(false);

    if (error) {
      showToast(typeof error === "string" ? error : "Failed to save expense.", "error");
      return;
    }
    showToast(editingExpense ? "Expense updated." : "Expense added.");
    setFormOpen(false);
    loadExpenses();
  };

  const handleDelete = async () => {
    setIsDeleting(true);
    const { error } = await deleteExpense(deletingExpense.id);
    setIsDeleting(false);
    if (error) {
      showToast(error, "error");
      return;
    }
    showToast("Expense deleted.");
    setDeletingExpense(null);
    loadExpenses();
  };

  const handleExport = async () => {
    const { error } = await exportCSV(debouncedFilters);
    if (error) showToast(error, "error");
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-xl font-semibold text-gray-900">Expenses</h1>
          <p className="text-sm text-gray-500">Track and manage all your spending.</p>
        </div>
        <Button onClick={openAddForm}>
          <Plus className="h-4 w-4" />
          Add expense
        </Button>
      </div>

      <ExpenseFilters filters={filters} onChange={setFilters} onExport={handleExport} />

      {isLoading ? (
        <Loading label="Loading expenses..." />
      ) : (
        <ExpenseTable expenses={expenses} onEdit={openEditForm} onDelete={setDeletingExpense} />
      )}

      <Modal
        isOpen={formOpen}
        onClose={() => setFormOpen(false)}
        title={editingExpense ? "Edit expense" : "Add expense"}
      >
        <ExpenseForm
          defaultValues={editingExpense}
          onSubmit={handleSubmit}
          onCancel={() => setFormOpen(false)}
          isSubmitting={isSubmitting}
        />
      </Modal>

      <DeleteExpenseDialog
        expense={deletingExpense}
        onConfirm={handleDelete}
        onCancel={() => setDeletingExpense(null)}
        isDeleting={isDeleting}
      />
    </div>
  );
}
