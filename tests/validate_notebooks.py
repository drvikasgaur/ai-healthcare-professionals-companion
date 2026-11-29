"""Run each companion notebook in a fresh kernel; no external API access is required."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient

folder = Path(__file__).resolve().parents[1] / 'notebooks'
for path in sorted(folder.glob('*.ipynb')):
    nb = nbformat.read(path, as_version=4)
    NotebookClient(nb, timeout=240, kernel_name='python3', allow_errors=False, resources={'metadata': {'path': str(folder)}}).execute()
    print('PASS:', path.name)
print('All four notebooks passed.')
