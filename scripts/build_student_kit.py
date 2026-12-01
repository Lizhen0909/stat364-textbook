"""Package the student environment files as downloads/stat364-env.zip in the rendered book.

Runs as a Quarto post-render step. Students download this zip instead of the repository.
"""
import os
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
output = root / os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_book")
target = output / "downloads" / "stat364-env.zip"

# (source in the repository, path inside the zip)
FILES = [
    ("pyproject.toml", "stat364/pyproject.toml"),
    ("uv.lock", "stat364/uv.lock"),
    (".python-version", "stat364/.python-version"),
    ("scripts/check_environment.py", "stat364/check_environment.py"),
    ("notebooks/00-environment-check.ipynb", "stat364/00-environment-check.ipynb"),
    ("environments/gpu/pyproject.toml", "stat364/gpu/pyproject.toml"),
    ("environments/gpu/uv.lock", "stat364/gpu/uv.lock"),
    ("environments/gpu/.python-version", "stat364/gpu/.python-version"),
]

target.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as kit:
    for source, name in FILES:
        kit.write(root / source, name)
print(f"Wrote {target.relative_to(root)}")
