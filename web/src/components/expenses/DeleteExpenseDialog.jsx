import Modal from "../common/Modal";
import Button from "../common/Button";

export default function DeleteExpenseDialog({ expense, onConfirm, onCancel, isDeleting }) {
  return (
    <Modal isOpen={!!expense} onClose={onCancel} title="Delete expense">
      <p className="text-sm text-gray-600">
        Are you sure you want to delete <strong>{expense?.description}</strong>? This can't be undone.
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
