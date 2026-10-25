import { useContext } from "react";
import { AuthContext } from "../context/AuthContext";

// Small convenience hook so pages/components do `useAuth()`
// instead of importing useContext + AuthContext everywhere.
export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return ctx;
}
