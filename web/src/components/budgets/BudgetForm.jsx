import { useForm } from "react-hook-form";
import Input from "../common/Input";
import Button from "../common/Button";
import { MONTH_NAMES } from "../../utils/formatters";

export default function BudgetForm({ defaultValues, onSubmit, onCancel, isSubmitting, lockPeriod }) {
  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm({
    defaultValues: defaultValues || {
      year: new Date().getFullYear(),
      month: new Date().getMonth() + 1,
      amount: "",
    },
  });

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
      <div className="grid grid-cols-2 gap-3">
        <div className="w-full">
          <label className="mb-1 block text-sm font-medium text-gray-700">Month</label>
          <select
            disabled={lockPeriod}
            className="w-full rounded-lg border border-gray-300 px-3 py-2 text-sm disabled:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-brand-500"
            {...register("month", { required: true, valueAsNumber: true })}
          >
            {MONTH_NAMES.map((name, idx) => (
              <option key={name} value={idx + 1}>
                {name}
              </option>
            ))}
          </select>
        </div>
        <Input
          label="Year"
          type="number"
          disabled={lockPeriod}
          error={errors.year?.message}
          {...register("year", { required: true, valueAsNumber: true })}
        />
      </div>

      <Input
        label="Budget amount"
        type="number"
        step="0.01"
        placeholder="0.00"
        error={errors.amount?.message}
        {...register("amount", {
          required: "Amount is required",
          min: { value: 0.01, message: "Amount must be positive" },
        })}
      />

      <div className="flex justify-end gap-2 pt-2">
        <Button type="button" variant="secondary" onClick={onCancel}>
          Cancel
        </Button>
        <Button type="submit" isLoading={isSubmitting}>
          Save budget
        </Button>
      </div>
    </form>
  );
}
