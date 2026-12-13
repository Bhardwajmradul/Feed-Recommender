# Project Results

## Day 2 - FastAPI service

- Health and recommendation endpoints implemented.
- Static catalog: 12 synthetic articles.
- Popularity-based placeholder ranking.
- Query parameter validation: 1 <= k <= 50.
- Muted-category filtering supported.
- Popularity fallback for unknown users.
- Automated tests: 13 passed, 0 failed.
- Test execution time: 0.32 seconds (local run).
- Known issue: TestClient dependency deprecation warning.

## Day 3 — Docker Containerisation

### Implementation
- Created a multi-stage Dockerfile using Python 3.11-slim.
- Separated builder and runtime environments.
- Used dependency-layer caching.
- Configured a non-root runtime user.
- Created `.dockerignore` to exclude unnecessary build-context files.

### Results

| Metric | Result |
|---|---|
| Cached image build time | 1.3 seconds |
| Image disk usage | 256 MB |
| Image content size | 55.2 MB |
| Health endpoint | 200 OK |
| Recommendation endpoint | 200 OK |
| Swagger documentation | 200 OK |
| Runtime user | app |
| uv available on runtime PATH | No |

### Interview recap

I containerised a FastAPI recommendation service using a multi-stage Docker build, separating build-time dependencies from runtime requirements. I optimised dependency-layer caching, excluded unnecessary build-context files and reduced security risks by running the application as a non-root user.