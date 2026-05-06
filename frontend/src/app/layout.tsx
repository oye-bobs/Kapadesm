import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Kapade – Find Skilled Artisans in Lagos",
  description:
    "Two-sided marketplace connecting Lagos homeowners with trusted carpenters, plumbers, electricians, welders, and mechanics.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-white text-gray-900 antialiased">
        {children}
      </body>
    </html>
  );
}
