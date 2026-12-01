# Environment migration and validation

## Design

- Python 3.12 series; uv 0.13.9 or newer (CI tests 0.13.9). Lockfiles fix package versions, not the Python patch release.
- Preserves key STAT 359 direct versions: NumPy 1.26.4, SciPy 1.13.1, Gensim 4.3.3, PyTorch 2.7.1, Transformers 4.52.4, Datasets 3.6.0. This is a compatibility baseline, not a recommendation that these are the newest releases.
- Transitive dependencies were resolved again with uv; this is not a byte-for-byte conversion of poetry.lock.
- Gensim 4.3.3 declares NumPy <2 and SciPy <1.14; retain those constraints until the embeddings examples are deliberately migrated.
- An initial smoke test caught PyArrow 26 requiring NumPy 2 at import time. Both projects now pin the previous course's PyArrow 20.0.0.
- The apps group includes HTTPX SOCKS support so imports work on networks configured with a SOCKS proxy.
- Root environment uses CPU PyTorch wheels on Linux/Windows and the PyPI macOS ARM build. NVIDIA packages are isolated in the GPU project's lockfile.
- The book-only group shares NumPy 1.26.4, replacing the previous NumPy >=2 requirements.txt.

## Validation scope

The automated check imports the requested packages, verifies NumPy/PyTorch interoperability, executes forward/backward on a randomly initialized tiny GPT-2 model, and trains a tiny Gensim embedding. It requires no downloaded models or credentials. Optional groups add import checks; they do not exercise an Ollama server or remote API.

GitHub Actions runs the core checks on Linux x86-64, Windows x64, and macOS ARM (macos-15), plus optional groups on Linux. Consult the latest workflow result for the actual pass/fail status rather than assuming a configured job passed. The book job renders all chapters and checks local links/resources.

Local Jupyter kernel execution was blocked by this workspace’s network-interface restrictions. CI executes the verification notebook using a Python 3 kernel on each supported operating system; students select their registered STAT 364 kernel. The notebook reuses the same check function as CI.

## GPU limitations

The Linux NVIDIA environment is a candidate configuration: its dependency resolution and lockfile consistency are checked, but no GPU is available in the local build environment or the standard CI runners. CUDA execution, LoRA training, and 4-bit quantization must be validated on the intended course GPU before assigning a lab. The `--gpu` and `--quantization` checks are supplied for that validation. No cloud resources were provisioned.

Intel Macs and Windows ARM are not supported by this pinned PyTorch configuration. Provide a course remote environment rather than asking students to invent dependency substitutions.

## Before assigning labs

Run each full assignment with its selected environment, confirm hardware/memory needs and model-download access, and publish any external-service instructions. Preserve tested dependency versions during the quarter unless a deliberate update is needed.
