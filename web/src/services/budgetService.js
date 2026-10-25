import api from "./api";
import { extractErrorMessage } from "./authService";

export async function getBudgets() {
  try {
    const { data } = await api.get("/budgets/");
    return { budgets: data.data, error: null };
  } catch (error) {
    return { budgets: [], error: extractErrorMessage(error, "Failed to load budgets.") };
  }
}

// Backend treats POST /budgets/ as create-or-update for a given (year, month).
export async function createOrUpdateBudget({ year, month, amount }) {
  try {
    const { data } = await api.post("/budgets/", { year, month, amount });
    return { budget: data.data, error: null };
  } catch (error) {
    return { budget: null, error: extractErrorMessage(error, "Failed to save budget.") };
  }
}

export async function updateBudget(id, { amount }) {
  try {
    const { data } = await api.patch(`/budgets/${id}/`, { amount });
    return { budget: data.data, error: null };
  } catch (error) {
    return { budget: null, error: extractErrorMessage(error, "Failed to update budget.") };
  }
}

export async function deleteBudget(id) {
  try {
    await api.delete(`/budgets/${id}/`);
    return { error: null };
  } catch (error) {
    return { error: extractErrorMessage(error, "Failed to delete budget.") };
  }
}
