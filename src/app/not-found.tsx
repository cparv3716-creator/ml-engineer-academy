import Link from "next/link";
export default function NotFound() {
  return (
    <div className="empty panel">
      <p className="eyebrow">404 · OFF THE PATH</p>
      <h1>This lesson hasn’t been mapped yet.</h1>
      <p>Head back to your learning roadmap to find your next step.</p>
      <Link href="/roadmap" className="button button-primary">
        Explore roadmap
      </Link>
    </div>
  );
}
