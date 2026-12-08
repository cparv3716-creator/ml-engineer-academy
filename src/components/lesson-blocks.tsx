"use client";
import Image from "next/image";
import { useState } from "react";
import { mse } from "@/lib/labs";
export type LessonMedia =
  | { type: "image"; src: string; alt: string; caption?: string }
  | { type: "video"; src: string; title: string }
  | { type: "diagram"; title: string; steps: string[] };
export function LessonMediaBlock({ media }: { media: LessonMedia }) {
  if (media.type === "video") {
    let allowed = false;
    try {
      const url = new URL(media.src);
      allowed =
        url.protocol === "https:" &&
        ((url.hostname === "www.youtube-nocookie.com" &&
          /^\/embed\/[\w-]+$/.test(url.pathname)) ||
          (url.hostname === "player.vimeo.com" &&
            /^\/video\/\d+$/.test(url.pathname)));
    } catch {}
    return allowed ? (
      <figure className="lesson-media">
        <iframe
          title={media.title}
          src={media.src}
          loading="lazy"
          allow="fullscreen; picture-in-picture"
          allowFullScreen
          sandbox="allow-scripts allow-same-origin allow-presentation"
          referrerPolicy="strict-origin-when-cross-origin"
        />
        <figcaption>{media.title}</figcaption>
      </figure>
    ) : (
      <p role="alert">This video source is not on the approved embed list.</p>
    );
  }
  if (media.type === "image")
    return (
      <figure className="lesson-media">
        <Image
          src={media.src}
          alt={media.alt}
          width={960}
          height={540}
          unoptimized
          style={{ width: "100%", height: "auto" }}
        />
        <figcaption>{media.caption}</figcaption>
      </figure>
    );
  return (
    <figure className="lesson-media">
      <figcaption>{media.title}</figcaption>
      <ol className="flow-diagram">
        {media.steps.map((step, i) => (
          <li key={`${i}-${step}`}>
            <span>{i + 1}</span>
            {step}
          </li>
        ))}
      </ol>
    </figure>
  );
}
export function MiniRegression() {
  const [slope, setSlope] = useState(1),
    [intercept, setIntercept] = useState(0);
  const x = [0, 1, 2, 3, 4, 5],
    y = [1, 2.5, 5, 6.2, 9, 10.5],
    pred = x.map((v) => slope * v + intercept);
  const px = (x: number) => 40 + x * 65,
    py = (y: number) => 190 - y * 13;
  return (
    <div className="mini-lab">
      <svg
        viewBox="0 0 400 230"
        role="img"
        aria-label={`Six observations and a prediction line with slope ${slope} and intercept ${intercept}`}
      >
        <defs>
          <clipPath id="mini-regression-clip">
            <rect x="35" y="15" width="340" height="180" />
          </clipPath>
        </defs>
        <path
          d="M40 15V190H375"
          fill="none"
          stroke="var(--muted)"
          strokeWidth="1"
        />
        <text x="200" y="219" fill="var(--muted)" fontSize="11">
          Input feature x
        </text>
        <g clipPath="url(#mini-regression-clip)">
          <line
            x1={px(0)}
            y1={py(intercept)}
            x2={px(5)}
            y2={py(5 * slope + intercept)}
            stroke="var(--green)"
            strokeWidth="2"
          />
          {x.map((v, i) => (
            <g key={v}>
              <line
                x1={px(v)}
                y1={py(y[i])}
                x2={px(v)}
                y2={py(pred[i])}
                stroke="var(--muted)"
                strokeDasharray="3 3"
              />
              <circle cx={px(v)} cy={py(y[i])} r="4" fill="#c49872" />
            </g>
          ))}
        </g>
      </svg>
      <div className="mini-controls">
        <label>
          Slope: {slope.toFixed(1)}
          <input
            type="range"
            min="0"
            max="4"
            step="0.1"
            value={slope}
            aria-label="Lesson regression slope"
            onChange={(e) => setSlope(Number(e.target.value))}
          />
        </label>
        <label>
          Intercept: {intercept.toFixed(1)}
          <input
            type="range"
            min="-3"
            max="3"
            step="0.1"
            value={intercept}
            aria-label="Lesson regression intercept"
            onChange={(e) => setIntercept(Number(e.target.value))}
          />
        </label>
      </div>
      <p role="status">
        Mean squared error: <strong>{mse(y, pred).toFixed(3)}</strong>. Dashed
        lines show residuals.
      </p>
    </div>
  );
}
