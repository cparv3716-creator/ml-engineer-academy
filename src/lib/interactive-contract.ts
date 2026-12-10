export interface DerivationStep {
  latex: string;
  explanation: string;
}
export interface WalkthroughStep {
  lineStart: number;
  lineEnd: number;
  explanation: string;
}
export type InteractionBlock =
  | { id: string; kind: "derivation"; title: string; steps: DerivationStep[] }
  | {
      id: string;
      kind: "codeWalkthrough";
      title: string;
      fenceIndex: number;
      steps: WalkthroughStep[];
    }
  | {
      id: string;
      kind: "experiment";
      title: string;
      preset: ExperimentId;
      instructions: string;
    }
  | {
      id: string;
      kind: "knowledgeCheck";
      prompt: string;
      options: string[];
      correctIndex: number;
      explanation: string;
    };
export interface LessonInteractions {
  schemaVersion: "1.0.0";
  lessonId: string;
  blocks: InteractionBlock[];
}
export interface CodeFence {
  index: number;
  language: string;
  source: string;
  offset: number;
}
export interface LessonQuestion {
  id: string;
  lesson: string;
  type: "mcq" | "output-prediction" | "coding" | "debugging" | "mathematical";
  prompt: string;
  answer: string;
  explanation: string;
  options?: string[];
  correctOption?: number;
  learningObjective: string;
}
export const customExperimentIds = [
  "activation-functions",
  "learning-rate",
  "single-neuron",
  "variable-loop-tracing",
  "list-operations",
  "numpy-broadcasting",
  "dataframe-filtering",
  "groupby-aggregation",
  "sql-operations",
  "functions-derivatives",
  "vector-operations",
  "matrix-transformations",
  "probability-distributions",
  "sampling",
  "central-limit-theorem",
  "tokenization",
  "embedding-similarity",
  "chunking",
  "retrieval-ranking",
] as const;
export const existingExperimentMap = {
  "linear-regression": "Linear regression",
  "gradient-descent": "Gradient descent",
  "logistic-regression": "Sigmoid",
  "loss-functions": "Loss functions",
  softmax: "Softmax",
  "bias-variance": "Bias–variance",
  "ridge-lasso": "Ridge vs Lasso",
  knn: "KNN",
  "k-means": "K-Means",
  pca: "PCA",
  "decision-trees": "Decision trees",
  entropy: "Entropy",
  "information-gain": "Information gain",
  "random-forest": "Random forest",
  svm: "SVM",
  "confusion-matrix": "Confusion matrix",
  "roc-curve": "ROC curve",
  "precision-recall": "Precision–recall",
  "forward-propagation": "Neural networks",
  backpropagation: "Backpropagation",
  convolution: "CNN convolution",
  attention: "Attention",
  "transformer-architecture": "Transformer architecture",
} as const;
export type ExperimentId =
  (typeof customExperimentIds)[number] | keyof typeof existingExperimentMap;
export const experimentIds: readonly string[] = [
  ...customExperimentIds,
  ...Object.keys(existingExperimentMap),
];
const object = (v: unknown): v is Record<string, unknown> =>
  !!v && typeof v === "object" && !Array.isArray(v);
const text = (v: unknown, max = 4000): v is string =>
  typeof v === "string" && !!v.trim() && v.length <= max;
const integer = (v: unknown, min = 0): v is number =>
  typeof v === "number" && Number.isInteger(v) && v >= min;
const exact = (v: Record<string, unknown>, keys: string[]) => {
  if (
    Object.keys(v).length !== keys.length ||
    Object.keys(v).some((k) => !keys.includes(k))
  )
    throw Error("Unknown or missing interaction field.");
};
export function validateInteractions(
  value: unknown,
  lessonId: string,
  fences: CodeFence[],
): LessonInteractions {
  if (!object(value)) throw Error("Interaction document must be an object.");
  exact(value, ["schemaVersion", "lessonId", "blocks"]);
  if (
    value.schemaVersion !== "1.0.0" ||
    value.lessonId !== lessonId ||
    !Array.isArray(value.blocks) ||
    value.blocks.length > 40
  )
    throw Error("Invalid interaction version, lesson or blocks.");
  const ids = new Set<string>(),
    walks = new Set<number>();
  for (const b of value.blocks) {
    if (
      !object(b) ||
      !text(b.id, 100) ||
      !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(b.id) ||
      ids.has(b.id)
    )
      throw Error("Invalid or duplicate interaction ID.");
    ids.add(b.id);
    if (b.kind === "derivation") {
      exact(b, ["id", "kind", "title", "steps"]);
      if (
        !text(b.title, 200) ||
        !Array.isArray(b.steps) ||
        !b.steps.length ||
        b.steps.length > 40
      )
        throw Error("Invalid derivation.");
      for (const s of b.steps) {
        if (!object(s)) throw Error("Invalid derivation step.");
        exact(s, ["latex", "explanation"]);
        if (!text(s.latex) || !text(s.explanation))
          throw Error("Invalid derivation text.");
      }
    } else if (b.kind === "codeWalkthrough") {
      exact(b, ["id", "kind", "title", "fenceIndex", "steps"]);
      const fence = fences.find((f) => f.index === b.fenceIndex);
      if (
        !text(b.title, 200) ||
        !integer(b.fenceIndex) ||
        !fence ||
        walks.has(b.fenceIndex) ||
        !Array.isArray(b.steps) ||
        !b.steps.length ||
        b.steps.length > 40
      )
        throw Error("Invalid walkthrough reference.");
      walks.add(b.fenceIndex);
      for (const s of b.steps) {
        if (!object(s)) throw Error("Invalid walkthrough step.");
        exact(s, ["lineStart", "lineEnd", "explanation"]);
        if (
          !integer(s.lineStart, 1) ||
          !integer(s.lineEnd, s.lineStart) ||
          s.lineEnd > fence.source.split("\n").length ||
          !text(s.explanation)
        )
          throw Error("Walkthrough line range is outside its fence.");
      }
    } else if (b.kind === "experiment") {
      exact(b, ["id", "kind", "title", "preset", "instructions"]);
      if (
        !text(b.title, 200) ||
        typeof b.preset !== "string" ||
        !experimentIds.includes(b.preset) ||
        !text(b.instructions)
      )
        throw Error("Unregistered experiment or invalid instructions.");
    } else if (b.kind === "knowledgeCheck") {
      exact(b, [
        "id",
        "kind",
        "prompt",
        "options",
        "correctIndex",
        "explanation",
      ]);
      if (
        !text(b.prompt) ||
        !Array.isArray(b.options) ||
        b.options.length < 2 ||
        b.options.length > 8 ||
        !b.options.every((o) => text(o, 1000)) ||
        new Set(b.options).size !== b.options.length ||
        !integer(b.correctIndex) ||
        b.correctIndex >= b.options.length ||
        !text(b.explanation)
      )
        throw Error("Invalid knowledge check.");
    } else throw Error("Unregistered interaction kind.");
  }
  return value as unknown as LessonInteractions;
}
