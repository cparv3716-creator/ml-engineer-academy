"use client";
import { useEffect, useRef, useState } from "react";
import type { Data, Layout } from "plotly.js";
import { useProgress } from "./providers";
export function Plot({
  data,
  layout,
  label,
}: {
  data: Data[];
  layout?: Partial<Layout>;
  label: string;
}) {
  const ref = useRef<HTMLDivElement>(null),
    [error, setError] = useState("");
  const { theme } = useProgress();
  useEffect(() => {
    let active = true;
    const node = ref.current;
    let plotly: typeof import("plotly.js") | null = null;
    import("plotly.js-dist-min")
      .then((p) => {
        if (!active || !node) return;
        plotly = p.default;
        return plotly.react(
          node,
          data,
          {
            autosize: true,
            height: 350,
            margin: { l: 55, r: 25, t: 30, b: 55 },
            font: {
              family: "Arial, sans-serif",
              size: 11,
              color: theme === "dark" ? "#c5d5ca" : "#718078",
            },
            paper_bgcolor: "transparent",
            plot_bgcolor: "transparent",
            colorway: ["#4b9373", "#a1b0c6", "#d3a479", "#a391b7"],
            xaxis: {
              gridcolor: theme === "dark" ? "#2b3931" : "#eef1ee",
              zerolinecolor: "#d2ddd4",
            },
            yaxis: {
              gridcolor: theme === "dark" ? "#2b3931" : "#eef1ee",
              zerolinecolor: "#d2ddd4",
            },
            ...layout,
          },
          {
            responsive: true,
            displaylogo: false,
            modeBarButtonsToRemove: ["sendDataToCloud"],
          },
        );
      })
      .catch(() => {
        if (active)
          setError("Chart could not load. Refresh this page to retry.");
      });
    const resize = new ResizeObserver(() => {
      if (node && plotly) plotly.Plots.resize(node);
    });
    if (node) resize.observe(node);
    return () => {
      active = false;
      resize.disconnect();
      if (node && plotly) plotly.purge(node);
    };
  }, [data, layout, theme]);
  return error ? (
    <p role="alert" className="notice danger">
      {error}
    </p>
  ) : (
    <div className="plot" ref={ref} role="img" aria-label={label} />
  );
}
