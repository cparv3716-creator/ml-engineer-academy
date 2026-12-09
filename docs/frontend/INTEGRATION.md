# Frontend integration

See [current integration status](INTEGRATION_STATUS.md) for verification and limitations. The backend contract is [../frontend-integration.md](../frontend-integration.md), with authoritative shapes in [../../api/openapi.json](../../api/openapi.json).

## Curriculum and lesson content

`src/lib/curriculum.ts` imports `content/curriculum/manifest.json` directly. `adaptManifest(unknown)` validates schema 1.0.0, all required metadata, unique IDs/slugs/paths/orders, prerequisite references and cycles. Tracks/modules sort by order. All 18 tracks and 54 modules are visible. Only published entries are links, searchable lesson results and renderable lessons. Planned entries never receive generated content.

`src/lib/lesson-content.server.ts` accepts a lesson ID only, checks publication, resolves the manifest path beneath `content/curriculum/lessons`, checks lexical and real paths against traversal/symlink escapes, limits files to 1 MiB and checks frontmatter ID/status. Keep the curriculum files available at build and runtime. An absent/planned/unknown lesson returns 404. Invalid authored content fails closed through the route error boundary.

MDX is parsed as data, never compiled or evaluated. Imports, exports, expressions, spread/dynamic attributes, arbitrary HTML, unsafe URLs and unapproved fenced-code languages are rejected. Supported blocks are ordinary Markdown/GFM/math and standalone literal components:

```mdx
<MiniRegression />

<LessonMediaBlock
  type="diagram"
  title="Training flow"
  steps='["Data","Fit","Evaluate"]'
/>

<LessonMediaBlock
  type="image"
  src="/lesson-image.png"
  alt="Descriptive alternative"
/>

<LessonMediaBlock
  type="video"
  src="https://www.youtube-nocookie.com/embed/VIDEO_ID"
  title="Lesson video"
/>
```

Images require HTTPS or a local absolute path; videos permit only validated YouTube privacy-enhanced or Vimeo embed URLs. Components must be empty top-level blocks. See `approvedCodeLanguages` and `trustedLessonComponents` for explicit allowlists. Authored code remains display data until the learner copies it to a separate execution environment.

## Authenticated code execution

Set `NEXT_PUBLIC_EXECUTION_API_URL=http://127.0.0.1:8000` to the backend **origin**, with no application path, credentials or query. Empty uses same-origin `/api/v1/code/run` and requires a deployment proxy. Public environment values are visible to the browser and captured at build time. Never put tokens or private keys in them.

The actual backend requires RS256 JWTs issued by its configured identity provider. It has no login/token endpoint. This frontend supplies the interface, not invented credentials. Wrap the app's client subtree with `ExecutionAuthProvider` inside your real identity SDK's provider, then inject a callback:

```tsx
"use client";
import { ExecutionAuthProvider } from "@/components/execution-auth";
import type { AccessTokenProvider } from "@/lib/execution-auth";

// Supply this callback from your real identity SDK. Return null while signed out.
export function AuthenticatedExecution({
  getAccessToken,
  children,
}: {
  getAccessToken: AccessTokenProvider;
  children: React.ReactNode;
}) {
  return (
    <ExecutionAuthProvider getAccessToken={getAccessToken}>
      {children}
    </ExecutionAuthProvider>
  );
}
```

The callback receives `signal` and should request/refresh an access token for the backend's actual issuer/audience. The frontend does not verify JWT signatures; FastAPI owns RS256 verification. Token values are never persisted, logged or included in errors. With no callback/session, Python server/C++/Java display an authentication requirement before any HTTP submission. Browser Pyodide Python and DuckDB SQL need no backend identity.

The client POSTs `{language, code, stdin, timeout_seconds}` with `Authorization: Bearer <access token>`. Languages: python/cpp/java; deadline: integer 1-30 seconds. It validates code/stdin limits, all five response statuses, nullable exit codes and private artifact metadata. `completed` with a nonzero exit code displays a compiler/runtime error. stdout/stderr retain line breaks. HTTP 401 prompts sign-in, 429 exposes Retry-After, and 503 reports unavailable infrastructure. No automatic execution retries occur.

HTTP requests allow 65 seconds for infrastructure plus execution, separately from the program deadline. Stop aborts the HTTP request; the backend job may continue until its deadline. No server cancellation API exists. Identity retrieval is bounded by the same timeout. Backend CORS must allow the exact frontend origin and Authorization/Content-Type, and expose Retry-After/X-Request-ID. The default backend localhost:3000 CORS entry does not automatically include 127.0.0.1:3000.

Remote artifacts are private metadata, not inline data or public URLs. This integration displays metadata only; authenticated artifact-content downloading remains unimplemented. Browser plots/DataFrames continue using their existing local artifact renderer.

## Local progress

Progress remains under `mlea.progress.v1`; notebook source remains under `mlea.notebook`. Completion/bookmarks for the former `linear-regression` lesson map to `supervised-simple-linear-regression`. Notes and revision dates copy to the canonical ID only when no canonical value exists; original records are retained. Scores, study sessions, goals and project records remain intact. Migration runs on local load and validated backup restore. Old regression URLs redirect to the canonical published route.

`ProgressStorage` remains the extension boundary. No identity-backed cloud writes or synchronization are claimed. Future sync requires explicit account boundaries, migration/conflict policies and verified persistence, not only an API URL.

## Tutor

`NEXT_PUBLIC_TUTOR_API_URL` remains an optional full endpoint for the existing future tutor adapter. No endpoint means no network request. Never put an LLM key in public variables. Add authentication and a server-owned proxy before connecting a provider.

## Repeatable transport simulation

The frontend-owned stand-in answers selected contract fixtures and never executes code or verifies JWTs. It is not part of the application and must never be deployed as its backend. No Postman workspace binding or publication is required. The maintained contract is the checked-in FastAPI OpenAPI document; no authenticated Postman workspace was used for owner-mock discovery.

```powershell
postman simulation run tests/fixtures/execution/execution.sim.yaml --port 4010 --no-history --output ndjson
# In another terminal:
$env:EXECUTION_SIMULATION_ORIGIN = 'http://localhost:4010'
npm test
Remove-Item Env:EXECUTION_SIMULATION_ORIGIN
```

Without that environment variable the optional HTTP simulation test is explicitly skipped. Ordinary unit/component tests always exercise the transport boundary with fetch fixtures. The simulation credential is opaque, deliberately not a JWT, and the HTTP test refuses non-local origins. Neither test path bypasses production authentication or establishes backend isolation/auth correctness.
