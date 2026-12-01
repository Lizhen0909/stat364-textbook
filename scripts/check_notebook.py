"""Execute the student verification notebook without committing machine-specific outputs."""
import nbformat
from nbclient import NotebookClient

notebook = nbformat.read('notebooks/00-environment-check.ipynb', as_version=4)
nbformat.validate(notebook)
NotebookClient(notebook, kernel_name='python3', timeout=180).execute()
print('Verification notebook executed successfully')
