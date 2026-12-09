import type { LessonInteractions } from "./interactive-contract";
// Frontend demonstration, derived from the actual published lesson. A curriculum
// sidecar takes precedence. This is never presented as runtime instrumentation.
export const backpropCompanion: LessonInteractions = {
  schemaVersion: "1.0.0",
  lessonId: "deep-learning-backpropagation-and-chain-rule",
  blocks: [
    {
      id: "backprop-derivation",
      kind: "derivation",
      title: "Chain rule, one step at a time",
      steps: [
        {
          latex: "z=wx+b,\\quad p=\\sigma(z)",
          explanation:
            "Symbols: x is the input, w the weight, b the bias, z the logit, p the probability, and y the binary label.",
        },
        {
          latex: "L=-y\\log p-(1-y)\\log(1-p)",
          explanation:
            "Binary cross entropy measures how much probability the neuron assigns to the observed label.",
        },
        {
          latex:
            "\\frac{\\partial L}{\\partial z}=\\left(-\\frac y p+\\frac{1-y}{1-p}\\right)p(1-p)=p-y",
          explanation:
            "Multiply the loss-to-probability derivative by the sigmoid derivative; the intermediate factors cancel.",
        },
        {
          latex:
            "\\frac{\\partial L}{\\partial w}=(p-y)x,\\quad \\frac{\\partial L}{\\partial b}=p-y",
          explanation:
            "Continue backward through z=wx+b. Backpropagation calculates gradients; an optimizer applies updates.",
        },
        {
          latex: "x=2,\\ w=b=0,\\ y=1\\implies p=0.5,\\ dw=-1,\\ db=-0.5",
          explanation:
            "Worked substitution: the label is 1, so p-y=-0.5 and multiplication by x=2 gives dw=-1.",
        },
        {
          latex: "w_{new}=0-0.1(-1)=0.1,\\quad b_{new}=0-0.1(-0.5)=0.05",
          explanation:
            "Final answer: one simultaneous descent step gives logit 0.25, probability about 0.5622 and lower one-example loss.",
        },
      ],
    },
    {
      id: "backprop-walkthrough",
      kind: "codeWalkthrough",
      title: "Read the actual Python implementation",
      fenceIndex: 0,
      steps: [
        {
          lineStart: 1,
          lineEnd: 3,
          explanation:
            "Import math, declare one example, then perform the forward sigmoid calculation.",
        },
        {
          lineStart: 4,
          lineEnd: 5,
          explanation:
            "Calculate the weight and bias gradients and verify them independently against the worked result.",
        },
        {
          lineStart: 6,
          lineEnd: 7,
          explanation:
            "Apply the separate optimizer update and check the new logit. These highlights are authored explanations, not a live debugger.",
        },
      ],
    },
    {
      id: "neuron-lab",
      kind: "experiment",
      title: "Train a single neuron",
      preset: "single-neuron",
      instructions:
        "Change the input, label, weight or bias; observe probability, loss and gradients. Train one step to apply the displayed learning rate.",
    },
  ],
};
