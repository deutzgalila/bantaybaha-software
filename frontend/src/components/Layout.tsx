import type { ReactNode } from "react";
import { Footer } from "./Footer";
import { Header } from "./Header";
import { SimulationBanner } from "./SimulationBanner";

export function Layout({ children }: { children: ReactNode }) {
  return (
    <div className="flex min-h-screen flex-col">
      <SimulationBanner />
      <Header />
      <main className="flex-1">{children}</main>
      <Footer />
    </div>
  );
}
