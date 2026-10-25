export default function SummaryCard({ label, value, icon: Icon, tone = "default" }) {
  const toneClasses = {
    default: "bg-brand-50 text-brand-700",
    danger: "bg-red-50 text-red-700",
    success: "bg-green-50 text-green-700",
  };

  return (
    <div className="rounded-xl border border-gray-200 bg-white p-5">
      <div className="flex items-center justify-between">
        <p className="text-sm font-medium text-gray-500">{label}</p>
        {Icon && (
          <span className={`rounded-lg p-2 ${toneClasses[tone]}`}>
            <Icon className="h-4 w-4" />
          </span>
        )}
      </div>
      <p className="mt-2 text-2xl font-semibold text-gray-900">{value}</p>
    </div>
  );
}
