import { forwardRef } from "react";

// forwardRef so React Hook Form's register() can attach its ref directly.
const Input = forwardRef(function Input({ label, error, className = "", ...props }, ref) {
  return (
    <div className="w-full">
      {label && (
        <label className="mb-1 block text-sm font-medium text-gray-700">{label}</label>
      )}
      <input
        ref={ref}
        className={`w-full rounded-lg border px-3 py-2 text-sm text-gray-900 placeholder-gray-400
          focus:outline-none focus:ring-2 focus:ring-brand-500
          ${error ? "border-red-400 focus:ring-red-400" : "border-gray-300"} ${className}`}
        {...props}
      />
      {error && <p className="mt-1 text-xs text-red-600">{error}</p>}
    </div>
  );
});

export default Input;
