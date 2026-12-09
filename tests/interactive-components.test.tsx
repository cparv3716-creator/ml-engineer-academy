import { render, screen, fireEvent } from "@testing-library/react";
import { it, expect } from "vitest";
import { MathDerivation } from "@/components/interactive/math-derivation";
import { CodeWalkthrough } from "@/components/interactive/code-walkthrough";
import { SingleNeuron } from "@/components/interactive/experiments";
import {
  NumericalAnswer,
  KnowledgeCheck,
} from "@/components/interactive/knowledge-check";
import { Providers } from "@/components/providers";
import { Markdown } from "@/components/markdown";
it("renders compact and aligned display equations as separate blocks", () => {
  const { container } = render(
    <Markdown>
      {"$$x=2$$\n$$\\begin{aligned}y&=2x\\\\ &=4\\end{aligned}$$"}
    </Markdown>,
  );
  expect(container.querySelectorAll(".katex-display")).toHaveLength(2);
  expect(container.querySelector(".katex-error")).toBeNull();
});
it("advances math explanations and shows all equations", () => {
  render(
    <MathDerivation
      title="Derive"
      steps={[
        { latex: "z=wx", explanation: "First" },
        { latex: "dw=x", explanation: "Second" },
      ]}
    />,
  );
  expect(screen.getByText("First")).toBeVisible();
  fireEvent.click(screen.getByText("Next step"));
  expect(screen.getByText("Second")).toBeVisible();
  fireEvent.click(screen.getByText("Show all steps"));
  expect(screen.getByText("First")).toBeVisible();
});
it("synchronizes authored line ranges without claiming runtime state", () => {
  const { container } = render(
    <CodeWalkthrough
      title="Trace"
      source={"x=1\nprint(x)"}
      steps={[
        { lineStart: 1, lineEnd: 1, explanation: "Bind" },
        { lineStart: 2, lineEnd: 2, explanation: "Print" },
      ]}
    />,
  );
  expect(
    container.querySelector('[data-highlighted="true"]'),
  ).toHaveTextContent("x=1");
  fireEvent.click(screen.getByText("Next explanation"));
  expect(
    container.querySelector('[data-highlighted="true"]'),
  ).toHaveTextContent("print(x)");
});
it("updates a neuron with actual calculated gradients", () => {
  render(<SingleNeuron />);
  expect(screen.getByTestId("neuron-weight")).toHaveTextContent("0.0000");
  fireEvent.click(screen.getByText("Train one step"));
  expect(screen.getByTestId("neuron-weight")).toHaveTextContent("0.1000");
  expect(screen.getByTestId("neuron-probability")).toHaveTextContent("0.5622");
});
it("persists actual question IDs and respects numerical tolerance", async () => {
  render(
    <Providers>
      <KnowledgeCheck
        id="actual-question"
        prompt="Choose"
        options={["yes", "no"]}
        correctIndex={1}
        explanation="Reason"
      />
      <NumericalAnswer
        id="actual-number"
        prompt="Compute"
        expected={0.5}
        tolerance={0.001}
        explanation="Within tolerance"
      />
    </Providers>,
  );
  await screen.findByRole("button", { name: "Check numerical answer" });
  await new Promise((resolve) => setTimeout(resolve, 0));
  fireEvent.click(screen.getByLabelText("no"));
  fireEvent.click(screen.getByText("Check answer"));
  expect(screen.getByText("Correct.")).toBeVisible();
  fireEvent.change(screen.getByLabelText("Numerical answer actual-number"), {
    target: { value: "0.5005" },
  });
  fireEvent.click(screen.getByText("Check numerical answer"));
  expect(screen.getByText("Correct. Within tolerance")).toBeVisible();
  expect(
    JSON.parse(localStorage.getItem("mlea.progress.v1")!).scores,
  ).toMatchObject({ "actual-question": 100, "actual-number": 100 });
});
it("preserves walkthrough state across parent rerenders, including text fences", () => {
  const source = "```text\nfirst\nsecond\n```";
  const fences = [
    { index: 0, language: "text", source: "first\nsecond", offset: 0 },
  ];
  const walks = [
    {
      id: "text-walk",
      kind: "codeWalkthrough" as const,
      title: "Text trace",
      fenceIndex: 0,
      steps: [
        { lineStart: 1, lineEnd: 1, explanation: "First line" },
        { lineStart: 2, lineEnd: 2, explanation: "Second line" },
      ],
    },
  ];
  const { rerender, container } = render(
    <Markdown codeFences={fences} walkthroughs={walks}>
      {source}
    </Markdown>,
  );
  fireEvent.click(screen.getByText("Next explanation"));
  rerender(
    <Markdown codeFences={[...fences]} walkthroughs={[...walks]}>
      {source}
    </Markdown>,
  );
  expect(screen.getByText("Second line")).toBeVisible();
  expect(
    container.querySelector('[data-highlighted="true"]'),
  ).toHaveTextContent("second");
});

it("keeps multiline fractions, matrices, Greek symbols and inline math separate from links", () => {
  const { container } = render(
    <Markdown>
      {
        "Inline $\\alpha_i$ and B.T@A.T. [Reference](https://example.org)\n\n$$\\frac{\\partial J}{\\partial w}=\\beta_i\n+\\gamma$$\n\n$$\\begin{bmatrix}1&2\\\\3&4\\end{bmatrix}$$"
      }
    </Markdown>,
  );
  expect(container.querySelectorAll(".katex-display")).toHaveLength(2);
  expect(container.querySelector(".katex-error")).toBeNull();
  expect(container.querySelector('a[href^="mailto:"]')).toBeNull();
  expect(
    container.querySelector('a[href="https://example.org"]'),
  ).not.toBeNull();
  expect(container.textContent).toContain("B.T@A.T");
});
