export interface Service {
  id: number;
  artisan: number;
  category: string;
  title: string;
  description: string;
  price_type: "hourly" | "fixed";
  price_value: number;
  photos: string[];
  active: boolean;
}

export async function fetchServices(params?: {
  category?: string;
  q?: string;
}): Promise<Service[]> {
  const { apiFetch } = await import("@/lib/api");
  const qs = new URLSearchParams();
  if (params?.category && params.category !== "All")
    qs.set("category", params.category);
  if (params?.q) qs.set("search", params.q);
  const query = qs.toString() ? `?${qs}` : "";
  return apiFetch(`/api/v1/services${query}`);
}
