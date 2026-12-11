# How to run pain.py without pain

Tested on macOS 26.7.3 (Apple Silicon, arm64) with Python 3.14.7. Run these steps from the repository root in the same terminal.

## Errors and fixes

*The first run stopped at `import google` with `ModuleNotFoundError`. The script only imports `google`, so I looked for a package that supplies that namespace. The Protobuf examples import from `google.protobuf`, so I tried `protobuf`. After adding it, I checked `python -c "import google"` before rerunning the script.* [Protobuf documentation](https://protobuf.dev/getting-started/pythontutorial/)

*The next two imports, `cv2` and `Bio`, needed `opencv-python-headless` and `biopython`, respectively.*

*The next error was `No module named 'Bio.SubsMat'`. Biopython 1.80 removed the module, so I restored the original files from 1.79. Pandas then raised an `ImportError` for `float32[pyarrow]`, which I resolved by installing `pyarrow`. Finally, `ValueError: index cannot be a set` meant I needed to convert the set to a sorted list in the virtual environment's pandas package.*

## 1. Set up the environment

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install --only-binary=:all: -r requirements.txt
```

## 2. Restore Bio.SubsMat

Copy the original `Bio.SubsMat` files from Biopython 1.79 into the virtual environment. `MatrixInfo.py` contains the `blosum62` matrix used by the script.

```bash
hw6_site_packages=$(.venv/bin/python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
hw6_subsmat="$hw6_site_packages/Bio/SubsMat"
hw6_source="https://raw.githubusercontent.com/biopython/biopython/048c4cdd717e9eb56affaaf66275b90d7dc274e9/Bio/SubsMat"
mkdir -p "$hw6_subsmat"
for filename in __init__.py FreqTable.py MatrixInfo.py; do
    curl -fsSL "$hw6_source/$filename" -o "$hw6_subsmat/$filename"
done
```

## 3. Fix the pandas index

The command changes one line in the virtual environment's pandas package and keeps a backup at `frame.py.bak`.

```bash
sed -i.bak 's/raise ValueError("index cannot be a set")/index = sorted(index)/' \
    "$hw6_site_packages/pandas/core/frame.py"
```

## 4. Run the script

```bash
python pain.py
```

The script prints its success message and exits with status 0.

## A break in Voronezh

If I'd had more time to rest when this homework was assigned, I might have had the energy to hand it in on time. That month was packed with work and coursework. I only got back to my older Python assignments this week, after the soft deadline had already passed.

This week I went back to my hometown, Voronezh, for work. I was part of a great team of teachers running workshops in biology, chemistry, and computer science, all connected to agriculture and agribusiness. The idea was to give school students from the Voronezh region a chance to try these subjects in practice and see what a career in that field could look like.

My family lives in Voronezh, so I got to spend time with them outside work. It was good to be home and catch my breath. Now I'm making one last push to finish the semester and get these assignments in before the hard deadline.
