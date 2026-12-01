# STAT 364 textbook

Quarto textbook and uv-managed course environments for Lizhen Shi's large language models course at Northwestern University.

**Content status:** Chapter 1 is a full draft covering language modeling, n-grams, and word embeddings, based on the STAT 359 Lecture 2 and 3 slides. Chapters 2–8 remain outlines. The environment and setup guide are ready for the validation described in [ENVIRONMENT_VALIDATION.md](ENVIRONMENT_VALIDATION.md).

## Student setup

Students do not clone this repository. Each book build runs `scripts/build_student_kit.py` (a Quarto post-render step), which packages the student files into `_book/downloads/stat364-env.zip`:

| In the zip | Source in this repository |
|---|---|
| `stat364/pyproject.toml`, `uv.lock`, `.python-version` | Root files |
| `stat364/check_environment.py` | `scripts/check_environment.py` |
| `stat364/00-environment-check.ipynb` | `notebooks/00-environment-check.ipynb` |
| `stat364/gpu/` | `environments/gpu/` |

The published zip is at https://lizhen0909.github.io/stat364-textbook/downloads/stat364-env.zip, and the [Getting Started](setup.qmd) page links to it. Students unzip it, run `uv sync --locked` inside the `stat364` folder, and run `uv run --locked python check_environment.py`. When the environment changes, push the updated lockfile, let the site republish, and tell students to download the zip again.

- `--group apps`: sentence-transformers, LangChain, Ollama integration
- `--group viz`: additional visualization tools
- `environments/gpu`: separate Linux NVIDIA project with its own lockfile; hardware validation required before use

`colab/stat364-gpu-setup.ipynb` is the Colab GPU setup notebook. Getting Started links to it through Colab's GitHub viewer, so it must stay at that path on `main`. It is kept out of `notebooks/` because CI executes every notebook there and this one only runs on Colab.

To test locally from this repository instead, run `uv sync --locked` and `uv run --locked python scripts/check_environment.py` from the root. Do not edit lockfiles manually.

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

This book-only sync removes core-only packages from `.venv`; restore them with `uv sync --locked`. Output goes to ignored `_book/`. When later chapters execute PyTorch examples during rendering, update the publishing workflow to include the core dependencies. `pyproject.toml` and `uv.lock` replace the old, loosely constrained `requirements.txt`.

## CI and publishing

Pushes and pull requests render the book and run core smoke checks on Linux, Windows, and Apple Silicon macOS. Linux also checks the optional groups. These checks do not test actual GPU hardware or external model services.

To publish: set **Settings → Pages → Source: GitHub Actions**, then open **Actions → Build and publish textbook → Run workflow**, select `main`, and check **Publish to GitHub Pages**. Publishing waits for environment checks and the book build. Successful pushes to main now publish automatically after all checks pass; pull requests only validate. The manual publishing option remains available.

Website: https://lizhen0909.github.io/stat364-textbook/

## Maintenance

Keep Python/package changes separate from lesson changes where possible. Update the lockfile with uv, rerun environment checks and representative lessons, then commit configuration and lockfiles together. The migration preserves key STAT 359 direct dependency versions, not every transitive version. STAT 359 is unchanged. See [validation notes](ENVIRONMENT_VALIDATION.md) for rationale and limitations.

No license has been selected yet.
