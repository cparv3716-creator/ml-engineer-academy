import { notFound } from "next/navigation";
import { publishedQuestionBank } from "@/lib/lesson-interactions.server";
import { AssessmentBrowser } from "@/components/interactive/assessment-browser";
import { Academies, Roadmap, Assessments } from "@/components/learning";
import { Studio } from "@/components/studio";
import { Notebook } from "@/components/notebook";
import { Datasets } from "@/components/datasets";
import { Visualizations } from "@/components/visualizations";
import { labNames, type LabName } from "@/lib/labs";
import {
  Projects,
  ProgressPage,
  Revision,
  Knowledge,
  Tutor,
} from "@/components/toolkit";
const routes: Record<string, React.ReactNode> = {
  academy: <Academies />,
  roadmap: <Roadmap />,
  studio: <Studio />,
  notebook: <Notebook />,
  datasets: <Datasets />,
  visualizations: <Visualizations />,
  projects: <Projects />,
  progress: <ProgressPage />,
  revision: <Revision />,
  knowledge: <Knowledge />,
  interview: <Knowledge interview />,
  tutor: <Tutor />,
  assessments: <Assessments />,
  "python-playground": <Studio initialLanguage="python" />,
  "sql-playground": <Studio initialLanguage="sql" />,
};
export function generateStaticParams() {
  return Object.keys(routes).map((section) => ({ section }));
}
export default async function Page({
  params,
  searchParams,
}: {
  params: Promise<{ section: string }>;
  searchParams: Promise<{ lab?: string }>;
}) {
  const { section } = await params;
  if (section === "assessments")
    return <AssessmentBrowser questions={await publishedQuestionBank()} />;
  if (section === "visualizations") {
    const { lab } = await searchParams;
    return (
      <Visualizations
        key={lab}
        initialName={
          labNames.includes(lab as LabName)
            ? (lab as LabName)
            : "Linear regression"
        }
      />
    );
  }
  return routes[section] || notFound();
}
