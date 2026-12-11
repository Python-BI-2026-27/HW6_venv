from pathlib import Path
import importlib.util

project_dir = Path(__file__).resolve().parent

# Provide the google namespace required by pain.py
google_dir = project_dir / "google"
google_dir.mkdir(exist_ok=True)

(google_dir / "__init__.py").write_text(
    "from pkgutil import extend_path\n"
    "__path__ = extend_path(__path__, __name__)\n",
    encoding="utf-8",
)

# Provide annotationlib compatibility for Python 3.13
(project_dir / "annotationlib.py").write_text(
    "from typing_extensions import get_annotations, Format\n",
    encoding="utf-8",
)

# Provide a compatibility module for the legacy Biopython MatrixInfo API
import Bio

subs_mat = Path(Bio.__file__).parent / "SubsMat"
subs_mat.mkdir(exist_ok=True)

(subs_mat / "__init__.py").write_text("", encoding="utf-8")

(subs_mat / "MatrixInfo.py").write_text(
    """
from Bio.Align import substitution_matrices

_matrix = substitution_matrices.load("BLOSUM62")

blosum62 = {
    (a, b): float(_matrix[a, b])
    for a in _matrix.alphabet
    for b in _matrix.alphabet
}
""",
    encoding="utf-8",
)

# Patch pandas to support set objects as DataFrame indices
pandas_spec = importlib.util.find_spec("pandas")
if pandas_spec is None or pandas_spec.origin is None:
    raise ImportError("Pandas is not installed.")

frame = Path(pandas_spec.origin).parent / "core" / "frame.py"
source = frame.read_text(encoding="utf-8")

old = 'raise ValueError("index cannot be a set")'
new = "index = sorted(index)"

if old in source:
    frame.write_text(source.replace(old, new, 1), encoding="utf-8")
elif new not in source:
    raise RuntimeError("Could not apply pandas compatibility patch.")

import pandas as pd

# Verify pandas compatibility
pd.DataFrame([1, 2, 3, 4], index={1, 2, 3, 4})
pd.Series([-1.5, 0.2, None], dtype="float32[pyarrow]")

# Verify that all required compatibility modules can be imported
import annotationlib
import warnings
from Bio import BiopythonDeprecationWarning

with warnings.catch_warnings():
    warnings.simplefilter("ignore", BiopythonDeprecationWarning)
    from Bio import pairwise2

from Bio.SubsMat import MatrixInfo

print("Environment is ready!")
