export default function Loading() {
  return (
    <div role="status" className="loading-grid">
      <div className="skeleton" />
      <div className="skeleton" />
      <div className="skeleton" />
      <span className="sr-only">Loading your workspace…</span>
    </div>
  );
}
