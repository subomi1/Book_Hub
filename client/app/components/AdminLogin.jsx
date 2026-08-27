"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { Eye, EyeOff, ShieldCheck, AlertCircle } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function AdminLogin() {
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
        throw new Error(data.error || "Invalid credentials.");
      }

      if (!data.user?.is_staff) {
        setError("This account does not have admin access.");
        return;
      }

      localStorage.setItem("accessToken", data.access);
      localStorage.setItem("refreshToken", data.refresh);
      localStorage.setItem("user", JSON.stringify(data.user));

      router.push("/admin/books");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#FBF7F0] flex flex-col items-center">
      <header className="w-full h-16 flex justify-center items-center px-6 shrink-0">
        <h1
          className="text-2xl text-[#163328]"
          style={{ fontFamily: "var(--font-serif)" }}
        >
          Admin Portal
        </h1>
      </header>

      <main className="flex-1 w-full flex flex-col items-center justify-center px-4 py-12">
        <div className="mb-6 flex items-center gap-1.5 px-3 py-1.5 bg-[#2d4a3e]/10 rounded-full">
          <ShieldCheck size={18} className="text-[#163328]" />
          <span className="text-sm font-semibold text-[#163328]">
            Staff Access
          </span>
        </div>

        <div className="w-full max-w-[400px] bg-white border border-[#e5e2e1] rounded-lg p-8 shadow-[0_12px_24px_-10px_rgba(35,35,35,0.05)]">
          <div className="mb-8">
            <h2
              className="text-2xl text-[#1b1c1c] mb-1"
              style={{ fontFamily: "var(--font-serif)" }}
            >
              Admin Sign In
            </h2>
            <p className="text-[#424844]">
              Restricted access — BookHub staff only.
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="space-y-1.5">
              <Label htmlFor="identifier">Username or Email</Label>
              <Input
                id="identifier"
                name="identifier"
                placeholder="e.g. j.smith@bookhub.com"
                value={form.identifier}
                onChange={handleChange}
                required
                className="h-12 rounded-lg border-[#c1c8c3] bg-[#f6f3f2] focus-visible:border-[#163328] focus-visible:ring-[#163328]/20"
              />
            </div>

            <div className="space-y-1.5">
              <Label htmlFor="password">Password</Label>
              <div className="relative">
                <Input
                  id="password"
                  name="password"
                  type={showPassword ? "text" : "password"}
                  placeholder="••••••••"
                  value={form.password}
                  onChange={handleChange}
                  required
                  className="h-12 rounded-lg border-[#c1c8c3] bg-[#f6f3f2] pr-10 focus-visible:border-[#163328] focus-visible:ring-[#163328]/20"
                />
                <button
                  type="button"
                  aria-label={showPassword ? "Hide password" : "Show password"}
                  onClick={() => setShowPassword(!showPassword)}
                  className="absolute right-4 top-1/2 -translate-y-1/2 text-[#424844] hover:text-[#163328] transition-colors"
                >
                  {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
                </button>
              </div>
            </div>

            <Button
              type="submit"
              disabled={loading}
              className="w-full h-12 bg-[#163328] hover:bg-[#1f3228] text-white rounded-lg flex items-center justify-center gap-2"
            >
              {loading ? "Signing in..." : "Sign in"}
            </Button>

            {error && (
              <div className="flex items-center gap-2 py-2.5 px-4 bg-red-50 rounded-lg">
                <AlertCircle size={20} className="text-red-600 shrink-0" />
                <p className="text-sm text-red-600">{error}</p>
              </div>
            )}
          </form>
        </div>

        <div className="mt-8">
          <Link
            href="/auth/login"
            className="text-sm text-[#424844] hover:text-[#163328] underline decoration-[#c1c8c3] underline-offset-4 transition-colors"
          >
            Not staff? Go to member login
          </Link>
        </div>
      </main>

      <footer className="w-full py-6 px-6 border-t border-[#e5e2e1] bg-[#f6f3f2] flex flex-col md:flex-row justify-between items-center gap-3 shrink-0">
        <p className="text-sm text-[#424844]">
          © 2024 Library Management System. All rights reserved.
        </p>
        <div className="flex gap-6">
          <a href="#" className="text-sm text-[#424844] hover:text-[#163328] transition-colors">
            Security Policy
          </a>
          <a href="#" className="text-sm text-[#424844] hover:text-[#163328] transition-colors">
            Technical Support
          </a>
        </div>
      </footer>
    </div>
  );
}