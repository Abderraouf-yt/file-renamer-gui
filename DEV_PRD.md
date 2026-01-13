# Product Requirements Document: DevOps Lifecycle Maturity

## 1. Executive Summary
**Project Name:** File Renamer - DevOps Professionalization
**Objective:** Transform the existing local Python prototype into a production-grade software artifact by implementing automated quality assurance, reliable build processes, and Continuous Integration/Continuous Deployment (CI/CD) pipelines.
**Target Audience:** DevOps Engineers, Release Managers, and Python Developers seeking a reference architecture for reliable desktop app delivery.

## 2. Problem Statement
Currently, the `file_renamer.py` application is a "works on my machine" script. It suffers from:
*   **Lack of Verification:** No automated tests exist. Bugs are found manually or by users in production.
*   **Inconsistent Quality:** No coding standards are enforced, leading to potential maintenance debt.
*   **Manual Delivery:** Distributing the app requires a developer to manually run build commands, which is error-prone and unscalable.

## 3. Goals & Scope
### 3.1 In-Scope
*   **Test Engineering:** creation of a robust unit test suite covering success paths and edge cases.
*   **Static Analysis:** Implementation of strict linting and formatting rules.
*   **CI Pipeline:** Automated execution of tests and linters on every code change.
*   **CD Pipeline:** Automated packaging (PyInstaller) and release generation (GitHub Releases) for versioned tags.

### 3.2 Out-of-Scope
*   Adding new UI features to the application itself.
*   Cloud infrastructure provisioning (Terraform/AWS) *for this specific phase* (reserved for future iterations).

## 4. Technical Specifications

### 4.1 Automated Testing
*   **Framework:** `pytest`
*   **Coverage Target:** >90% code coverage for `rename_files` logic.
*   **Test Cases:**
    *   Basic renaming (prefix, suffix).
    *   Space replacement handling.
    *   Dry-run verification (ensure no changes on disk).
    *   Error handling (missing folders, permission denied).

### 4.2 Quality Assurance
*   **Linter:** `ruff` (for speed and comprehensive rule sets).
*   **Formatter:** `black` or `ruff format`.
*   **Configuration:** Enforced via `pyproject.toml`.

### 4.3 CI/CD Workflow (GitHub Actions)
*   **Trigger:** Push to `main` and Pull Requests.
*   **Job 1: Quality Check:** Runs `ruff check` and `pytest`. Blocks merge on failure.
*   **Job 2: Build & Release (On Tag):**
    *   Trigger: Only on tags starting with `v*` (e.g., `v1.0.0`).
    *   Action: Uses `PyInstaller` to generate a single-file `.exe`.
    *   Output: Uploads the `.exe` to a GitHub Release.

## 5. Implementation Roadmap
1.  **Phase 1: Foundation:** Setup `pyproject.toml`, install `pytest`/`ruff`, write initial tests.
2.  **Phase 2: Local Automation:** Create a `Makefile` or task runner (e.g. `invoke`) to run all checks locally.
3.  **Phase 3: Pipeline Construction:** Write `.github/workflows/ci.yml`.
4.  **Phase 4: Release Automation:** Add CD steps for artifact generation.

## 6. Success Metrics
*   **Reliability:** CI pipeline passes 100% of the time for valid code.
*   **Speed:** Feedback loop (lint+test) takes < 2 minutes.
*   **deliverability:** A fully functional `.exe` is generated automatically upon tagging a release.
