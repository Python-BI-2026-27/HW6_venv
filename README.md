# HW 6. Reproducing Joe's analysis

`pain.py` runs unmodified after the four steps below.

## Tested on

| | |
|---|---|
| OS | Ubuntu 24.04.5 LTS, x86_64 (kernel 6.18) |
| Package manager | `micromamba` 2.10.0 with the `conda-forge` channel (`mamba` / `conda` work the same way) |
| Python | 3.14.10 from `conda-forge` |

The pip-only variant was additionally checked against CPython 3.14.6.

## How to run it

### 1. Create the environment

```bash
mamba env create -f environment.yaml
mamba activate joes-pain
```

`micromamba create -y -f environment.yaml && micromamba activate joes-pain` works as well.

<details>
<summary>Without conda/mamba</summary>

Any CPython **3.14 or newer** will do — older interpreters cannot even parse the file:

```bash
python3.14 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
</details>

### 2. Patch the two libraries that no longer behave the way Joe expects

```bash
python patch_environment.py
```

Expected output:

```
[ok] Biopython 1.88: .../site-packages/Bio/SubsMat re-created
[ok] pandas 3.1.2: 2 set-guard(s) relaxed in .../site-packages/pandas/core/frame.py
```

The script is idempotent, so running it twice does no harm. It must be re-run after every
fresh install of Biopython or pandas.

### 3. Run the analysis

```bash
python pain.py
```

### 4. Expected result

```
✨❤ Всё работает, ты больш(ой/ая) молодец!!! ✨❤
```

## What was broken, and why

### The interpreter

`pain.py` cannot run on anything below Python 3.14, and every feature it uses was added in a
different release — so the version requirement is set by the newest of them:

| Feature in `pain.py` | Added in |
|---|---|
| nested f-strings reusing the same quote character (PEP 701), `from typing import override` | 3.12 |
| `glob.translate`, `typing.TypeIs` | 3.13 |
| `from annotationlib import get_annotations, Format` (PEP 649/749) | **3.14** |

### The packages

| Import | Package to install | Comment |
|---|---|---|
| `pandas` | `pandas` | `dtype="float32[pyarrow]"` additionally needs `pyarrow` |
| `google` | `protobuf` | `google` is a namespace package; protobuf is what puts it on the path |
| `cv2` | `opencv-python-headless` | the headless build avoids the `libGL.so.1` system dependency. Plain `opencv-python` also works if `libgl1` and `libglib2.0-0` are installed |
| `Bio` | `biopython` | see below |

### The two things no version pin can fix

Both are handled by `patch_environment.py`, because `pain.py` itself may not be edited.

**1. `from Bio.SubsMat import MatrixInfo as matlist`**

The `Bio.SubsMat` package exists in Biopython 1.79 and is gone from 1.80 onwards. Pinning
Biopython 1.79 is not an option: it predates Python 3.14 by years and has no wheels for it.

Luckily only the *module* disappeared, not the data — modern Biopython still ships the same
matrices under `Bio.Align.substitution_matrices`, just as array-like objects instead of
dictionaries. The patch writes a small `Bio/SubsMat/MatrixInfo.py` back into the installed
package that re-exports them in the old `{(residue_a, residue_b): score}` form, which is
exactly what `Bio.pairwise2` reads.

`Bio.pairwise2` itself needs no patching: it is deprecated but still present in 1.88, and the
`BiopythonWarning` filter Joe wrote around the import hides the deprecation warning.

**2. `pd.DataFrame([1, 2, 3, 4], index={1, 2, 3, 4})`**

Since GH#47215 pandas rejects a `set` as `index` or `columns` with
`ValueError: index cannot be a set`, and every pandas release that has Python 3.14 wheels
already contains that guard. The patch rewrites the two guard clauses in
`pandas/core/frame.py` so that a set is sorted instead of rejected, which keeps the row order
deterministic.

## Part 2. Rest

<!-- TODO: добавить фото/историю про отдых -->
