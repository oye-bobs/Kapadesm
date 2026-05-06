"use client";
import { useState, FormEvent } from "react";
import { useRouter } from "next/navigation";

export default function ServiceSearch() {
  const [query, setQuery] = useState("");
  const router = useRouter();

  function handleSubmit(e: FormEvent) {
    e.preventDefault();
    router.push(`/view-services?q=${encodeURIComponent(query)}`);
  }

  return (
    <form onSubmit={handleSubmit} className="flex w-full max-w-md gap-2">
      <input
        type="text"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Search for a service or skill…"
        className="flex-1 border rounded-l px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-orange-500"
      />
      <button
        type="submit"
        className="bg-orange-500 text-white px-4 py-2 rounded-r text-sm hover:bg-orange-600"
      >
        Search
      </button>
    </form>
  );
}
