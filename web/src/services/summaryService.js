import api from "./api";
import { extractErrorMessage } from "./authService";

export async function getSummary({ month, year } = {}) {
  try {
    const params = {};
    if (month) params.month = month;
    if (year) params.year = year;
    const { data } = await api.get("/summary/", { params });
    return { summary: data.data, error: null };
  } catch (error) {
    return { summary: null, error: extractErrorMessage(error, "Failed to load summary.") };
  }
}
