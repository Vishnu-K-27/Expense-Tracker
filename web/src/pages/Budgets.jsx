import { useEffect, useState } from "react";
import { Plus } from "lucide-react";
import Button from "../components/common/Button";
import Modal from "../components/common/Modal";
import Loading from "../components/common/Loading";
import EmptyState from "../components/common/EmptyState";
import BudgetCard from "../components/budgets/BudgetCard";
import BudgetForm from "../components/budgets/BudgetForm";
import DeleteBudgetDialog from "../components/budgets/DeleteBudgetDialog";
import { useToast } from "../hooks/useToast";
import {
  getBudgets,
  createOrUpdateBudget,
  updateBudget,
  deleteBudget,
} from "../services/budgetService";
import { PiggyBank } from "lucide-react";

export default function Budgets() {
  const { showToast } = useToast();
  const [budgets, setBudgets] = useState([]);
  const [isLoading, setIsLoading] = useState(true);

  const [formOpen, setFormOpen] = useState(false);
  const [editingBudget, setEditingBudget] = useState(null);
  const [deletingBudget, setDeletingBudget] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);

  const loadBudgets = async () => {
    setIsLoading(true);
    const { budgets: data } = await getBudgets();
    setBudgets(data);
    setIsLoading(false);
  };

  useEffect(() => {
    loadBudgets();
  }, []);

  const openAddForm = () => {
    setEditingBudget(null);
    setFormOpen(true);
  };

  const openEditForm = (budget) => {
    setEditingBudget(budget);
    setFormOpen(true);
  };

  const handleSubmit = async (data) => {
    setIsSubmitting(true);
    const payload = { year: Number(data.year), month: Number(data.month), amount: Number(data.amount) };
    const { error } = editingBudget
      ? await updateBudget(editingBudget.id, { amount: payload.amount })
      : await createOrUpdateBudget(payload);
    setIsSubmitting(false);

    if (error) {
      showToast(typeof error === "string" ? error : "Failed to save budget.", "error");
      return;
    }
    showToast(editingBudget ? "Budget updated." : "Budget saved.");
    setFormOpen(false);
    loadBudgets();
  };

  const handleDelete = async () => {
    setIsDeleting(true);
    const { error } = await deleteBudget(deletingBudget.id);
    setIsDeleting(false);
    if (error) {
      showToast(error, "error");
      return;
    }
    showToast("Budget deleted.");
    setDeletingBudget(null);
    loadBudgets();
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-xl font-semibold text-gray-900">Budgets</h1>
          <p className="text-sm text-gray-500">Set a spending limit for each month.</p>
        </div>
        <Button onClick={openAddForm}>
          <Plus className="h-4 w-4" />
          Add budget
        </Button>
      </div>

      {isLoading ? (
        <Loading label="Loading budgets..." />
      ) : budgets.length === 0 ? (
        <EmptyState
          icon={PiggyBank}
          title="No budgets yet"
          description="Set a monthly budget to start tracking against it."
        />
      ) : (
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {budgets.map((budget) => (
            <BudgetCard
              key={budget.id}
              budget={budget}
              onEdit={openEditForm}
              onDelete={setDeletingBudget}
            />
          ))}
        </div>
      )}

      <Modal
        isOpen={formOpen}
        onClose={() => setFormOpen(false)}
        title={editingBudget ? "Edit budget" : "Add budget"}
      >
        <BudgetForm
          defaultValues={editingBudget}
          lockPeriod={!!editingBudget}
          onSubmit={handleSubmit}
          onCancel={() => setFormOpen(false)}
          isSubmitting={isSubmitting}
        />
      </Modal>

      <DeleteBudgetDialog
        budget={deletingBudget}
        onConfirm={handleDelete}
        onCancel={() => setDeletingBudget(null)}
        isDeleting={isDeleting}
      />
    </div>
  );
}
