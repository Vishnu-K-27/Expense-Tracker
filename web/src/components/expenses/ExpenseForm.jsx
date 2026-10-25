import { useForm } from "react-hook-form";
import { useEffect, useState } from "react";
import Input from "../common/Input";
import Button from "../common/Button";
import { getCategories } from "../../services/expenseService";

// Used for both "Add Expense" and "Edit Expense" — pass `defaultValues`
// for edit mode and it pre-fills the form.
export default function ExpenseForm({ defaultValues, onSubmit, onCancel, isSubmitting }) {
  const [categories, setCategories] = useState([]);

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm({
    defaultValues: defaultValues || { description: "", amount: "", category: "Other" },
  });

  useEffect(() => {
    getCategories().then(({ categories }) => setCategories(categories));
  }, []);

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
      <Input
        label="Description"
        placeholder="e.g. Groceries"
        error={errors.description?.message}
        {...register("description", { required: "Description is required" })}
      />
      <Input
        label="Amount"
        type="number"
        step="0.01"
        placeholder="0.00"
        error={errors.amount?.message}
        {...register("amount", {
          required: "Amount is required",
          min: { value: 0.01, message: "Amount must be positive" },
        })}
      />
      <div className="w-full">
        <label className="mb-1 block text-sm font-medium text-gray-700">Category</label>
        <select
          className="w-full rounded-lg border border-gray-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500"
          {...register("category", { required: true })}
        >
          {categories.map((c) => (
            <option key={c.value} value={c.value}>
              {c.label}
            </option>
          ))}
        </select>
      </div>

      <div className="flex justify-end gap-2 pt-2">
        <Button type="button" variant="secondary" onClick={onCancel}>
          Cancel
        </Button>
        <Button type="submit" isLoading={isSubmitting}>
          Save expense
        </Button>
      </div>
    </form>
  );
}
