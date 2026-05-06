"use client";
import Link from "next/link";
import { getAccessToken, clearTokens } from "@/lib/auth";

export default function NavBar() {
  const isLoggedIn = typeof window !== "undefined" && !!getAccessToken();

  return (
    <nav className="border-b px-6 py-3 flex items-center justify-between">
      <Link href="/" className="font-bold text-xl text-orange-500">
        Kapade
      </Link>
      <div className="flex items-center gap-4 text-sm">
        <Link href="/view-services" className="hover:text-orange-500">
          Services
        </Link>
        {isLoggedIn ? (
          <button
            onClick={() => { clearTokens(); window.location.href = "/"; }}
            className="hover:text-orange-500"
          >
            Sign out
          </button>
        ) : (
          <>
            <Link href="/login" className="hover:text-orange-500">Sign in</Link>
            <Link
              href="/register"
              className="bg-orange-500 text-white px-3 py-1 rounded hover:bg-orange-600"
            >
              Register
            </Link>
          </>
        )}
      </div>
    </nav>
  );
}
