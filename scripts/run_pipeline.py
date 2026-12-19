"""Run the notebook's Python cells without Jupyter; save figures and text outputs."""
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault('MPLBACKEND', 'Agg')
os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'ip1-matplotlib'))
os.chdir(ROOT)
notebook_path = ROOT / 'IP1_notebook.ipynb'
notebook = json.loads(notebook_path.read_text(encoding='utf-8'))
namespace = {'__name__': '__main__'}
started = time.perf_counter()
count = 0
for index, cell in enumerate(notebook['cells']):
    if cell['cell_type'] != 'code':
        continue
    count += 1
    cell['outputs'] = []
    cell['execution_count'] = count
    source = ''.join(cell['source'])
    stream = io.StringIO()
    print(f'Cell {index + 1}/{len(notebook["cells"])}', flush=True)
    # Exceptions propagate: no successful notebook is written after a failed cell.
    with redirect_stdout(stream):
        exec(compile(source, f'IP1_notebook.ipynb:cell-{index + 1}', 'exec'), namespace)
    output = stream.getvalue()
    if output:
        cell['outputs'] = [{'output_type': 'stream', 'name': 'stdout', 'text': output.splitlines(True)}]
        print(output, end='')
notebook_path.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print(f'Completed {count} code cells in {time.perf_counter() - started:.1f}s. See resultados/.')
