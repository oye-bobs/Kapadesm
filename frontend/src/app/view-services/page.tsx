"use client";
import NavBar from "@/components/NavBar";
import FilterBar from "@/components/FilterBar";
import ServiceCard from "@/components/ServiceCard";
import { useServices } from "@/lib/useServices";

export default function ViewServicesPage() {
  const { services, loading, error } = useServices();

  return (
    <main>
      <NavBar />
      <div className="max-w-5xl mx-auto px-4 py-8">
        <h2 className="text-2xl font-semibold mb-6">Browse Services</h2>
        <FilterBar />
        {loading && <p className="text-gray-400 mt-8">Loading…</p>}
        {error && <p className="text-red-500 mt-8">{error}</p>}
        {!loading && !error && services.length === 0 && (
          <p className="text-gray-400 mt-8">No services found.</p>
        )}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 mt-6">
          {services.map((s) => (
            <ServiceCard key={s.id} service={s} />
          ))}
        </div>
      </div>
    </main>
  );
}
