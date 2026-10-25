import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from "recharts";
import { CATEGORY_COLORS } from "../../utils/constants";
import { formatCurrency } from "../../utils/formatters";
import EmptyState from "../common/EmptyState";
import { PieChart as PieIcon } from "lucide-react";

// Reshapes Django's { Food: 4500, Transport: 2000 } into Recharts' array format.
export default function CategoryChart({ breakdown }) {
  const data = Object.entries(breakdown || {}).map(([name, value]) => ({
    name,
    value: Number(value),
  }));

  if (data.length === 0) {
    return (
      <EmptyState
        icon={PieIcon}
        title="No spending yet"
        description="Add an expense to see your category breakdown."
      />
    );
  }

  return (
    <div className="h-72 w-full">
      <ResponsiveContainer width="100%" height="100%">
        <PieChart>
          <Pie
            data={data}
            dataKey="value"
            nameKey="name"
            innerRadius={60}
            outerRadius={95}
            paddingAngle={2}
          >
            {data.map((entry) => (
              <Cell key={entry.name} fill={CATEGORY_COLORS[entry.name] || "#94a3b8"} />
            ))}
          </Pie>
          <Tooltip formatter={(value) => formatCurrency(value)} />
          <Legend />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
