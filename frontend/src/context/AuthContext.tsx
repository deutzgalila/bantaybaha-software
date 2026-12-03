import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";
import { ApiError, api, getToken, setToken } from "../lib/api";
import type { AuthResponse, User } from "../lib/types";

interface AuthContextValue {
  user: User | null;
  status: "loading" | "ready";
  login: (username: string, password: string) => Promise<User>;
  register: (
    username: string,
    password: string,
    displayName?: string,
  ) => Promise<User>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextValue | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [status, setStatus] = useState<"loading" | "ready">("loading");

  useEffect(() => {
    let alive = true;
    const token = getToken();
    if (!token) {
      setStatus("ready");
      return;
    }
    api
      .get<User>("/api/auth/me")
      .then((profile) => {
        if (alive) setUser(profile);
      })
      .catch((error: unknown) => {
        if (error instanceof ApiError && error.status === 401) {
          setToken(null);
        }
      })
      .finally(() => {
        if (alive) setStatus("ready");
      });
    return () => {
      alive = false;
    };
  }, []);

  const login = useCallback(async (username: string, password: string) => {
    const response = await api.post<AuthResponse>("/api/auth/login", {
      username,
      password,
    });
    setToken(response.access_token);
    setUser(response.user);
    return response.user;
  }, []);

  const register = useCallback(
    async (username: string, password: string, displayName?: string) => {
      const response = await api.post<AuthResponse>("/api/auth/register", {
        username,
        password,
        display_name: displayName?.trim() || null,
      });
      setToken(response.access_token);
      setUser(response.user);
      return response.user;
    },
    [],
  );

  const logout = useCallback(() => {
    setToken(null);
    setUser(null);
  }, []);

  const value = useMemo(
    () => ({ user, status, login, register, logout }),
    [user, status, login, register, logout],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth(): AuthContextValue {
  const context = useContext(AuthContext);
  if (!context) throw new Error("useAuth must be used inside AuthProvider");
  return context;
}

export function roleLabel(role: string): string {
  if (role === "admin") return "Administrator";
  if (role === "researcher") return "Researcher";
  if (role === "reporter") return "Reporter";
  return "Guest";
}
