import { notFound, redirect } from "next/navigation";
import { lessons, findPublishedLesson } from "@/lib/curriculum";
import { resolveLessonContent } from "@/lib/lesson-content.server";
import { Lesson } from "@/components/learning";
export function generateStaticParams() {
  return lessons.map((l) => ({ slug: l.slug }));
}
export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const lesson = findPublishedLesson(slug);
  if (!lesson) notFound();
  if (slug !== lesson.slug) redirect("/lessons/" + lesson.slug);
  const content = await resolveLessonContent(lesson.id);
  if (!content) notFound();
  return <Lesson lesson={lesson} content={content} />;
}
