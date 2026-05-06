export function saveTokens(access: string, refresh: string): void {
  localStorage.setItem("access", access);
  localStorage.setItem("refresh", refresh);
}

export function getAccessToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("access");
}

export function getRefreshToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("refresh");
}

export function clearTokens(): void {
  localStorage.removeItem("access");
  localStorage.removeItem("refresh");
}
