import type { Data } from "plotly.js";
import {
  existingExperimentMap,
  type ExperimentId,
} from "./interactive-contract";
import { computeLab, type LabName, type LabResult } from "./labs";
export interface Control {
  disabled?: boolean;
  label: string;
  min: number;
  max: number;
  step: number;
  initial: number;
}
const control = (
  label: string,
  min = -4,
  max = 4,
  step = 0.1,
  initial = 1,
): Control => ({ label, min, max, step, initial });
export const experimentControls: Record<string, [Control, Control]> = {
  "activation-functions": [
    control("Activation: 0 sigmoid, 1 ReLU, 2 tanh, 3 softplus", 0, 3, 1, 0),
    control("Input shift", -4, 4, 0.1, 0),
  ],
  "learning-rate": [
    control("Learning rate", 0.01, 1.2, 0.01, 0.1),
    control("Initial weight", -4, 4, 0.1, 0),
  ],
  "loss-functions": [
    control("Huber threshold magnitude"),
    control("Reference residual", -4, 4, 0.1, 0),
  ],
  softmax: [control("Class A logit"), control("Class B logit", -4, 4, 0.1, 0)],
  "bias-variance": [
    control("Illustrative bias-decay control"),
    control("Noise control: |B| / 10", -4, 4, 0.1, 0),
  ],
  "ridge-lasso": [
    control("Penalty magnitude"),
    control("Unregularized coefficient", -4, 4, 0.1, 0),
  ],
  knn: [
    control("Neighbor-count control", -4, 4, 0.5, 0),
    control("Query horizontal coordinate", -4, 4, 0.1, 0),
  ],
  "k-means": [
    control("Cluster-count control", -1, 2, 1, 0),
    control("Iteration-count control", -4, 4, 1, 0),
  ],
  pca: [
    control("Projection angle offset", -4, 4, 0.1, 0),
    { ...control("Not used in this model", 0, 1, 1, 0), disabled: true },
  ],
  "decision-trees": [
    { ...control("Not used in this model", 0, 1, 1, 0), disabled: true },
    control("Split threshold", -4, 4, 0.1, 0),
  ],
  "information-gain": [
    { ...control("Not used in this model", 0, 1, 1, 0), disabled: true },
    control("Split threshold", -4, 4, 0.1, 0),
  ],
  entropy: [
    control("Probability control: (A + 4) / 8", -4, 4, 0.1, 0),
    { ...control("Not used in this model", 0, 1, 1, 0), disabled: true },
  ],
  "random-forest": [
    control("Number-of-stumps control", -4, 4, 0.5, 0),
    control("Central split", -4, 4, 0.1, 0),
  ],
  svm: [
    control("Margin scale magnitude"),
    control("Boundary intercept", -4, 4, 0.1, 0),
  ],
  "confusion-matrix": [
    control("Threshold control: (A + 4) / 8", -4, 4, 0.1, 0),
    control("Score shift control: B × 0.03", -4, 4, 0.1, 0),
  ],
  "roc-curve": [
    control("Threshold control: (A + 4) / 8", -4, 4, 0.1, 0),
    control("Score shift control: B × 0.03", -4, 4, 0.1, 0),
  ],
  "precision-recall": [
    control("Threshold control: (A + 4) / 8", -4, 4, 0.1, 0),
    control("Score shift control: B × 0.03", -4, 4, 0.1, 0),
  ],
  "forward-propagation": [
    control("Neuron weight"),
    control("Neuron bias", -4, 4, 0.1, 0),
  ],
  backpropagation: [
    control("Neuron weight"),
    control("Neuron bias", -4, 4, 0.1, 0),
  ],
  convolution: [
    control("Edge-kernel strength"),
    control("Stride switch: 0 means 1, 1 means 2", 0, 1, 1, 0),
  ],
  attention: [
    control("First query: second component × 2"),
    control("Fourth query: first component × 2", -4, 4, 0.1, 0),
  ],
  "transformer-architecture": [
    control("First query: second component × 2"),
    control("Fourth query: first component × 2", -4, 4, 0.1, 0),
  ],
  "variable-loop-tracing": [
    control("Loop iterations", 0, 10, 1, 4),
    control("Initial accumulator", -4, 4, 1, 0),
  ],
  "list-operations": [
    control("Replacement index", 0, 4, 1, 2),
    control("New value", -5, 10, 1, 7),
  ],
  "numpy-broadcasting": [
    control("Matrix rows", 1, 6, 1, 3),
    control("Vector length", 1, 5, 1, 3),
  ],
  "dataframe-filtering": [
    control("Minimum score", 0, 10, 1, 5),
    control("Maximum minutes", 1, 10, 1, 8),
  ],
  "groupby-aggregation": [
    control("Value multiplier", 0.5, 4, 0.5, 1),
    control("Statistic: 0 sum, 1 mean, 2 count", 0, 2, 1, 0),
  ],
  "sql-operations": [
    control("Minimum value", 0, 10, 1, 3),
    control("View: 0 rows, 1 group means, 2 join", 0, 2, 1, 0),
  ],
  "functions-derivatives": [
    control("Quadratic coefficient", -3, 3, 0.1, 1),
    control("Tangent point", -3, 3, 0.1, 1),
  ],
  "vector-operations": [
    control("Vector scale", -3, 3, 0.1, 1),
    control("Rotation in degrees", -180, 180, 5, 0),
  ],
  "matrix-transformations": [
    control("Horizontal scale", -3, 3, 0.1, 1),
    control("Horizontal shear", -3, 3, 0.1, 0),
  ],
  "probability-distributions": [
    control("Success probability", 0, 1, 0.05, 0.5),
    control("Number of trials", 1, 15, 1, 6),
  ],
  sampling: [
    control("Sample size", 5, 100, 1, 20),
    control("Random seed", 1, 99, 1, 42),
  ],
  "central-limit-theorem": [
    control("Observations per mean", 1, 100, 1, 10),
    control("Replicated means", 20, 200, 10, 100),
  ],
  tokenization: [
    control("Tokenizer: 0 whitespace, 1 words/punctuation", 0, 1, 1, 0),
    control("Preview token limit", 1, 30, 1, 20),
  ],
  "embedding-similarity": [
    control("First vector angle", 0, 180, 5, 30),
    control("Second vector angle", 0, 180, 5, 60),
  ],
  chunking: [
    control("Characters per chunk", 4, 40, 1, 18),
    control("Overlap characters", 0, 15, 1, 4),
  ],
  "retrieval-ranking": [
    control("Term-frequency exponent", 1, 2, 0.25, 1),
    control("Top k documents", 1, 4, 1, 3),
  ],
  "linear-regression": [control("Slope"), control("Intercept", -4, 4, 0.1, 0)],
  "gradient-descent": [
    control("Learning-rate control A"),
    control("Initial weight", -4, 4, 0.1, 0),
  ],
  "logistic-regression": [control("Slope"), control("Bias", -4, 4, 0.1, 0)],
};
export function controlsFor(id: ExperimentId): [Control, Control] {
  return (
    experimentControls[id] || [
      control("Parameter A (see model explanation)"),
      control("Parameter B (see model explanation)", -4, 4, 0.1, 0),
    ]
  );
}
const series = (x: number[], y: number[], name: string): Data => ({
  type: "scatter",
  mode: "lines+markers",
  x,
  y,
  name,
});
const bars = (x: (string | number)[], y: number[], name: string): Data => ({
  type: "bar",
  x,
  y,
  name,
});
const rng = (seed: number) => () => {
  seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
  return seed / 4294967296;
};
const norm = (v: number[]) => Math.hypot(...v);
export function neuron(x: number, w: number, b: number, y: number) {
  const z = x * w + b,
    p = z >= 0 ? 1 / (1 + Math.exp(-z)) : Math.exp(z) / (1 + Math.exp(z));
  return {
    z,
    p,
    loss: Math.max(z, 0) + Math.log1p(Math.exp(-Math.abs(z))) - y * z,
    dw: (p - y) * x,
    db: p - y,
  };
}
export function computeExperiment(
  id: ExperimentId,
  a: number,
  b: number,
  text = "Machine learning is useful. Machine learning needs careful data.",
): LabResult {
  if (id === "learning-rate")
    return computeLab("Gradient descent", 20 * a - 4.1, b);
  if (Object.hasOwn(existingExperimentMap, id))
    return computeLab(
      existingExperimentMap[
        id as keyof typeof existingExperimentMap
      ] as LabName,
      a,
      b,
    );
  let data: Data[] = [],
    metrics: string[] = [],
    explanation = "";
  const axes: Record<string, [string, string]> = {
    "activation-functions": ["Input x", "Activation"],
    "variable-loop-tracing": ["Iteration", "Accumulator"],
    "list-operations": ["List index", "Value"],
    "numpy-broadcasting": ["Column", "Row"],
    "dataframe-filtering": ["Record ID", "Score"],
    "groupby-aggregation": ["Group", "Selected statistic"],
    "functions-derivatives": ["x", "Function / tangent value"],
    "vector-operations": ["First coordinate", "Second coordinate"],
    "matrix-transformations": ["First coordinate", "Second coordinate"],
    "probability-distributions": ["Number of successes", "Probability"],
    sampling: ["Draw number", "Uniform value"],
    "central-limit-theorem": ["Sample mean", "Frequency"],
    tokenization: ["Token index", "Character length"],
    "embedding-similarity": ["First component", "Second component"],
    chunking: ["Chunk index", "Character length"],
    "retrieval-ranking": ["Document", "Lexical cosine similarity"],
  };
  const [xlabel, ylabel] = axes[id] || ["Step", "Value"];
  if (id === "activation-functions") {
    const x = Array.from({ length: 81 }, (_, i) => i / 10 - 4),
      names = ["Sigmoid", "ReLU", "Tanh", "Softplus"];
    const f = (v: number) =>
      a === 0
        ? neuron(0, 0, v, 0).p
        : a === 1
          ? Math.max(0, v)
          : a === 2
            ? Math.tanh(v)
            : Math.max(0, v) + Math.log1p(Math.exp(-Math.abs(v)));
    data = [
      series(
        x,
        x.map((v) => f(v + b)),
        names[a],
      ),
    ];
    metrics = [`Activation: ${names[a]}`, `At x=0: ${f(b).toFixed(4)}`];
    explanation =
      "Choose a real activation function and shift its input. Sigmoid saturates between 0 and 1, ReLU clips negative inputs, tanh spans -1 to 1, and stable softplus smooths the positive-part shape. These curves are function evaluations, not a trained network.";
  } else if (id === "variable-loop-tracing") {
    let total = b;
    const values = [total];
    for (let i = 1; i <= a; i++) {
      total += i;
      values.push(total);
    }
    data = [
      series(
        values.map((_, i) => i),
        values,
        "Accumulator",
      ),
    ];
    metrics = [`Final total: ${total}`, `Updates: ${a}`];
    explanation =
      "Each loop iteration adds its one-based counter to the accumulator. Change the iteration count or initial total and follow the actual arithmetic. This is a calculated teaching trace, not inspection of a running Python program.";
  } else if (id === "list-operations") {
    const initial = [1, 2, 3, 4, 5],
      changed = [...initial];
    changed[a] = b;
    data = [
      bars(
        initial.map((_, i) => i),
        initial,
        "Before",
      ),
      bars(
        initial.map((_, i) => i),
        changed,
        "After replacement",
      ),
    ];
    metrics = [`Result: [${changed.join(", ")}]`, `Length: ${changed.length}`];
    explanation =
      "Replacement changes one indexed element while preserving length. The highlighted index is zero-based. Negative-index and append semantics can be explored in the Python cells.";
  } else if (id === "numpy-broadcasting") {
    const compatible = b === 1 || b === 3;
    data = compatible
      ? [
          {
            type: "heatmap",
            z: Array.from({ length: a }, (_, r) =>
              Array.from(
                { length: 3 },
                (_, c) => r * 3 + c + (b === 1 ? 10 : (c + 1) * 10),
              ),
            ),
            colorscale: "Blues",
          },
        ]
      : [];
    metrics = [
      `Matrix shape: (${a}, 3)`,
      `Vector shape: (${b},)`,
      compatible
        ? `Output shape: (${a}, 3)`
        : "Incompatible trailing dimensions",
    ];
    explanation =
      "Trailing dimensions must match or one must be 1. A vector of length 3 adds one value per column; length 1 adds the same value everywhere. Other vector lengths cannot broadcast with three columns. These are calculated shape rules, not simulated Python output.";
  } else if (id === "dataframe-filtering") {
    const rows = [
        { id: "a", score: 2, minutes: 3 },
        { id: "b", score: 8, minutes: 7 },
        { id: "c", score: 6, minutes: 2 },
        { id: "d", score: 9, minutes: 10 },
      ],
      selected = rows.filter((r) => r.score >= a && r.minutes <= b);
    data = [
      bars(
        selected.map((r) => r.id),
        selected.map((r) => r.score),
        "Retained scores",
      ),
    ];
    metrics = [
      `Retained IDs: ${selected.map((r) => r.id).join(", ") || "none"}`,
      `${selected.length} of 4 rows`,
    ];
    explanation =
      "Two conditions are combined with AND: score must reach the minimum and minutes must not exceed the maximum. Raising the score threshold or lowering the time limit can only remove rows. Use an inline pandas cell to execute the equivalent filter.";
  } else if (id === "groupby-aggregation") {
    const groups = [
        [1, 2, 4],
        [3, 5],
      ],
      stat = ["sum", "mean", "count"][b],
      values = groups.map((g) =>
        b === 2
          ? g.length
          : g.reduce((s, v) => s + v * a, 0) / (b === 1 ? g.length : 1),
      );
    data = [bars(["A", "B"], values, stat)];
    metrics = [
      `Statistic: ${stat}`,
      `A: ${values[0].toFixed(3)}`,
      `B: ${values[1].toFixed(3)}`,
    ];
    explanation =
      "Group A contains 1,2,4 and B contains 3,5. Multiplication changes sums and means, while counts stay 3 and 2. The output unit is a group rather than an input row.";
  } else if (id === "functions-derivatives") {
    const x = Array.from({ length: 61 }, (_, i) => i / 10 - 3);
    data = [
      series(
        x,
        x.map((t) => a * t * t),
        "f(x)=a x²",
      ),
      series(
        x,
        x.map((t) => a * b * b + 2 * a * b * (t - b)),
        "Tangent at selected point",
      ),
    ];
    metrics = [
      `f(${b})=${(a * b * b).toFixed(3)}`,
      `Derivative=${(2 * a * b).toFixed(3)}`,
    ];
    explanation =
      "The derivative 2ax is the tangent slope. Changing curvature a changes every slope; moving the tangent point changes which local linear approximation is shown.";
  } else if (id === "vector-operations") {
    const t = (b * Math.PI) / 180,
      x = a * (2 * Math.cos(t) - Math.sin(t)),
      y = a * (2 * Math.sin(t) + Math.cos(t));
    data = [
      series([0, 2], [0, 1], "Original"),
      series([0, x], [0, y], "Scaled and rotated"),
    ];
    metrics = [
      `Vector: (${x.toFixed(3)}, ${y.toFixed(3)})`,
      `Length: ${Math.hypot(x, y).toFixed(3)}`,
    ];
    explanation =
      "Rotation changes direction without changing length; scaling multiplies length by the absolute scale. A negative scale reverses direction. Original vector is (2,1).";
  } else if (id === "matrix-transformations") {
    const x = [0, 1, 1, 0, 0],
      y = [0, 0, 1, 1, 0];
    data = [
      series(x, y, "Unit square"),
      series(
        x.map((v, i) => a * v + b * y[i]),
        y,
        "Transformed square",
      ),
    ];
    metrics = [
      `Matrix: [[${a}, ${b}], [0, 1]]`,
      `Determinant: ${a.toFixed(2)}`,
    ];
    explanation =
      "The matrix maps (x,y) to (a x+b y,y). Shear changes slant; horizontal scale changes signed area. Scale zero collapses the square into a line and negative scale reverses orientation.";
  } else if (id === "probability-distributions") {
    const n = b,
      pmf = Array.from({ length: n + 1 }, (_, k) => {
        let combination = 1;
        for (let j = 1; j <= k; j++) combination *= (n - j + 1) / j;
        return combination * a ** k * (1 - a) ** (n - k);
      });
    data = [
      bars(
        pmf.map((_, i) => i),
        pmf,
        "Binomial probability",
      ),
    ];
    metrics = [
      `Mean n p: ${(n * a).toFixed(3)}`,
      `Probability sum: ${pmf.reduce((s, v) => s + v, 0).toFixed(6)}`,
    ];
    explanation =
      "This binomial model assumes independent trials with constant success probability. Changing p shifts mass; increasing n changes support and spread. It is a model distribution, not fitted real-world evidence.";
  } else if (id === "sampling" || id === "central-limit-theorem") {
    const random = rng(id === "sampling" ? b : 42),
      n = a,
      repeats = id === "sampling" ? 1 : b,
      values = Array.from(
        { length: repeats },
        () => Array.from({ length: n }, random).reduce((s, v) => s + v, 0) / n,
      );
    if (id === "sampling") {
      const draw = rng(b),
        sample = Array.from({ length: n }, draw);
      data = [
        series(
          sample.map((_, i) => i + 1),
          sample,
          "Uniform draws",
        ),
      ];
      metrics = [
        `Sample mean: ${(sample.reduce((s, v) => s + v, 0) / n).toFixed(4)}`,
        `Population mean: 0.5`,
      ];
    } else {
      data = [
        {
          type: "histogram",
          x: values,
          name: "Replicated sample means",
        },
      ];
      metrics = [
        `Means: ${repeats}`,
        `Theoretical SE: ${Math.sqrt(1 / 12 / n).toFixed(4)}`,
      ];
    }
    explanation =
      id === "sampling"
        ? "Seeded pseudo-random draws come from a uniform (0,1) teaching population. Changing the seed changes the particular sample; increasing sample size does not guarantee each realized mean is closer to 0.5."
        : "Independent uniform draws are averaged repeatedly. Larger samples reduce the standard error by 1/√n and the means approach a bell-shaped distribution under CLT assumptions. A finite simulation illustrates, rather than proves, the theorem.";
  } else if (id === "tokenization") {
    const tokens =
      (a === 0
        ? text.trim()
          ? text.trim().split(/\s+/)
          : []
        : text.match(/[\p{L}\p{N}]+|[^\s\p{L}\p{N}]/gu)) || [];
    metrics = [
      `Tokens: ${tokens.length}`,
      `Preview: ${tokens.slice(0, b).join(" | ")}`,
    ];
    data = [
      bars(
        tokens.slice(0, b).map((_, i) => i),
        tokens.slice(0, b).map((t) => t.length),
        "Token character lengths",
      ),
    ];
    explanation =
      "These two explicit teaching tokenizers split whitespace or words/punctuation. Real model tokenizers use their own vocabularies and normalization; this does not claim a particular LLM token count.";
  } else if (id === "embedding-similarity") {
    const v = [Math.cos((a * Math.PI) / 180), Math.sin((a * Math.PI) / 180)],
      w = [Math.cos((b * Math.PI) / 180), Math.sin((b * Math.PI) / 180)],
      cos = (v[0] * w[0] + v[1] * w[1]) / (norm(v) * norm(w));
    data = [
      series([0, v[0]], [0, v[1]], "Vector A"),
      series([0, w[0]], [0, w[1]], "Vector B"),
    ];
    metrics = [`Cosine similarity: ${cos.toFixed(4)}`];
    explanation =
      "Unit vectors with equal directions have cosine 1; perpendicular vectors have cosine 0. These are controllable two-dimensional toy vectors, not pretrained semantic embeddings.";
  } else if (id === "chunking") {
    const chunks: string[] = [];
    if (b < a)
      for (let i = 0; i < text.length; i += a - b) {
        chunks.push(text.slice(i, i + a));
        if (i + a >= text.length) break;
      }
    metrics =
      b >= a
        ? ["Overlap must be smaller than chunk size"]
        : [
            `Chunks: ${chunks.length}`,
            ...chunks.map((c, i) => `${i + 1}: ${c}`),
          ];
    data = [
      bars(
        chunks.map((_, i) => i + 1),
        chunks.map((c) => c.length),
        "Chunk character lengths",
      ),
    ];
    explanation =
      "Each new fixed-character chunk advances size minus overlap. More overlap repeats context and increases storage. Character chunks are a teaching baseline and can split words; they are not model-token-aware.";
  } else if (id === "retrieval-ranking") {
    const docs = [
        "Python arrays and data",
        "SQL tables and data",
        "Machine learning with Python",
        "Careful evaluation of learning",
      ],
      tokens = (s: string) => s.toLowerCase().match(/[a-z]+/g) || [],
      vocab = [...new Set([...docs.flatMap(tokens), ...tokens(text)])],
      vec = (s: string) =>
        vocab.map((t) => tokens(s).filter((x) => x === t).length ** a),
      q = vec(text),
      scores = docs
        .map((d, i) => {
          const v = vec(d),
            denom = norm(q) * norm(v);
          return {
            i,
            d,
            score: denom ? q.reduce((s, x, j) => s + x * v[j], 0) / denom : 0,
          };
        })
        .sort((x, y) => y.score - x.score || x.i - y.i)
        .slice(0, b);
    data = [
      bars(
        scores.map((s) => "Doc " + (s.i + 1)),
        scores.map((s) => s.score),
        "Lexical cosine",
      ),
    ];
    metrics = scores.map((s) => `${s.score.toFixed(3)} · ${s.d}`);
    explanation =
      "Term-frequency vectors and cosine produce a deterministic lexical ranking. The exponent changes repeated-term weights; top k changes how many ranked documents are retained. No embedding model or LLM service is called.";
  } else
    throw Error("Experiment requires its registered specialized renderer.");
  return { data, metrics, explanation, xlabel, ylabel };
}
