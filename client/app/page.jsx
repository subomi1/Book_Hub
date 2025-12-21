import Image from "next/image";
import FormManipulation from "./components/FormManipulation";

          // colors: {
          //   "primary": "#E27D60",
          //   "background-light": "#FAF3E0",
          //   "background-dark": "#162111",
          //   "text-light": "#4A4A4A",
          //   "text-dark": "#e5e7eb",
          //   "border-light": "#D3D3D3",
          //   "border-dark": "#4b5563"
          // },

export default function Home() {
  return (
    <div className="w-full flex h-screen bg-[#f8f4e9]">
      <div className="w-1/2 h-screen relative">
        <Image
          src="/loginPageImg.png"
          alt="Login Image"
          className="rounded-r-2xl"
          fill
        />
      </div>

      <div className="w-1/2 bg-[#f8f4e9]">
        <FormManipulation />
      </div>
    </div>
  );
}
