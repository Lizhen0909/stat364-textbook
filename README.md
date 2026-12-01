# STAT 364 textbook

Quarto textbook and uv-managed course environments for Lizhen Shi's large language models course at Northwestern University.

**Content status:** Chapter 1 is a full draft covering language modeling, n-grams, and word embeddings, based on the STAT 359 Lecture 2 and 3 slides. Chapters 2–8 remain outlines. The environment and setup guide are ready for the validation described in [ENVIRONMENT_VALIDATION.md](ENVIRONMENT_VALIDATION.md).

## Student setup

Install **uv 0.13.9 or newer**, clone this repository, and run from its root:

```bash
uv sync --locked
uv run --locked python scripts/check_environment.py
uv run --locked python -m ipykernel install --user --name stat364 --display-name "Python (STAT 364)"
uv run --locked jupyter lab
```

Select **Python (STAT 364)** and run `notebooks/00-environment-check.ipynb`.

See [Getting Started](https://lizhen0909.github.io/stat364-textbook/setup.html) or [its source](setup.qmd) for Windows/macOS/Linux instructions, optional groups, GPU setup, and troubleshooting. Python is restricted to 3.12; uv downloads it if needed. The root environment uses CPU PyTorch on Windows/Linux and the macOS build on Apple Silicon.

- `--group apps`: sentence-transformers, LangChain, Ollama integration
- `--group viz`: additional visualization tools
- `environments/gpu`: separate Linux NVIDIA project with its own lockfile; hardware validation required before use

Retain group flags on `uv run` commands to preserve optional packages. Do not edit lockfiles manually.

## Preview and build the book

Install Quarto, then:

```bash
uv sync --locked --only-group book
uv run --locked --only-group book quarto preview
```

Full build and link check:

```bash
uv run --locked --only-group book quarto render --to html
uv run --locked --only-group book python scripts/check_links.py
```

This book-only sync removes core-only packages from `.venv`; restore them with `uv sync --locked`. Output goes to ignored `_book/`. `pyproject.toml` and `uv.lock` replace the old, loosely constrained `requirements.txt`.

## CI and publishing

Pushes and pull requests render the book and run core smoke checks on Linux, Windows, and Apple Silicon macOS. Linux also checks the optional groups. These checks do not test actual GPU hardware or external model services.

To publish: set **Settings → Pages → Source: GitHub Actions**, then open **Actions → Build and publish textbook → Run workflow**, select `main`, and check **Publish to GitHub Pages**. Publishing waits for environment checks and the book build. Successful pushes to main now publish automatically after all checks pass; pull requests only validate. The manual publishing option remains available.

Website: https://lizhen0909.github.io/stat364-textbook/

## Maintenance

Keep Python/package changes separate from lesson changes where possible. Update the lockfile with uv, rerun environment checks and representative lessons, then commit configuration and lockfiles together. The migration preserves key STAT 359 direct dependency versions, not every transitive version. STAT 359 is unchanged. See [validation notes](ENVIRONMENT_VALIDATION.md) for rationale and limitations.

No license has been selected yet.
