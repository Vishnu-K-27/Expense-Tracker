import api from "./api";
import { extractErrorMessage } from "./authService";

// Build a clean query string, dropping empty/undefined filter values.
function buildParams(filters = {}) {
  const params = {};
  Object.entries(filters).forEach(([key, value]) => {
    if (value !== "" && value !== undefined && value !== null) {
      params[key] = value;
    }
  });
  return params;
}

export async function getExpenses(filters = {}) {
  try {
    const { data } = await api.get("/expenses/", { params: buildParams(filters) });
    return { expenses: data.data.results, count: data.data.count, error: null };
  } catch (error) {
    return { expenses: [], count: 0, error: extractErrorMessage(error, "Failed to load expenses.") };
  }
}

export async function getExpense(id) {
  try {
    const { data } = await api.get(`/expenses/${id}/`);
    return { expense: data.data, error: null };
  } catch (error) {
    return { expense: null, error: extractErrorMessage(error, "Expense not found.") };
  }
}

export async function createExpense(payload) {
  try {
    const { data } = await api.post("/expenses/", payload);
    return { expense: data.data, error: null };
  } catch (error) {
    return { expense: null, error: extractErrorMessage(error, "Failed to create expense.") };
  }
}

export async function updateExpense(id, payload) {
  try {
    const { data } = await api.patch(`/expenses/${id}/`, payload);
    return { expense: data.data, error: null };
  } catch (error) {
    return { expense: null, error: extractErrorMessage(error, "Failed to update expense.") };
  }
}

export async function deleteExpense(id) {
  try {
    await api.delete(`/expenses/${id}/`);
    return { error: null };
  } catch (error) {
    return { error: extractErrorMessage(error, "Failed to delete expense.") };
  }
}

export async function getCategories() {
  try {
    const { data } = await api.get("/expenses/categories/");
    return { categories: data.data.categories, error: null };
  } catch (error) {
    return { categories: [], error: extractErrorMessage(error, "Failed to load categories.") };
  }
}

// Triggers a real file download using the CSV the backend generates —
// the frontend never builds the CSV itself.
export async function exportCSV(filters = {}) {
  try {
    const response = await api.get("/expenses/export/csv/", {
      params: buildParams(filters),
      responseType: "blob",
    });
    const url = window.URL.createObjectURL(new Blob([response.data], { type: "text/csv" }));
    const link = document.createElement("a");
    link.href = url;
    link.setAttribute("download", "expenses.csv");
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.URL.revokeObjectURL(url);
    return { error: null };
  } catch (error) {
    return { error: extractErrorMessage(error, "Failed to export CSV.") };
  }
}
