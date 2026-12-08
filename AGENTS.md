# ML Engineer Academy - Project Instructions

Build a professional interactive learning platform for Machine Learning Engineers.

## Architecture

- apps/web: Next.js App Router, React, TypeScript, Tailwind CSS.
- apps/api: Python FastAPI backend.
- services/python-runner: Isolated Python execution service.
- content/curriculum: MDX lessons and structured curriculum metadata.
- docs: Architecture and technical documentation.

## Coding environments

- Python browser execution: Pyodide inside a Web Worker.
- Heavy Python execution: isolated ephemeral containers.
- SQL: DuckDB-WASM in the browser.
- Code editor: Monaco Editor.
- Mathematical rendering: KaTeX.
- Visualizations: Plotly and D3.

## API contract

GET /api/v1/health

POST /api/v1/code/python/run

Request:
{
  "code": "print(1 + 1)",
  "stdin": "",
  "timeout_seconds": 10
}

Response:
{
  "stdout": "2",
  "stderr": "",
  "exit_code": 0,
  "execution_time_ms": 10
}

The backend must never execute untrusted code directly in its API process.

## Agent ownership

Frontend:
- apps/web/**
- docs/frontend/**

Backend:
- apps/api/**
- services/python-runner/**
- docs/backend/**

Curriculum:
- content/curriculum/**
- docs/curriculum/**

Do not edit another agent's owned files.
Do not modify root configuration or shared architecture without coordinator approval.

## Quality requirements

- Production-quality code.
- Responsive and accessible interface.
- Proper error handling.
- Tests for important functionality.
- Document installation and execution.
- No fake functionality or misleading demos.
- Never commit secrets or API keys.
- Run relevant tests before committing.
- Commit changes on your assigned branch.
- Do not merge or push without coordinator approval.
