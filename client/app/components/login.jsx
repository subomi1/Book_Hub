"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import Image from "next/image";
import Link from "next/link";
import { Eye, EyeOff } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function Login() {
  const router = useRouter();
  const [showPassword, setShowPassword] = useState(false);
  const [form, setForm] = useState({ identifier: "", password: "" });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    try {
      const res = await fetch(`${API_URL}/auth/login/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          username: form.identifier,
          password: form.password,
        }),
      });

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data.error || "Invalid username/email or password.");
      }

      localStorage.setItem("accessToken", data.access);
      localStorage.setItem("refreshToken", data.refresh);
      localStorage.setItem("user", JSON.stringify(data.user));

      router.push("/");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="flex h-screen w-full">
      {/* Left: visual */}
      <section className="hidden md:block md:w-1/2 relative overflow-hidden">
        <Image
          src="/bookHubLogin.webp"
          alt=""
          fill
          priority
          className="object-cover"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-black/20 to-transparent" />
        <div className="absolute bottom-12 left-12 right-12 z-10">
          <h2
            className="text-white text-5xl mb-4 drop-shadow-lg"
            style={{ fontFamily: "var(--font-serif)" }}
          >
            Your next chapter starts here.
          </h2>
          <div className="h-1 w-12 bg-[#C9A227] rounded-full" />
        </div>
      </section>

      {/* Right: form */}
      <section className="w-full md:w-1/2 flex items-center justify-center p-6 lg:p-12 bg-[#FBF7F0]">
        <div className="w-full max-w-[440px] flex flex-col items-center">
          <Link
            href="/"
            className="mb-8 text-xl text-[#163328] tracking-tight hover:opacity-80 transition-opacity"
            style={{ fontFamily: "var(--font-serif)" }}
          >
            BookHub
          </Link>

          <div className="w-full bg-white p-6 lg:p-10 rounded-xl shadow-[0_4px_12px_rgba(35,35,35,0.05)] border border-[#e5e2e1]/50">
            <header className="mb-6 text-center">
              <h1
                className="text-3xl text-[#1b1c1c] mb-1"
                style={{ fontFamily: "var(--font-serif)" }}
              >
                Welcome back
              </h1>
              <p className="text-[#424844]">
                Log in to borrow and review your books.
              </p>
            </header>

            <form className="space-y-4" onSubmit={handleSubmit}>
              {error && (
                <p className="text-sm text-red-600 bg-red-50 border border-red-200 rounded-lg px-3 py-2">
                  {error}
                </p>
              )}

              <div className="space-y-1.5">
                <Label htmlFor="identifier" className="text-[#424844]">
                  Username or Email
                </Label>
                <Input
                  id="identifier"
                  name="identifier"
                  placeholder="e.g. reader@bookhub.com"
                  value={form.identifier}
                  onChange={handleChange}
                  required
                  className="h-11 rounded-lg border-[#c1c8c3] bg-[#f6f3f2] focus-visible:border-[#163328] focus-visible:ring-[#163328]/20"
                />
              </div>

              <div className="space-y-1.5">
                <div className="flex justify-between items-center">
                  <Label htmlFor="password" className="text-[#424844]">
                    Password
                  </Label>
                  <Link
                    href="#"
                    className="text-sm text-[#C9A227] hover:underline"
                  >
                    Forgot password?
                  </Link>
                </div>
                <div className="relative">
                  <Input
                    id="password"
                    name="password"
                    type={showPassword ? "text" : "password"}
                    placeholder="••••••••"
                    value={form.password}
                    onChange={handleChange}
                    required
                    className="h-11 rounded-lg border-[#c1c8c3] bg-[#f6f3f2] pr-10 focus-visible:border-[#163328] focus-visible:ring-[#163328]/20"
                  />
                  <button
                    type="button"
                    aria-label={showPassword ? "Hide password" : "Show password"}
                    onClick={() => setShowPassword(!showPassword)}
                    className="absolute right-3 top-1/2 -translate-y-1/2 text-[#727974] hover:text-[#163328] transition-colors"
                  >
                    {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
                  </button>
                </div>
              </div>

              <Button
                type="submit"
                disabled={loading}
                className="w-full h-11 bg-[#163328] hover:bg-[#1f3228] text-white uppercase tracking-wider rounded-lg"
              >
                {loading ? "Logging in..." : "Log in"}
              </Button>
            </form>

            <div className="relative my-6">
              <div className="absolute inset-0 flex items-center">
                <div className="w-full border-t border-[#e5e2e1]" />
              </div>
              <div className="relative flex justify-center text-xs uppercase tracking-widest">
                <span className="bg-white px-3 text-[#424844]">
                  or continue with
                </span>
              </div>
            </div>

            <Button
              type="button"
              variant="outline"
              disabled
              title="Coming soon"
              className="w-full h-11 rounded-lg border-[#c1c8c3] text-[#1b1c1c] opacity-60 cursor-not-allowed"
            >
              Google
            </Button>
          </div>

          <p className="mt-6 text-[#424844]">
            New to BookHub?{" "}
            <Link href="/auth/signup" className="text-[#C9A227] font-bold hover:underline">
              Create an account
            </Link>
          </p>

          <footer className="mt-8 text-xs text-[#727974]">
            © 2024 BookHub Digital Systems. All rights reserved.
          </footer>
        </div>
      </section>
    </main>
  );
}