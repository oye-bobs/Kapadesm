"use client";
import { useState, useEffect } from "react";
import { fetchServices, type Service } from "@/lib/services";

interface UseServicesResult {
  services: Service[];
  loading: boolean;
  error: string | null;
}

export function useServices(params?: {
  category?: string;
  q?: string;
}): UseServicesResult {
  const [services, setServices] = useState<Service[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    fetchServices(params)
      .then((data) => { if (!cancelled) setServices(data); })
      .catch((err: unknown) => {
        if (!cancelled)
          setError(err instanceof Error ? err.message : "Failed to load");
      })
      .finally(() => { if (!cancelled) setLoading(false); });
    return () => { cancelled = true; };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [params?.category, params?.q]);

  return { services, loading, error };
}
