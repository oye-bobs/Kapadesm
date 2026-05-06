import NavBar from "@/components/NavBar";
import ServiceSearch from "@/components/ServiceSearch";

export default function HomePage() {
  return (
    <main>
      <NavBar />
      <section className="flex flex-col items-center justify-center py-24 px-4 text-center">
        <h1 className="text-4xl font-bold mb-4">
          Find Skilled Artisans in Lagos
        </h1>
        <p className="text-gray-500 mb-8 max-w-lg">
          Carpenters, plumbers, electricians, welders, mechanics — verified and
          ready near you.
        </p>
        <ServiceSearch />
      </section>
    </main>
  );
}
