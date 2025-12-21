"use client";
import { useState } from "react";
import Link from "next/link";
import Login from "./login";
import SignUp from "./SignUp";

export default function FormManipulation() {
  const [formType, setFormType] = useState("login");
  return (
    <div className="w-full h-screen flex flex-col justify-center items-center">
      {formType === "login" ? <Login /> : <SignUp />}
      <p className="flex gap-2">
        <span>{formType === "login" ? "Don't have an account" : "Already have an account"}</span> <span><Link href={`/${formType}`}>{formType === "login" ? "Sign Up" : "Log In"}</Link></span>
      </p>
    </div>
  );
}
