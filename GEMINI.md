# File Renamer GUI & DevOps Maturity Project

## Project Overview
This project began as a Python-based Graphical User Interface (GUI) for batch file renaming. It is currently being transformed into a production-grade software artifact to demonstrate best practices in **DevOps maturity**, including automated testing, static analysis, and CI/CD pipelines.

## Key Features
- **Batch Renaming:** Add prefixes, suffixes, and replace spaces with underscores.
- **Modern UI:** Built with `ttkbootstrap` and `tkinterdnd2` for a polished, drag-and-drop experience.
- **DevOps Integrated:** (In Progress) Automated QA and delivery pipelines.

## Engineering Standards & Roadmap
We are evolving this project from a prototype to a mature product as defined in [DEV_PRD.md](DEV_PRD.md).
- **Phase 1: Foundation:** Automated testing with `pytest` and linting with `ruff`.
- **Phase 2: CI Pipeline:** GitHub Actions to verify every pull request.
- **Phase 3: Automated Delivery:** CD pipelines to build and release standalone binaries (`.exe`).

## Architecture & Code Structure
- **`file_renamer.py`**: The main application.
    - **`rename_files`**: Decoupled core logic (high-value target for unit testing).
    - **`FileRenamerApp`**: GUI implementation and event handling.
- **`DEV_PRD.md`**: Detailed roadmap for DevOps maturation.
- **`requirements.txt`**: Project dependencies.

## Setup & Development
### Installation
```bash
pip install -r requirements.txt
```

### Running the App
```bash
python file_renamer.py
```

### Quality Assurance (Upcoming)
```bash
# After Phase 1 setup:
pytest
ruff check .
```

