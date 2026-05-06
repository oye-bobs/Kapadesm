"use client";
const CATEGORIES = [
  "All",
  "Carpentry",
  "Plumbing",
  "Electrical",
  "Welding",
  "Mechanics",
];

interface Props {
  onSelect?: (category: string) => void;
  selected?: string;
}

export default function FilterBar({ onSelect, selected = "All" }: Props) {
  return (
    <div className="flex flex-wrap gap-2">
      {CATEGORIES.map((c) => (
        <button
          key={c}
          onClick={() => onSelect?.(c)}
          className={`px-3 py-1 rounded-full text-sm border transition-colors ${
            selected === c
              ? "bg-orange-500 text-white border-orange-500"
              : "bg-white text-gray-600 border-gray-300 hover:border-orange-400"
          }`}
        >
          {c}
        </button>
      ))}
    </div>
  );
}
