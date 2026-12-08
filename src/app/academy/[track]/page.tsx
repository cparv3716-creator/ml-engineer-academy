import { notFound } from "next/navigation";
import { catalog } from "@/lib/curriculum";
import { Academies } from "@/components/learning";
export function generateStaticParams() {
  return catalog.map((c) => ({ track: c[0] }));
}
export default async function Page({
  params,
}: {
  params: Promise<{ track: string }>;
}) {
  const { track } = await params;
  if (!catalog.some((c) => c[0] === track)) notFound();
  return <Academies trackId={track} />;
}
