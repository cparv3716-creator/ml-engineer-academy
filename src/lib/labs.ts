import type { Data } from "plotly.js";
export const labNames = [
  "Linear regression",
  "Gradient descent",
  "Loss functions",
  "Sigmoid",
  "Softmax",
  "Bias–variance",
  "Ridge vs Lasso",
  "KNN",
  "K-Means",
  "PCA",
  "Decision trees",
  "Entropy",
  "Information gain",
  "Random forest",
  "SVM",
  "Confusion matrix",
  "ROC curve",
  "Precision–recall",
  "Neural networks",
  "Backpropagation",
  "CNN convolution",
  "Attention",
  "Transformer architecture",
] as const;
export type LabName = (typeof labNames)[number];
export const sigmoid = (x: number) => 1 / (1 + Math.exp(-x));
export function softmax(values: number[]) {
  const max = Math.max(...values);
  const exp = values.map((x) => Math.exp(x - max)),
    sum = exp.reduce((a, b) => a + b, 0);
  return exp.map((x) => x / sum);
}
export function entropy(p: number) {
  return p <= 0 || p >= 1 ? 0 : -p * Math.log2(p) - (1 - p) * Math.log2(1 - p);
}
export function mse(actual: number[], pred: number[]) {
  return actual.reduce((s, v, i) => s + (v - pred[i]) ** 2, 0) / actual.length;
}
const xs = Array.from({ length: 81 }, (_, i) => i / 10 - 4);
const points = Array.from({ length: 36 }, (_, i) => ({
  x: (i % 6) - 2.5 + Math.sin(i * 2) * 0.3,
  y: Math.floor(i / 6) - 2.5 + Math.cos(i * 3) * 0.3,
}));
const curve = (x: number[], y: number[], name: string): Data => ({
  type: "scatter",
  mode: "lines",
  x,
  y,
  name,
});
export interface LabResult {
  data: Data[];
  metrics: string[];
  explanation: string;
  xlabel: string;
  ylabel: string;
}
export function computeLab(name: LabName, a: number, b: number): LabResult {
  let data: Data[] = [],
    metrics: string[] = [],
    explanation = "",
    xlabel = "x",
    ylabel = "y";
  if (name === "Linear regression") {
    const x = [0, 1, 2, 3, 4, 5],
      y = [1, 2.5, 5, 6.2, 9, 10.5],
      pred = x.map((x) => a * x + b);
    data = [
      { type: "scatter", mode: "markers", x, y, name: "Observed" },
      curve(x, pred, "Prediction"),
    ];
    metrics = [
      `MSE: ${mse(y, pred).toFixed(3)}`,
      `ŷ = ${a.toFixed(2)}x + ${b.toFixed(2)}`,
    ];
    explanation =
      "Each observation is fixed. Change slope (A) and intercept (B) to minimize mean squared error. Residuals measure vertical distance to the line.";
  } else if (name === "Gradient descent") {
    const lr = (a + 4.1) / 20,
      w = [b];
    for (let i = 0; i < 25; i++) w.push(w.at(-1)! - lr * 2 * (w.at(-1)! - 2));
    data = [
      curve(
        xs,
        xs.map((x) => (x - 2) ** 2),
        "Loss (w − 2)²",
      ),
      {
        type: "scatter",
        mode: "lines+markers",
        x: w,
        y: w.map((v) => (v - 2) ** 2),
        name: "Optimization steps",
      },
    ];
    metrics = [
      `Learning rate: ${lr.toFixed(3)}`,
      `Final w: ${w.at(-1)!.toFixed(4)}`,
    ];
    explanation =
      "Starting weight B moves opposite the derivative of (w−2)². A controls learning rate. The minimum is at w=2. Twenty-five updates are shown.";
    xlabel = "Weight";
    ylabel = "Loss";
  } else if (name === "Loss functions") {
    const delta = Math.max(0.1, Math.abs(a));
    data = [
      curve(
        xs,
        xs.map((x) => x * x),
        "Squared",
      ),
      curve(xs, xs.map(Math.abs), "Absolute"),
      curve(
        xs,
        xs.map((x) =>
          Math.abs(x) <= delta
            ? 0.5 * x * x
            : delta * (Math.abs(x) - 0.5 * delta),
        ),
        "Huber",
      ),
    ];
    metrics = [`Huber δ: ${delta.toFixed(2)}`, `Residual: ${b.toFixed(2)}`];
    explanation =
      "Squared loss grows quadratically, absolute loss linearly. Huber uses quadratic loss near zero and linear growth beyond δ=|A|. B is a reference residual.";
    xlabel = "Residual";
    ylabel = "Loss";
  } else if (name === "Sigmoid") {
    data = [
      curve(
        xs,
        xs.map((x) => sigmoid(a * x + b)),
        "σ(Ax + B)",
      ),
    ];
    metrics = [`σ(B): ${sigmoid(b).toFixed(3)}`];
    explanation =
      "The logistic sigmoid maps real numbers to (0,1). A sets steepness and direction; B shifts the activation.";
    ylabel = "Activation";
  } else if (name === "Softmax") {
    const probs = softmax([a, b, 1]);
    data = [{ type: "bar", x: ["Class A", "Class B", "Reference"], y: probs }];
    metrics = probs.map((p, i) => `P(${i + 1}) = ${p.toFixed(3)}`);
    explanation =
      "Softmax exponentiates logits [A, B, 1] and normalizes them to sum to one. Subtracting the maximum improves numerical stability.";
    xlabel = "Class";
    ylabel = "Probability";
  } else if (name === "Bias–variance") {
    const noise = Math.abs(b) / 10;
    const x = Array.from({ length: 20 }, (_, i) => i + 1),
      bias = x.map((c) => 3 / (c + Math.abs(a) + 1)),
      variance = x.map((c) => 0.005 * c * c);
    data = [
      curve(x, bias, "Squared bias (illustrative)"),
      curve(x, variance, "Variance (illustrative)"),
      curve(
        x,
        x.map((_, i) => bias[i] + variance[i] + noise),
        "Expected error",
      ),
    ];
    metrics = [`Noise floor: ${noise.toFixed(2)}`];
    explanation =
      "A conceptual calculation of expected error = bias² + variance + noise. These curves illustrate the decomposition; they are not an empirical fit. A adjusts bias decay; B adjusts noise.";
    xlabel = "Model complexity";
    ylabel = "Illustrative error";
  } else if (name === "Ridge vs Lasso") {
    const lam = Math.abs(a),
      raw = b;
    data = [
      curve(
        xs,
        xs.map((w) => w / (1 + lam)),
        "Ridge",
      ),
      curve(
        xs,
        xs.map((w) => Math.sign(w) * Math.max(Math.abs(w) - lam, 0)),
        "Lasso",
      ),
      curve(xs, xs, "Unregularized"),
    ];
    metrics = [
      `λ: ${lam.toFixed(2)}`,
      `Ridge(B): ${(raw / (1 + lam)).toFixed(3)}`,
      `Lasso(B): ${(Math.sign(raw) * Math.max(Math.abs(raw) - lam, 0)).toFixed(3)}`,
    ];
    explanation =
      "For a single standardized orthogonal feature with loss ½(w−z)², Ridge with penalty λw²/2 shrinks z by 1/(1+λ); Lasso with penalty λ|w| uses soft thresholding.";
    xlabel = "Unregularized coefficient";
    ylabel = "Regularized coefficient";
  } else if (name === "KNN") {
    const k = Math.max(1, Math.round((a + 4) * 2) + 1),
      dist = points
        .map((p) => ({
          ...p,
          d: (p.x - b) ** 2 + p.y ** 2,
          cls: p.y + p.x > 0 ? 1 : 0,
        }))
        .sort((a, b) => a.d - b.d);
    const near = dist.slice(0, k),
      vote = near.reduce((s, p) => s + p.cls, 0) / k;
    data = [
      {
        type: "scatter",
        mode: "markers",
        x: points.map((p) => p.x),
        y: points.map((p) => p.y),
        marker: {
          color: points.map((p) => (p.x + p.y > 0 ? "#569779" : "#c99f75")),
          size: 8,
        },
        name: "Training points",
      },
      {
        type: "scatter",
        mode: "markers",
        x: near.map((p) => p.x),
        y: near.map((p) => p.y),
        marker: {
          size: 17,
          color: "transparent",
          line: { color: "#8c9cae", width: 2 },
        },
        name: "Neighbors",
      },
      {
        type: "scatter",
        mode: "markers",
        x: [b],
        y: [0],
        marker: { symbol: "star", size: 18, color: "#273e34" },
        name: "Query",
      },
    ];
    metrics = [`k = ${k}`, `Predicted class: ${vote >= 0.5 ? 1 : 0}`];
    explanation =
      "Euclidean distances select the k nearest points to query (B,0). Majority vote determines the class. A controls k. Ties favor class 1.";
  } else if (name === "K-Means") {
    const k = Math.max(2, Math.min(5, Math.round(a + 3))),
      iterations = Math.max(1, Math.round((b + 4) * 3));
    let centers = Array.from({ length: k }, (_, i) => ({
      x: points[i * 7].x,
      y: points[i * 7].y,
    }));
    let labels: number[] = [];
    for (let step = 0; step < iterations; step++) {
      labels = points.map((p) =>
        centers
          .map((c) => (c.x - p.x) ** 2 + (c.y - p.y) ** 2)
          .reduce((best, d, i, ds) => (d < ds[best] ? i : best), 0),
      );
      centers = centers.map((c, i) => {
        const pts = points.filter((_, j) => labels[j] === i);
        return pts.length
          ? {
              x: pts.reduce((s, p) => s + p.x, 0) / pts.length,
              y: pts.reduce((s, p) => s + p.y, 0) / pts.length,
            }
          : c;
      });
    }
    data = [
      ...centers.map((_, i) => ({
        type: "scatter" as const,
        mode: "markers" as const,
        x: points.filter((_, j) => labels[j] === i).map((p) => p.x),
        y: points.filter((_, j) => labels[j] === i).map((p) => p.y),
        name: `Cluster ${i + 1}`,
      })),
      {
        type: "scatter",
        mode: "markers",
        x: centers.map((p) => p.x),
        y: centers.map((p) => p.y),
        marker: { symbol: "x", size: 16, color: "#243b30" },
        name: "Centroids",
      },
    ];
    metrics = [`k = ${k}`, `Iterations = ${iterations}`];
    explanation =
      "Lloyd’s algorithm alternates nearest-center assignment and centroid updates on a fixed dataset. A selects k; B controls iteration count. Empty clusters retain their centers.";
  } else if (name === "PCA") {
    const angle = a * 0.2,
      pts = points.map((p) => ({ x: p.x * 1.7, y: p.x * 0.8 + p.y * 0.3 }));
    const mx = pts.reduce((s, p) => s + p.x, 0) / pts.length,
      my = pts.reduce((s, p) => s + p.y, 0) / pts.length,
      cxx = pts.reduce((s, p) => s + (p.x - mx) ** 2, 0),
      cyy = pts.reduce((s, p) => s + (p.y - my) ** 2, 0),
      cxy = pts.reduce((s, p) => s + (p.x - mx) * (p.y - my), 0),
      theta = 0.5 * Math.atan2(2 * cxy, cxx - cyy),
      dir = theta + angle,
      cos = Math.cos(dir),
      sin = Math.sin(dir);
    const projected = pts.map((p) => {
      const t = (p.x - mx) * cos + (p.y - my) * sin;
      return { x: mx + t * cos, y: my + t * sin };
    });
    data = [
      {
        type: "scatter",
        mode: "markers",
        x: pts.map((p) => p.x),
        y: pts.map((p) => p.y),
        name: "Centered cloud",
      },
      {
        type: "scatter",
        mode: "markers",
        x: projected.map((p) => p.x),
        y: projected.map((p) => p.y),
        name: "Rank-1 projection",
      },
      curve([-5 * cos, 5 * cos], [-5 * sin, 5 * sin], "Projection axis"),
    ];
    metrics = [
      `Principal angle: ${((theta * 180) / Math.PI).toFixed(1)}°`,
      `Axis offset: ${((angle * 180) / Math.PI).toFixed(1)}°`,
    ];
    explanation =
      "The leading eigenvector of the 2D covariance matrix maximizes projected variance. A rotates the projection away from that principal axis; at A=0 the projection is PCA. B is unused.";
  } else if (
    ["Decision trees", "Information gain", "Entropy", "Random forest"].includes(
      name,
    )
  ) {
    const p = (a + 4) / 8,
      threshold = b;
    const left = points.filter((pt) => pt.x < threshold),
      right = points.filter((pt) => pt.x >= threshold),
      positive = (pts: typeof points) =>
        pts.length
          ? pts.filter((pt) => pt.x + pt.y > 0).length / pts.length
          : 0;
    const gain =
      entropy(positive(points)) -
      (left.length / points.length) * entropy(positive(left)) -
      (right.length / points.length) * entropy(positive(right));
    if (name === "Entropy") {
      data = [
        curve(
          Array.from({ length: 101 }, (_, i) => i / 100),
          Array.from({ length: 101 }, (_, i) => entropy(i / 100)),
          "Binary entropy",
        ),
        {
          type: "scatter",
          mode: "markers",
          x: [p],
          y: [entropy(p)],
          name: "Selected probability",
        },
      ];
      metrics = [`p = ${p.toFixed(3)}`, `H(p) = ${entropy(p).toFixed(3)} bits`];
      explanation =
        "Binary entropy measures uncertainty. A controls class probability; B is unused. Pure nodes have zero entropy; a balanced node has one bit.";
      xlabel = "Positive class probability";
      ylabel = "Bits";
    } else if (name === "Random forest") {
      const count = Math.max(1, Math.round((a + 4) * 2) + 1),
        grid = xs;
      const votes = grid.map(
        (x) =>
          Array.from({ length: count }, (_, i) =>
            x > b + Math.sin(i * 7) * 1.5 ? 1 : 0,
          ).reduce<number>((s, v) => s + v, 0) / count,
      );
      data = [curve(grid, votes, "Ensemble positive vote fraction")];
      metrics = [`Decision stumps: ${count}`, `Central split: ${b.toFixed(2)}`];
      explanation =
        "A simplified ensemble of threshold stumps with deterministic varied split points demonstrates averaging. A changes tree count; B shifts split centers. This isolates voting, not full bootstrap forest training.";
      ylabel = "Positive vote fraction";
    } else {
      data = [
        {
          type: "scatter",
          mode: "markers",
          x: points.map((p) => p.x),
          y: points.map((p) => p.y),
          marker: {
            color: points.map((p) => (p.x + p.y > 0 ? "#599879" : "#c99f75")),
          },
          name: "Labeled points",
        },
        curve([threshold, threshold], [-3, 3], "Split"),
      ];
      metrics = [
        `Split x < ${b.toFixed(2)}`,
        `Information gain: ${gain.toFixed(3)} bits`,
        `Left: ${left.length} · Right: ${right.length}`,
      ];
      explanation =
        "A one-level decision tree partitions a fixed labeled dataset at x=B. Information gain subtracts weighted child entropy from parent entropy. A is unused.";
    }
  } else if (name === "SVM") {
    const margin = 1 / Math.max(0.2, Math.abs(a));
    data = [
      {
        type: "scatter",
        mode: "markers",
        x: points.map((p) => p.x),
        y: points.map((p) => p.y),
        marker: {
          color: points.map((p) => (p.y > p.x ? "#5b9778" : "#c49d78")),
        },
        name: "Classes",
      },
      curve(
        xs,
        xs.map((x) => x + b),
        "Boundary",
      ),
      curve(
        xs,
        xs.map((x) => x + b + margin),
        "Margin +",
      ),
      curve(
        xs,
        xs.map((x) => x + b - margin),
        "Margin −",
      ),
    ];
    const hinge =
      points.reduce(
        (s, p) =>
          s +
          Math.max(
            0,
            1 -
              (p.y > p.x ? 1 : -1) *
                (p.y - p.x - b) *
                Math.max(0.2, Math.abs(a)),
          ),
        0,
      ) / points.length;
    metrics = [`Mean hinge loss: ${hinge.toFixed(3)}`];
    explanation =
      "Inspect a candidate separating hyperplane, not a trained solver. A controls score magnitude (margin width); B shifts the boundary. Hinge loss penalizes points with signed score below one.";
  } else if (
    ["Confusion matrix", "ROC curve", "Precision–recall"].includes(name)
  ) {
    const threshold = (a + 4) / 8,
      scores = Array.from({ length: 40 }, (_, i) => ({
        truth: i % 2,
        score: Math.max(
          0,
          Math.min(1, (i % 2 ? 0.62 : 0.32) + Math.sin(i * 2) * 0.3 + b * 0.03),
        ),
      }));
    const calc = (t: number) => {
      let tp = 0,
        fp = 0,
        tn = 0,
        fn = 0;
      scores.forEach((s) => {
        if (s.score >= t) {
          if (s.truth) tp++;
          else fp++;
        } else {
          if (s.truth) fn++;
          else tn++;
        }
      });
      return {
        tp,
        fp,
        tn,
        fn,
        recall: tp / (tp + fn),
        fpr: fp / (fp + tn),
        precision: tp + fp ? tp / (tp + fp) : 1,
      };
    };
    const c = calc(threshold),
      curvepoints = Array.from({ length: 102 }, (_, i) => calc(1.01 - i / 100));
    metrics = [
      `Threshold: ${threshold.toFixed(2)}`,
      `Precision: ${c.precision.toFixed(3)}`,
      `Recall: ${c.recall.toFixed(3)}`,
    ];
    if (name === "Confusion matrix") {
      data = [
        {
          type: "heatmap",
          z: [
            [c.tn, c.fp],
            [c.fn, c.tp],
          ],
          x: ["Predicted 0", "Predicted 1"],
          y: ["Actual 0", "Actual 1"],
          colorscale: "Greens",
          showscale: false,
          texttemplate: "%{text}",
        } as Data,
      ];
    } else {
      data = [
        curve(
          curvepoints.map((c) => (name === "ROC curve" ? c.fpr : c.recall)),
          curvepoints.map((c) =>
            name === "ROC curve" ? c.recall : c.precision,
          ),
          "Threshold sweep",
        ),
        {
          type: "scatter",
          mode: "markers",
          x: [name === "ROC curve" ? c.fpr : c.recall],
          y: [name === "ROC curve" ? c.recall : c.precision],
          name: "Current threshold",
        },
      ];
      xlabel = name === "ROC curve" ? "False positive rate" : "Recall";
      ylabel = name === "ROC curve" ? "True positive rate" : "Precision";
    }
    explanation =
      "Forty deterministic labeled scores produce real TP, FP, TN and FN counts. A changes the threshold; B shifts scores. The curve sweeps thresholds; no predicted positives uses precision=1 by convention.";
  } else if (name === "Neural networks" || name === "Backpropagation") {
    const output = xs.map((x) => sigmoid(a * x + b)),
      at = sigmoid(b),
      gradient = 2 * (at - 1) * at * (1 - at);
    data = [
      curve(xs, output, "One-neuron output"),
      curve(
        xs,
        output.map((v) => 2 * (v - 1) * v * (1 - v)),
        "dL/dz, target=1",
      ),
    ];
    metrics = [`At x=0: σ(B)=${at.toFixed(3)}`, `dL/db=${gradient.toFixed(4)}`];
    explanation =
      "A single neuron computes z=Ax+B, then sigmoid(z). For squared error L=(σ(z)−1)², the chain rule gives dL/dz=2(σ−1)σ(1−σ). This is an inspectable building block of backpropagation.";
    ylabel = "Activation / derivative";
  } else if (name === "CNN convolution") {
    const image = Array.from({ length: 9 }, () =>
      Array.from({ length: 9 }, (_, x) => (x > 3 ? 1 : 0)),
    );
    const kernel = [
        [-a, 0, a],
        [-a, 0, a],
        [-a, 0, a],
      ],
      stride = b > 0 ? 2 : 1;
    const output: number[][] = [];
    for (let y = 0; y <= 6; y += stride) {
      const row: number[] = [];
      for (let x = 0; x <= 6; x += stride) {
        let sum = 0;
        for (let ky = 0; ky < 3; ky++)
          for (let kx = 0; kx < 3; kx++)
            sum += image[y + ky][x + kx] * kernel[ky][kx];
        row.push(sum);
      }
      output.push(row);
    }
    data = [{ type: "heatmap", z: output, colorscale: "RdBu" }];
    metrics = [
      `Kernel strength: ${a.toFixed(2)}`,
      `Stride: ${stride}`,
      `Output: ${output.length} × ${output[0].length}`,
    ];
    explanation =
      "A 3×3 vertical edge filter cross-correlates with a 9×9 binary image (left zero, right one), using valid padding. A scales the kernel; positive B selects stride 2. CNN libraries conventionally implement cross-correlation.";
    xlabel = "Output column";
    ylabel = "Output row";
  } else {
    const q = [
        [1, a / 2],
        [0, 1],
        [1, 1],
        [b / 2, -1],
      ],
      k = [
        [1, 0],
        [0, 1],
        [1, 1],
        [-1, 1],
      ],
      weights = q.map((query) =>
        softmax(
          k.map(
            (key) => (query[0] * key[0] + query[1] * key[1]) / Math.sqrt(2),
          ),
        ),
      );
    data = [
      {
        type: "heatmap",
        z: weights,
        x: ["Learn", "by", "building", "models"],
        y: ["Learn", "by", "building", "models"],
        colorscale: "Greens",
        zmin: 0,
        zmax: 1,
      },
    ];
    metrics = [
      `Dimension: 2`,
      `Row 1 attention sum: ${weights[0].reduce((x, y) => x + y, 0).toFixed(3)}`,
    ];
    explanation =
      name === "Attention"
        ? "Scaled dot-product attention computes softmax(QKᵀ/√d). A and B modify two query vectors. Keys stay fixed. Every row sums to one. Values would be mixed using these weights."
        : "This calculation isolates the attention block of a transformer: token vectors → Q/K projections → scaled dot products → row softmax → value mixing. Residual connections, layer normalization and feed-forward blocks complete the architecture. A/B modify queries; this is not a full trained transformer.";
    xlabel = "Key token";
    ylabel = "Query token";
  }
  return { data, metrics, explanation, xlabel, ylabel };
}
