import Modal from "../common/Modal";
import Button from "../common/Button";
import { MONTH_NAMES } from "../../utils/formatters";

export default function DeleteBudgetDialog({ budget, onConfirm, onCancel, isDeleting }) {
  return (
    <Modal isOpen={!!budget} onClose={onCancel} title="Delete budget">
      <p className="text-sm text-gray-600">
        Delete the budget for{" "}
        <strong>
          {budget && `${MONTH_NAMES[budget.month - 1]} ${budget.year}`}
        </strong>
        ? This can't be undone.
      </p>
      <div className="mt-5 flex justify-end gap-2">
        <Button variant="secondary" onClick={onCancel}>
          Cancel
        </Button>
        <Button variant="danger" onClick={onConfirm} isLoading={isDeleting}>
          Delete
        </Button>
      </div>
    </Modal>
  );
}
