# Integration contracts

## Curriculum

Replace the demo manifest input in `src/lib/curriculum.ts` with the curriculum team's JSON and call `adaptManifest(unknown)` before rendering. Schema `1.0.0` is accepted; unsupported versions and malformed lessons throw. Tracks/modules sort by `order`. Only published lessons should be exposed when integrating a full manifest. Resolve paths server-side under the approved curriculum root; never accept arbitrary request paths. The current renderer reads sample strings, not filesystem paths.

The current lesson body contains all 21 requested section types. Add a server-side content resolver keyed by lesson ID and map trusted MDX to the existing MiniRegression and LessonMediaBlock components for charts, diagrams, images and approved video embeds. No files in `content/curriculum` are copied or modified.

## Code execution

Set `NEXT_PUBLIC_EXECUTION_API_URL` to the backend origin, without a trailing slash. Empty means same-origin. The adapter sends:

```http
POST /api/v1/code/run
Content-Type: application/json
```

```json
{ "language": "cpp", "code": "...", "stdin": "", "timeout_seconds": 10 }
```

```json
{
  "status": "completed",
  "stdout": "...",
  "stderr": "",
  "exit_code": 0,
  "execution_time_ms": 10,
  "artifacts": []
}
```

The role request specifies this generic endpoint. The repository's older `POST /api/v1/code/python/run` contract is not silently substituted. Browser Python runs independently. Coordinate generic C++/Java support with the backend team; the frontend must display service failures until that endpoint exists. Cross-origin deployments need backend CORS allowing the frontend origin and Content-Type. Authentication, quotas and abuse controls belong to the backend integration.

## AI tutor

`NEXT_PUBLIC_TUTOR_API_URL` is an optional full endpoint. The adapter POSTs `{ "message": "..." }`, expects `{ "answer": "..." }`, validates the response and aborts after 30 seconds. No endpoint means no network request. Public variables are visible to browsers: never put provider keys in them. Add a server-side authenticated proxy in the appropriate owned service before using an LLM provider.

## Progress

Implement `ProgressStorage.load/save` for a local replacement, or evolve the interface to async with explicit loading/error states when adding PostgreSQL/Supabase. Preserve `version` migration, export and identity boundaries. The existing UX must continue to say local until cloud writes and synchronization are actually implemented.

## Moving into apps/web

Move the app directory contents (excluding `.git`, `AGENTS.md`, `node_modules` and build/test artifacts) to `apps/web` after coordinator approval of the monorepo layout. Update package-manager workspace configuration at that time. No monorepo/backend configuration is assumed here.
