# Validation report

The current interactive-engine validation is recorded in [INTERACTIVE_DELIVERY.md](INTERACTIVE_DELIVERY.md). The reports below are retained as historical evidence.

This is the historical MVP report. See [INTEGRATION_STATUS.md](INTEGRATION_STATUS.md) for the 9 December unified-curriculum integration results (103 unit/component tests, an additional optional HTTP simulation test, and 18 production browser workflows).

Verified on 8 December 2026, using Node 24 on Windows. No backend or AI service was connected.

| Check                          | Result                        |
| ------------------------------ | ----------------------------- |
| Strict TypeScript              | Passed                        |
| ESLint                         | Passed                        |
| Unit and component tests       | 38 passed                     |
| Full Chromium production suite | 15 passed, without retries    |
| Optimized production build     | Passed                        |
| Dependency audit               | Zero reported vulnerabilities |

The final duplicate-header CSV guard was additionally checked with the full unit suite and a fresh production build, followed by the two affected CSV browser workflows.

```powershell
npm run build
$env:PLAYWRIGHT_PRODUCTION = '1'
$env:CI = '1'
npm run test:e2e
```

The CI setting requires a fresh managed server rather than reusing an existing one. It permits one test retry for transient runtime CDN availability; the recorded 15-test production run passed on its first attempts.

## Automated coverage

- `npm run typecheck`: strict TypeScript boundaries and imports.
- `npm run lint`: Next.js, TypeScript and React hooks rules.
- `npm test`: manifest validation, malformed/duplicate content, CSV parsing and statistics, formula-safe export, progress backup validation, calendar streaks, stable softmax, entropy/MSE and all 23 lab calculations at parameter extremes. Component tests exercise quiz persistence, notes, bookmark and completion.
- `npm run test:e2e`: actual Chromium workflows for persistence across reload, keyboard global search, CSV cleaning, real Pyodide NumPy execution, real DuckDB SQL, mobile navigation/theme/overflow and missing tutor integration.
- `npm run build`: optimized App Router production compilation, type checking and prerendered routes.
- `npm audit`: installed dependency advisories. A clean audit is a point-in-time check, not a security guarantee.

## Browser checks

External runtime downloads are intentionally not mocked in the Python/SQL tests. First runs require internet access and allow longer timeouts. Service adapter tests do not certify an absent backend. Responsive checks cover 390, 768 and 1440 pixel widths for the dashboard, lesson, studio, datasets and visualization lab. Desktop/mobile screenshots were visually inspected. Tests also cover notebook variables, DataFrames, Matplotlib output, JavaScript/TypeScript workers, Python termination, cleaned CSV downloads, hydration readiness and all 23 chart views without browser exceptions.

## Release checks still required

Backend isolation/authentication/rate-limit verification, full curriculum validation, cloud persistence/auth integration, offline assets/CSP policy, assistive technology review, large-dataset profiling and cross-browser testing are outside this frontend MVP's current validation.
