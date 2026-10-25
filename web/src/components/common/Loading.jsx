export default function Loading({ label = "Loading..." }) {
  return (
    <div className="flex flex-col items-center justify-center gap-3 py-16 text-gray-500">
      <span className="h-8 w-8 animate-spin rounded-full border-4 border-gray-200 border-t-brand-600" />
      <p className="text-sm">{label}</p>
    </div>
  );
}
