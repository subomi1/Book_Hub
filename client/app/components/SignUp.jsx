"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import Image from "next/image";
import Link from "next/link";
import { Eye, EyeOff, Camera } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function SignUp() {
  const router = useRouter();

  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [profilePicture, setProfilePicture] = useState(null);

  const previewImage = profilePicture
    ? URL.createObjectURL(profilePicture)
    : null;

  const [form, setForm] = useState({
    full_name: "",
    username: "",
    email: "",
    password: "",
    confirm_password: "",
    phone_number: "",
    bio: "",
  });

  const handleChange = (e) => {
    setForm((prev) => ({
      ...prev,
      [e.target.name]: e.target.value,
    }));
  };

  const handleImageChange = (e) => {
    if (e.target.files.length > 0) {
      setProfilePicture(e.target.files[0]);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    setError("");

    if (form.password !== form.confirm_password) {
      setError("Passwords do not match.");
      return;
    }

    setLoading(true);

    try {
      const formData = new FormData();

      formData.append("fullname", form.full_name);
      formData.append("username", form.username);
      formData.append("email", form.email);
      formData.append("password1", form.password);
      formData.append("password2", form.confirm_password);
      formData.append("phone", form.phone_number);
      formData.append("bio", form.bio);

      if (profilePicture) {
        formData.append("avatar", profilePicture);
      }

      const res = await fetch(`${API_URL}/auth/register/`, {
        method: "POST",
        body: formData,
      });

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data.error || "Unable to create account.");
      }

      router.push("/auth/login");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="flex min-h-screen w-full">
      {/* LEFT */}

      <section className="hidden md:block md:w-1/2 relative overflow-hidden">
        <Image
          src="/bookHubLogin.webp"
          alt="Library"
          fill
          priority
          className="object-cover"
        />

        <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-black/20 to-transparent" />

        <div className="absolute bottom-12 left-12 right-12">
          <h2
            className="text-white text-5xl drop-shadow-lg"
            style={{ fontFamily: "var(--font-serif)" }}
          >
            Your next chapter
            <br />
            starts here.
          </h2>

          <div className="mt-5 h-1 w-12 rounded-full bg-[#C9A227]" />
        </div>
      </section>

      {/* RIGHT */}

      <section className="w-full md:w-1/2 bg-[#FBF7F0] flex justify-center items-center p-6 lg:p-12 overflow-y-auto">
        <div className="w-full max-w-[540px]">
          <Link
            href="/"
            className="block text-center mb-8 text-xl text-[#163328]"
            style={{ fontFamily: "var(--font-serif)" }}
          >
            BookHub
          </Link>

          <div className="bg-white rounded-xl border border-[#e5e2e1]/50 shadow-[0_4px_12px_rgba(35,35,35,0.05)] p-6 lg:p-10">
            <header className="text-center mb-8">
              <h1
                className="text-3xl text-[#1b1c1c]"
                style={{ fontFamily: "var(--font-serif)" }}
              >
                Create your account
              </h1>

              <p className="mt-2 text-[#424844]">
                Join BookHub and start borrowing today.
              </p>
            </header>

            <form onSubmit={handleSubmit} className="space-y-5">
              {error && (
                <div className="rounded-lg border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-600">
                  {error}
                </div>
              )}

              {/* PROFILE */}

              <div className="flex items-center gap-4 border-b border-[#e5e2e1] pb-6">
                <label
                  htmlFor="profile"
                  className="relative h-20 w-20 rounded-full border-2 border-dashed border-[#c1c8c3] overflow-hidden cursor-pointer hover:border-[#163328] transition-colors flex items-center justify-center"
                >
                  {profilePicture ? (
                    <Image
                      src={previewImage}
                      alt="Profile"
                      fill
                      className="object-cover"
                    />
                  ) : (
                    <Camera size={30} className="text-[#727974]" />
                  )}
                </label>

                <input
                  id="profile"
                  hidden
                  type="file"
                  accept="image/*"
                  onChange={handleImageChange}
                />

                <div>
                  <h3 className="font-semibold">Profile Picture</h3>

                  <p className="text-sm text-[#727974]">
                    Upload a profile picture
                  </p>
                </div>
              </div>

              {/* FULL NAME */}

              <div className="space-y-1.5">
                <Label htmlFor="full_name">Full Name</Label>

                <Input
                  id="full_name"
                  name="full_name"
                  value={form.full_name}
                  onChange={handleChange}
                  placeholder="John Doe"
                  required
                  className="h-11 rounded-lg border-[#c1c8c3] bg-[#f6f3f2]"
                />
              </div>

              {/* USERNAME + EMAIL */}

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="space-y-1.5">
                  <Label htmlFor="username">Username</Label>

                  <Input
                    id="username"
                    name="username"
                    value={form.username}
                    onChange={handleChange}
                    placeholder="john_doe"
                    required
                    className="h-11 rounded-lg border-[#c1c8c3] bg-[#f6f3f2]"
                  />
                </div>

                <div className="space-y-1.5">
                  <Label htmlFor="email">Email</Label>

                  <Input
                    id="email"
                    name="email"
                    type="email"
                    value={form.email}
                    onChange={handleChange}
                    placeholder="john@example.com"
                    required
                    className="h-11 rounded-lg border-[#c1c8c3] bg-[#f6f3f2]"
                  />
                </div>
              </div>

              {/* PASSWORDS */}

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="space-y-1.5">
                  <Label htmlFor="password">Password</Label>

                  <div className="relative">
                    <Input
                      id="password"
                      name="password"
                      type={showPassword ? "text" : "password"}
                      value={form.password}
                      onChange={handleChange}
                      placeholder="••••••••"
                      required
                      className="h-11 rounded-lg border-[#c1c8c3] bg-[#f6f3f2] pr-10"
                    />

                    <button
                      type="button"
                      onClick={() => setShowPassword(!showPassword)}
                      className="absolute right-3 top-1/2 -translate-y-1/2 text-[#727974]"
                    >
                      {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
                    </button>
                  </div>
                </div>
                <div className="space-y-1.5">
                  <Label htmlFor="confirm_password">Confirm Password</Label>

                  <div className="relative">
                    <Input
                      id="confirm_password"
                      name="confirm_password"
                      type={showConfirmPassword ? "text" : "password"}
                      value={form.confirm_password}
                      onChange={handleChange}
                      placeholder="••••••••"
                      required
                      className="h-11 rounded-lg border-[#c1c8c3] bg-[#f6f3f2] pr-10"
                    />

                    <button
                      type="button"
                      onClick={() =>
                        setShowConfirmPassword(!showConfirmPassword)
                      }
                      className="absolute right-3 top-1/2 -translate-y-1/2 text-[#727974]"
                    >
                      {showConfirmPassword ? (
                        <EyeOff size={18} />
                      ) : (
                        <Eye size={18} />
                      )}
                    </button>
                  </div>
                </div>
              </div>

              {/* PHONE */}

              <div className="space-y-1.5">
                <Label htmlFor="phone_number">
                  Phone Number
                  <span className="ml-1 font-normal text-[#727974]">
                    (Optional)
                  </span>
                </Label>

                <Input
                  id="phone_number"
                  name="phone_number"
                  type="tel"
                  value={form.phone_number}
                  onChange={handleChange}
                  placeholder="+234 800 000 0000"
                  className="h-11 rounded-lg border-[#c1c8c3] bg-[#f6f3f2]"
                />
              </div>

              {/* BIO */}

              <div className="space-y-1.5">
                <Label htmlFor="bio">
                  Bio
                  <span className="ml-1 font-normal text-[#727974]">
                    (Optional)
                  </span>
                </Label>

                <textarea
                  id="bio"
                  name="bio"
                  rows="3"
                  value={form.bio}
                  onChange={handleChange}
                  placeholder="Tell us about your favourite genres..."
                  className="w-full rounded-lg border border-[#c1c8c3] bg-[#f6f3f2] px-3 py-2 text-sm resize-none focus:outline-none focus:ring-2 focus:ring-[#163328]/20 focus:border-[#163328]"
                />
              </div>

              <Button
                type="submit"
                disabled={loading}
                className="w-full h-11 rounded-lg bg-[#163328] hover:bg-[#1f3228] text-white uppercase tracking-wider"
              >
                {loading ? "Creating Account..." : "Create Account"}
              </Button>
            </form>
          </div>

          <p className="mt-6 text-center text-[#424844]">
            Already have an account?{" "}
            <Link
              href="/auth/login"
              className="font-bold text-[#C9A227] hover:underline"
            >
              Log in
            </Link>
          </p>

          <footer className="mt-8 text-center text-xs text-[#727974]">
            © 2024 BookHub Digital Systems. All rights reserved.
          </footer>
        </div>
      </section>
    </main>
  );
}
