import api from "./api";
import { tokenStorage } from "./tokenStorage";

// Extracts a human-readable message from the backend's
// { success, data, error/message } shape (see Django error handling).
// Also distinguishes "the server responded with an error" from
// "the request never reached the server" (offline / backend down) —
// those need different messages, not the same generic fallback.
function extractErrorMessage(error, fallback) {
  if (!error?.response) {
    return "Unable to connect to the server. Please check your connection and try again.";
  }
  const data = error.response.data;
  if (!data) return fallback;
  if (typeof data.error === "string") return data.error;
  if (data.error && typeof data.error === "object") {
    const firstKey = Object.keys(data.error)[0];
    const firstVal = data.error[firstKey];
    return Array.isArray(firstVal) ? firstVal[0] : String(firstVal);
  }
  if (data.message) return data.message;
  return fallback;
}

export async function register({ username, email, password, password2 }) {
  try {
    const { data } = await api.post("/auth/register/", {
      username,
      email,
      password,
      password2,
    });
    return { data: data.data, error: null };
  } catch (error) {
    return { data: null, error: extractErrorMessage(error, "Registration failed. Please try again.") };
  }
}

export async function login({ email, password }) {
  try {
    const { data } = await api.post("/auth/login/", { email, password });
    tokenStorage.setTokens(data.tokens.access, data.tokens.refresh);
    return { user: data.user, error: null };
  } catch (error) {
    return { user: null, error: extractErrorMessage(error, "Invalid email or password.") };
  }
}

export async function logout() {
  const refresh = tokenStorage.getRefresh();
  try {
    if (refresh) {
      await api.post("/auth/logout/", { refresh });
    }
  } catch {
    // Even if the server call fails, clear local state so the user
    // is logged out on this device.
  } finally {
    tokenStorage.clear();
  }
}

export async function getMe() {
  try {
    const { data } = await api.get("/auth/me/");
    return { user: data.data, error: null };
  } catch (error) {
    return { user: null, error: extractErrorMessage(error, "Unable to load user.") };
  }
}

export async function changePassword({ old_password, new_password, confirm_password }) {
  try {
    const { data } = await api.post("/auth/change-password/", {
      old_password,
      new_password,
      confirm_password,
    });
    return { message: data.message, error: null };
  } catch (error) {
    return { message: null, error: extractErrorMessage(error, "Failed to change password.") };
  }
}

export { extractErrorMessage };
