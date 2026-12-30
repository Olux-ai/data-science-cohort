# Data Science Cohort — TS Academy

![Language](https://img.shields.io/badge/Jupyter_Notebook-97.8%25-F37626?style=flat&logo=jupyter&logoColor=white)
![Language](https://img.shields.io/badge/Python-2.2%25-3776AB?style=flat&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-In_Progress-brightgreen?style=flat)

A structured repository documenting my learning journey, coursework, lecture notes, and hands-on projects in the **TS Academy Data Science Cohort**.

---

## Repository Structure

| Folder / File | Description |
| :--- | :--- |
| [`Week1/`](./Week1) | Core setup and introductory scripts, including `hello.py` and the `fpl_data` dataset file. |
| [`import/`](./import) | Statistics for Data Science exercises focused on central tendency (`mean` and `median`). |
| [`loops/`](./loops) | Python control flow practice implementing loops across different functions. |
| [`test/`](./test) | Initial environment setup (Python, Git, VS Code) and introductory notebooks covering **Python**, **NumPy**, and **Pandas**. |
| [`ts-module1-python/`](./ts-module1-python) | **Module 1 Project:** A Gradebook CLI application featuring CSV file processing and statistical calculations. |
| [`PYTHON_FOR_BEGINNER'S_LECTURE_NOTE_2_chukwujekwu_anah.ipynb`](./PYTHON_FOR_BEGINNER'S_LECTURE_NOTE_2_chukwujekwu_anah.ipynb) | Class 1 Colab lecture notebook covering foundational Python concepts. |
| `.gitignore` | Configuration file to exclude unnecessary local files and datasets from version control. |

---

## Highlighted Project

### Gradebook CLI (`ts-module1-python/`)
The capstone exercise for Module 1 focuses on building a command-line interface (CLI) tool in Python that handles:
- **CSV Processing:** Reading, parsing, and managing structured student grade data.
- **Statistical Analysis:** Calculating summary metrics directly from the processed data.

---

## Dataset Setup

Some notebooks in this repository use the **Superstore** sales dataset from **Kaggle**. Because large datasets are excluded from version control, follow these steps to run those notebooks locally:

1. Download `Superstore.csv` from Kaggle.
2. Create a folder named `Data_sets` in the same directory as the notebooks folder.
3. Place `Superstore.csv` inside the `Data_sets` folder.

> **Windows & Git Bash Tip:** If you are using **Git Bash** on Windows, remember that file paths use forward slashes (`/`) instead of the backslashes (`\`) used in PowerShell.

---

## Getting Started Locally

To explore or run the notebooks and scripts on your machine:

```bash
# Clone the repository
git clone [https://github.com/Olux-ai/data-science-cohort.git](https://github.com/Olux-ai/data-science-cohort.git)

# Navigate into the project directory
cd data-science-cohort
