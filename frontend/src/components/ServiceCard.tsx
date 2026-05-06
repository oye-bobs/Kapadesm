import type { Service } from "@/lib/services";

interface Props {
  service: Service;
}

export default function ServiceCard({ service }: Props) {
  return (
    <div className="border rounded-lg p-4 hover:shadow-md transition-shadow">
      <span className="text-xs uppercase tracking-wide text-orange-500 font-medium">
        {service.category}
      </span>
      <h3 className="font-semibold mt-1 text-gray-900">{service.title}</h3>
      <p className="text-sm text-gray-500 mt-1 line-clamp-2">
        {service.description}
      </p>
      <div className="mt-3 flex items-center justify-between">
        <span className="text-sm font-medium text-gray-700">
          ₦{service.price_value.toLocaleString()}
          <span className="text-xs text-gray-400 ml-1">
            / {service.price_type}
          </span>
        </span>
      </div>
    </div>
  );
}
