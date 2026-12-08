"use client";
import { Button } from "@/components/ui/button";
export default function ErrorPage({
  reset,
}: {
  error: Error;
  reset: () => void;
}) {
  return (
    <section className="empty panel">
      <h1>This page needs a fresh start.</h1>
      <p>Your saved learning progress stays on this device.</p>
      <Button onClick={reset}>Try again</Button>
    </section>
  );
}
