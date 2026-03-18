const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";

function buildHeaders(token, options = {}) {
  const merged = {
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...(options.headers || {})
  };

  if (!(options.body instanceof FormData) && !merged["Content-Type"]) {
    merged["Content-Type"] = "application/json";
  }

  return merged;
}

export async function login(email, password) {
  const body = new URLSearchParams({
    username: email,
    password
  });

  const response = await fetch(`${API_URL}/auth/login`, {
    method: "POST",
    headers: {
      "Content-Type": "application/x-www-form-urlencoded"
    },
    body
  });

  if (!response.ok) {
    throw new Error("Login failed");
  }

  return response.json();
}

export async function fetchJson(path, token, options = {}) {
  const response = await fetch(`${API_URL}${path}`, {
    ...options,
    headers: buildHeaders(token, options)
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(errorText || "Request failed");
  }

  return response.json();
}

export async function downloadFile(path, token, filename) {
  const response = await fetch(`${API_URL}${path}`, {
    headers: buildHeaders(token)
  });

  if (!response.ok) {
    throw new Error("Download failed");
  }

  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}
