"use client";
import { useState } from "react";
import Image from "next/image";
import { Eye, EyeOff } from "lucide-react";
import Link from "next/link";

import { Button } from "@/components/ui/button";
import { ButtonGroup } from "@/components/ui/button-group";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

export default function Login() {
  const [hidden, setHidden] = useState(false);
  return (
    <form action="" className="w-[60%] flex flex-col justify-center p-6">
      <h1 className="text-[#4A4A4A] dark:text-text-dark tracking-tight text-3xl font-bold text-center mb-10">
        Welcome Readers!
      </h1>
      <Label htmlFor="usernameoremail" className="mb-3">
        Username or Email
      </Label>
      <Input
        placeholder="Enter Your Password"
        id="usernameoremail"
        className="w-full h-12 rounded-2xl px-4 placeholder:text-[#D3D3D3] mb-4"
      />

      <div className="relative mb-4">
        <Label htmlFor="password" className="mb-3">
          Password
        </Label>
        <ButtonGroup className="w-full mb-2">
          <Input
            placeholder="Enter Your Password"
            id="password"
            className="h-12 rounded-2xl px-4 placeholder:text-[#D3D3D3]"
          />
          <Button
            type="button"
            variant="outline"
            aria-label="view"
            className="cursor-pointer h-12 px-4 rounded-r-2xl flex justify-center items-center bg-transparent"
            onClick={() => setHidden(!hidden)}
          >
            {hidden ? <EyeOff /> : <Eye />}
          </Button>
        </ButtonGroup>
        <Link href="/">Forgot Password?</Link>
      </div>
      <button className="py-3 bg-[#E27D60] rounded-2xl text-white font-bold cursor-pointer mb-4" >
        Log In
      </button>
      <div class="flex items-center justify-center mb-4">
        <hr class="w-full border-border-light dark:border-border-dark" />
        <span class="px-2 text-sm text-text-light dark:text-text-dark">or</span>
        <hr class="w-full border-border-light dark:border-border-dark" />
      </div>
      <button className="py-3 bg-white rounded-2xl font-medium cursor-pointer mb-4 text-[#4A4A4A] flex justify-center items-center gap-2" type="button">
        <Image src="/svgGoogle.svg" alt="Google" width={24} height={24} />{" "}
        <span>Log in with Google</span>
      </button>
    </form>
  );
}
