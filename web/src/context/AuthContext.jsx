import { createContext, useCallback, useEffect, useState } from "react";
import * as authService from "../services/authService";
import { tokenStorage } from "../services/tokenStorage";

export const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [isLoading, setIsLoading] = useState(true); // true while we check for an existing session

  const loadCurrentUser = useCallback(async () => {
    const token = tokenStorage.getAccess();
    if (!token) {
      setUser(null);
      setIsAuthenticated(false);
      setIsLoading(false);
      return;
    }
    const { user: me, error } = await authService.getMe();
    if (error) {
      tokenStorage.clear();
      setUser(null);
      setIsAuthenticated(false);
    } else {
      setUser(me);
      setIsAuthenticated(true);
    }
    setIsLoading(false);
  }, []);

  // On first app load, check whether a token already exists and,
  // if so, fetch the current user rather than starting logged out.
  useEffect(() => {
    loadCurrentUser();
  }, [loadCurrentUser]);

  // If any API call gets a 401 it can't recover from, api.js fires
  // this event so AuthContext (and therefore the whole app) reacts.
  useEffect(() => {
    const handleForcedLogout = () => {
      setUser(null);
      setIsAuthenticated(false);
    };
    window.addEventListener("auth:logout", handleForcedLogout);
    return () => window.removeEventListener("auth:logout", handleForcedLogout);
  }, []);

  const login = useCallback(async (credentials) => {
    const { user: loggedInUser, error } = await authService.login(credentials);
    if (!error) {
      setUser(loggedInUser);
      setIsAuthenticated(true);
    }
    return { error };
  }, []);

  const register = useCallback(async (payload) => {
    return authService.register(payload);
  }, []);

  const logout = useCallback(async () => {
    await authService.logout();
    setUser(null);
    setIsAuthenticated(false);
  }, []);

  const value = {
    user,
    isAuthenticated,
    isLoading,
    login,
    register,
    logout,
    loadCurrentUser,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}
