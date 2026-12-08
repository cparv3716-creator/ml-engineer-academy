export interface LessonMeta {
  id: string;
  title: string;
  slug: string;
  level: "beginner" | "intermediate" | "advanced";
  estimatedMinutes: number;
  status: "published" | "draft";
  prerequisites: string[];
  path: string;
}
export interface Track {
  id: string;
  title: string;
  description: string;
  order: number;
  modules: {
    id: string;
    title: string;
    order: number;
    lessons: LessonMeta[];
  }[];
}
export interface Manifest {
  schemaVersion: "1.0.0";
  tracks: Track[];
}
export function adaptManifest(value: unknown): Manifest {
  if (!value || typeof value !== "object")
    throw new Error("Curriculum must be an object.");
  const m = value as Manifest;
  if (m.schemaVersion !== "1.0.0" || !Array.isArray(m.tracks))
    throw new Error("Unsupported curriculum schema.");
  const ids = new Set<string>();
  const str = (v: unknown) => typeof v === "string" && v.length > 0;
  for (const t of m.tracks) {
    if (
      !str(t.id) ||
      !str(t.title) ||
      typeof t.description !== "string" ||
      !Number.isFinite(t.order) ||
      !Array.isArray(t.modules)
    )
      throw new Error("Invalid track.");
    for (const mod of t.modules) {
      if (
        !str(mod.id) ||
        !str(mod.title) ||
        !Number.isFinite(mod.order) ||
        !Array.isArray(mod.lessons)
      )
        throw new Error("Invalid module.");
      for (const l of mod.lessons) {
        if (
          !str(l.id) ||
          ids.has(l.id) ||
          !str(l.title) ||
          !str(l.slug) ||
          !str(l.path) ||
          !["beginner", "intermediate", "advanced"].includes(l.level) ||
          !["published", "draft"].includes(l.status) ||
          !Number.isFinite(l.estimatedMinutes) ||
          l.estimatedMinutes <= 0 ||
          !Array.isArray(l.prerequisites) ||
          !l.prerequisites.every(str)
        )
          throw new Error("Invalid or duplicate lesson.");
        ids.add(l.id);
      }
    }
  }
  return {
    ...m,
    tracks: [...m.tracks]
      .sort((a, b) => a.order - b.order)
      .map((t) => ({
        ...t,
        modules: [...t.modules].sort((a, b) => a.order - b.order),
      })),
  };
}
export const catalog = [
  [
    "python",
    "Python Academy",
    "Write expressive, reliable Python.",
    "Foundations",
  ],
  [
    "libraries",
    "Python Libraries",
    "NumPy, Pandas, SciPy and the scientific stack.",
    "Foundations",
  ],
  [
    "mathematics",
    "Mathematics Lab",
    "Build intuition for the mathematics behind ML.",
    "Foundations",
  ],
  [
    "data-science",
    "Data Science Academy",
    "Turn raw data into useful decisions.",
    "Foundations",
  ],
  [
    "classical-ml",
    "Classical ML Academy",
    "Learn the algorithms that power predictions.",
    "Machine learning",
  ],
  [
    "deep-learning",
    "Deep Learning Academy",
    "From tensors to neural architectures.",
    "Machine learning",
  ],
  [
    "nlp",
    "NLP Academy",
    "Understand and model human language.",
    "Specializations",
  ],
  [
    "generative-ai",
    "Generative AI Academy",
    "LLMs, retrieval and evaluation.",
    "Specializations",
  ],
  [
    "computer-vision",
    "Computer Vision",
    "Teach machines to understand images.",
    "Specializations",
  ],
  [
    "time-series",
    "Time Series",
    "Model patterns across time.",
    "Specializations",
  ],
  [
    "recommendations",
    "Recommendation Systems",
    "Build relevant, personalized experiences.",
    "Specializations",
  ],
  [
    "mlops",
    "MLOps Academy",
    "Deploy, monitor and maintain ML systems.",
    "Engineering",
  ],
  ["deployment", "Deployment", "Serve models with confidence.", "Engineering"],
  [
    "system-design",
    "ML System Design",
    "Design systems from data to production.",
    "Engineering",
  ],
] as const;
const lesson = (id: string, title: string, minutes: number): LessonMeta => ({
  id,
  title,
  slug: id,
  level: "beginner",
  estimatedMinutes: minutes,
  status: "published",
  prerequisites: [],
  path: `lessons/demo/${id}.mdx`,
});
export const manifest = adaptManifest({
  schemaVersion: "1.0.0",
  tracks: [
    {
      id: "python",
      title: "Python Programming",
      description: "A practical foundation for your ML journey.",
      order: 1,
      modules: [
        {
          id: "python-basics",
          title: "Python essentials",
          order: 1,
          lessons: [
            lesson("python-variables", "Variables & data types", 20),
            lesson("python-functions", "Functions that do one thing well", 25),
          ],
        },
      ],
    },
    {
      id: "classical-ml",
      title: "Classical Machine Learning",
      description: "Understand predictions, one experiment at a time.",
      order: 2,
      modules: [
        {
          id: "regression",
          title: "Supervised learning",
          order: 1,
          lessons: [
            lesson(
              "linear-regression",
              "Linear regression from first principles",
              35,
            ),
          ],
        },
      ],
    },
  ],
});
export const lessons = manifest.tracks.flatMap((t) =>
  t.modules.flatMap((m) => m.lessons),
);
export const lessonSections = [
  "Introduction",
  "Learning objectives",
  "Prerequisites",
  "Simple explanation",
  "Technical theory",
  "Intuition",
  "Mathematical formulation",
  "Mathematical derivation",
  "Solved numerical example",
  "Python implementation from scratch",
  "Professional library implementation",
  "Interactive visualization",
  "Real-world application",
  "Advantages",
  "Limitations",
  "Common mistakes",
  "Algorithm comparisons",
  "Exercises",
  "Quiz",
  "Interview questions",
  "Revision summary",
];
export function lessonBody(id: string): string {
  if (id === "linear-regression")
    return `## Introduction\nLinear regression models a numeric outcome as a weighted sum of inputs. This demonstration uses a single feature.\n## Learning objectives\n- Interpret slope and intercept.\n- Calculate mean squared error.\n- Fit and evaluate a baseline.\n## Prerequisites\nPython functions, averages and basic algebra.\n## Simple explanation\nA line predicts a value from an input. Training finds the line that minimizes prediction errors.\n## Technical theory\nOrdinary least squares minimizes squared residuals. Independent errors and a well-specified mean relationship make inference more reliable.\n## Intuition\nEach residual measures the vertical distance between a point and the line. Large errors count more because they are squared.\n## Mathematical formulation\n$$\\hat y_i = w x_i + b, \\qquad L=\\frac{1}{n}\\sum_{i=1}^{n}(\\hat y_i-y_i)^2$$\n## Mathematical derivation\nDifferentiate the loss with respect to the slope and intercept, then set both derivatives to zero. For nonconstant inputs:\n$$w=\\frac{\\sum_i(x_i-\\bar x)(y_i-\\bar y)}{\\sum_i(x_i-\\bar x)^2}, \\qquad b=\\bar y-w\\bar x$$\n## Solved numerical example\nFor x = [1, 2, 3] and y = [2, 4, 6], the means are 2 and 4. The numerator is 4, the denominator is 2, so w = 2 and b = 0. MSE is zero.\n## Python implementation from scratch\n\x60\x60\x60python\nx, y = [1, 2, 3], [2, 4, 6]\nxm, ym = sum(x)/len(x), sum(y)/len(y)\nw = sum((a-xm)*(b-ym) for a,b in zip(x,y)) / sum((a-xm)**2 for a in x)\nb = ym - w*xm\nprint(w, b)\n\x60\x60\x60\n## Professional library implementation\n\x60\x60\x60python\nfrom sklearn.linear_model import LinearRegression\nmodel = LinearRegression().fit([[1], [2], [3]], [2, 4, 6])\nprint(model.predict([[4]]))\n\x60\x60\x60\n## Interactive visualization\nOpen the Visualization Lab and change the slope and intercept to inspect the error.\n## Real-world application\nPredict delivery time from distance as a baseline before trying a more complex model.\n## Advantages\nFast, interpretable and useful as a baseline.\n## Limitations\nSensitive to outliers; a line cannot represent arbitrary nonlinear relationships. Correlation is not causation.\n## Common mistakes\n- Fitting preprocessing on the test set.\n- Evaluating on training data alone.\n- Ignoring residual structure.\n## Algorithm comparisons\n| Model | Strength | Tradeoff |\n|---|---|---|\n| Linear regression | Interpretability | Linear mean assumption |\n| Decision tree | Nonlinear interactions | High variance |\n## Exercises\n1. Change the last target to 8 and refit.\n2. Calculate the residuals and MSE.\n3. Explain why a held-out test set matters.\n## Quiz\nUse the assessment below to check your understanding.\n## Interview questions\nWhy does multicollinearity make individual coefficients unstable? How would you detect heteroscedasticity?\n## Revision summary\nFit a baseline, inspect residuals and evaluate on unseen data.`;
  const functions = id === "python-functions";
  return `## Introduction\n${functions ? "Functions give a name to reusable behavior." : "Variables associate names with Python objects."}\n## Learning objectives\n- ${functions ? "Define and call a function." : "Assign values and inspect their types."}\n- Explain the output of a short Python program.\n## Prerequisites\nBasic familiarity with running Python.\n## Simple explanation\n${functions ? "A function receives inputs and returns a result." : "A name points to a value. Reassignment changes what the name points to."}\n## Technical theory\n${functions ? "Arguments are passed by assignment. Mutable arguments can be modified inside a function." : "Python is dynamically typed. Objects have types; a name can refer to different objects over time."}\n## Intuition\n${functions ? "Think of a function as a small, testable transformation." : "Think of names as labels attached to objects."}\n## Mathematical formulation\n$$f(x)=2x+1$$\n## Mathematical derivation\nFor x = 3, substitute into the expression: 2 × 3 + 1 = 7.\n## Solved numerical example\nInput 3 produces output 7. Input 0 produces output 1.\n## Python implementation from scratch\n\x60\x60\x60python\ndef transform(x):\n    return 2 * x + 1\n\nvalue = 3\nprint(transform(value))\nprint(type(value).__name__)\n\x60\x60\x60\n## Professional library implementation\n\x60\x60\x60python\nimport numpy as np\nvalues = np.array([0, 1, 3])\nprint(2 * values + 1)\n\x60\x60\x60\n## Interactive visualization\nUse the linear regression lab with slope 2 and intercept 1 to visualize this transformation.\n## Real-world application\nTransform a numeric feature consistently before training and prediction.\n## Advantages\nReadable operations and reusable transformations simplify debugging.\n## Limitations\nDynamic types require careful validation at system boundaries.\n## Common mistakes\nConfusing assignment (=) with equality (==), and relying on mutable default arguments.\n## Algorithm comparisons\n| Approach | Best for |\n|---|---|\n| Python function | Small reusable transformations |\n| NumPy vectorization | Operations over large arrays |\n## Exercises\nWrite a function that converts Celsius to Fahrenheit. Try zero and a negative input.\n## Quiz\nUse the assessment below.\n## Interview questions\nWhat happens when two names refer to the same list?\n## Revision summary\nUse descriptive names, small functions and explicit return values.`;
}
