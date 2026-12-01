# STAT 364 textbook

A Quarto book for Lizhen Shi's large language models course at Northwestern University.

**Status:** initial scaffold. Chapter 1 contains a short runnable example. Chapters 2–8 are clearly marked outlines; the textbook is not complete.

## Edit and preview locally

Install [Quarto](https://quarto.org/docs/get-started/) and Python 3.12. Clone this repository and run these commands from its root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
quarto preview
```

On Windows, activate with `.venv\Scripts\activate` instead.

To build the entire book:

```bash
quarto render --to html
```

Output goes to `_book/`, which is intentionally ignored by Git. This repository uses GitHub Actions, not the alternative `main /docs` publishing method.

## Build checks and publishing

Every push to `main` and pull request builds the book, executes the lightweight chapter code, and checks local HTML links. The resulting book is uploaded as an artifact.

One-time website setup:

1. Open [Settings → Pages](https://github.com/Lizhen0909/stat364-textbook/settings/pages).
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. Open **Actions → Build and publish textbook → Run workflow**.
4. Select `main`, check **Publish to GitHub Pages**, and run the workflow.

After deployment succeeds, the book will be at https://Lizhen0909.github.io/stat364-textbook/.

Subsequent pushes run build checks. To update the public website, run the workflow again with the publish option selected. A build without that option does not deploy.

## Files

- `_quarto.yml`: title, chapter ordering, navigation, and output settings
- `index.qmd`: preface and tentative course schedule
- `chapters/`: textbook chapters
- `notebooks/`: downloadable companion notebooks
- `project.qmd`: tentative final-project guide
- `styles.css`: small readability adjustments
- `requirements.txt`: lightweight build dependencies
- `.github/workflows/publish.yml`: build checks and optional publishing

Use fenced `{python}` blocks for code executed at render time and fenced `python` blocks for display-only code. Keep GPU training and API-dependent experiments in companion notebooks instead of the website build.

## License

No license has been selected yet.
