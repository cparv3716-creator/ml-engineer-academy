export function codeCompatibility(
  language: string,
  source: string,
): { runnable: boolean; reason: string } {
  if (language === "sql") {
    if (
      /\b(read_csv|read_parquet|sqlite_scan|postgres_scan|httpfs|ATTACH|COPY\s+\w+\s+FROM|INSTALL|LOAD)\b/i.test(
        source,
      )
    )
      return {
        runnable: false,
        reason:
          "Requires external files, an extension or a database connection. Use SQL Studio with an explicitly prepared dataset.",
      };
    return {
      runnable: true,
      reason:
        "Runs locally in DuckDB. SQL dialect differences may produce real errors; no source tables are invented.",
    };
  }
  if (!["python", "py"].includes(language))
    return {
      runnable: false,
      reason: "Read-only source; this lesson runner supports Python and SQL.",
    };
  if (/\b(torch|tensorflow|keras|cupy|jax|cuda)\b/.test(source))
    return {
      runnable: false,
      reason:
        "Requires a native ML framework or accelerator. Run in a configured native CPython environment; GPU execution is not available here.",
    };
  if (
    /\b(subprocess|multiprocessing|concurrent\.futures|venv|socket|psycopg|sqlalchemy|boto3|google\.colab|joblib\.load)\b|\b(__import__|eval|exec)\s*\(/.test(
      source,
    )
  )
    return {
      runnable: false,
      reason:
        "Requires native process, service, filesystem, or environment capabilities. Use trusted native CPython; authenticated server execution is available separately in Coding Studio.",
    };
  if (
    /\b(open|read_csv|read_excel|read_parquet|read_json|read_text|write_text|to_excel|to_parquet|savefig|load|dump)\s*\(\s*[rbuUfF]*['"]|\b(Path|TemporaryDirectory|NamedTemporaryFile|tempfile|pathlib)\b/.test(
      source,
    )
  )
    return {
      runnable: false,
      reason:
        "Requires files or a prepared local dataset. Browser Python has an isolated virtual filesystem, not access to files referenced by the curriculum.",
    };
  if (/\b(requests\.(get|post|put|delete)|urlopen|fetch)\s*\(/.test(source))
    return {
      runnable: false,
      reason:
        "Requires network or authenticated API access. This inline runner does not supply credentials or bypass browser CORS.",
    };
  return {
    runnable: true,
    reason:
      "Runs in browser Pyodide. Packages load on demand where supported; unavailable imports return actual runtime errors. Only run code you trust.",
  };
}
