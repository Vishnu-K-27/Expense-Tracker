import { useEffect } from "react";
import { CheckCircle2, XCircle, X } from "lucide-react";

// Controlled by useToast() below — App.jsx renders <ToastContainer /> once at the root.
export default function Toast({ id, type = "success", message, onDismiss }) {
  useEffect(() => {
    const timer = setTimeout(() => onDismiss(id), 3500);
    return () => clearTimeout(timer);
  }, [id, onDismiss]);

  const isSuccess = type === "success";

  return (
    <div
      className={`flex items-start gap-3 rounded-lg border px-4 py-3 shadow-lg ${
        isSuccess ? "border-green-200 bg-green-50" : "border-red-200 bg-red-50"
      }`}
    >
      {isSuccess ? (
        <CheckCircle2 className="mt-0.5 h-5 w-5 shrink-0 text-green-600" />
      ) : (
        <XCircle className="mt-0.5 h-5 w-5 shrink-0 text-red-600" />
      )}
      <p className={`flex-1 text-sm ${isSuccess ? "text-green-800" : "text-red-800"}`}>
        {message}
      </p>
      <button onClick={() => onDismiss(id)} className="text-gray-400 hover:text-gray-600">
        <X className="h-4 w-4" />
      </button>
    </div>
  );
}
