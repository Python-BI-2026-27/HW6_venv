# HW 6. Virtual environments

## Tested on:
- Operating system: Ubuntu 26.04.1 LTS (WSL2 on Windows)
- WSL2 kernel: 6.18.33.2-microsoft-standard-WSL2
- Environment manager: Mamba 2.9.0
- Python: 3.13.18

## Files:
- `pain.py` - the original script 
- `environment.yaml` - the Python environment and required libraries
- `setup_env.py` - fixes compatibility problems 
- `README.md` — instructions for running the script

To reproduce Joe's analysis, make sure that Git and Mamba are installed on your system. Clone this repository from GitHub and open an Ubuntu terminal in the repository's root directory. The following instructions describe how to create the required environment, prepare the compatibility modules, and run the original script without modifying pain.py.

## How to run

### 1. Create the virtual environment using the provided configuration file:

```bash
mamba env create -f environment.yaml
```

### 2. Activate the environment:

```bash
mamba activate pain
```

### 3. Run the setup script:

```bash
python setup_env.py
```
This script creates the compatibility modules required by pain.py, applies a compatibility patch to pandas, and verifies the required functionality.

### 4. Run the original script:

```bash
python pain.py
```
If everything works correctly, the following message will be displayed:
```
✨❤ Всё работает, ты больш(ой/ая) молодец!!! ✨❤
```

## Compatibility fixes

- annotationlib: Python 3.13 does not provide this module in its standard library. A compatibility module was created using typing_extensions.
- google namespace: A local namespace package was created to support the import google statement.
- Biopython: The legacy Bio.SubsMat.MatrixInfo module is no longer available in the installed Biopython version. A compatible implementation of the BLOSUM62 substitution matrix was added using the modern Bio.Align.substitution_matrices API.
- Pandas: The original script uses a set as a DataFrame index, which is not supported by the installed pandas version. The relevant validation was patched to convert the set into a sorted list.

# Part 2. 

I went to see Anna Karenina at the Maly Theatre.

![Taking a break](photo.jpg)