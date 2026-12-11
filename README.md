# KGP Talkie: GenAI Student Materials

Start with Day 1. Each day has a PDF handout. Coding days also have a notebook. Small lesson files are in that day's assets folder.

## Set up once on Windows

Install Python 3.12. Open PowerShell in this folder. Create a course environment so its packages stay together:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --prefix .venv --name kgp-talkie --display-name "KGP Talkie (course)"
```

Double-click `start-notebooks.cmd` to open Jupyter with this environment. Open a notebook from its `notebooks` folder and select **KGP Talkie (course)**. Run its cells from top to bottom. The saved outputs show an earlier class run. Your model replies and scores may differ.

## Set up local AI models

Install and open Ollama before Day 9. Run these commands once to download the two course models:

```powershell
ollama pull qwen3:4b
ollama list

# Before Day 21, also download the embedding model:
ollama pull nomic-embed-text
```

`qwen3:4b` writes replies. `nomic-embed-text` turns text into number vectors for search. Keep Ollama open while you use these lessons.

## Lessons

| Day | Topic | Files |
| --- | --- | --- |
| 01 | AI, ML and DL: First Steps | [Handout](day-01/handout.pdf) |
| 02 | Python Basics: Values, Choices, Loops and Functions | [Handout](day-02/handout.pdf) / [Notebook 1](day-02/notebooks/part-1.ipynb) / [Notebook 2](day-02/notebooks/part-2.ipynb) / [Notebook 3](day-02/notebooks/part-3.ipynb) |
| 03 | Pandas: Read and Clean Tables (with NumPy introduction) | [Handout](day-03/handout.pdf) / [Notebook](day-03/notebooks/practice.ipynb) |
| 04 | Simple Charts with Matplotlib and Seaborn | [Handout](day-04/handout.pdf) / [Notebook](day-04/notebooks/practice.ipynb) |
| 05 | Simple Linear Regression: CGPA and Placement | [Handout](day-05/handout.pdf) / [Notebook](day-05/notebooks/practice.ipynb) |
| 06 | Multiple Linear Regression and Regression Metrics | [Handout](day-06/handout.pdf) / [Notebook 1](day-06/notebooks/multiple-linear-regression.ipynb) / [Notebook 2](day-06/notebooks/regression-metrics.ipynb) |
| 07 | Logistic Regression: Choose a Class | [Handout](day-07/handout.pdf) / [Notebook](day-07/notebooks/practice.ipynb) |
| 08 | Neural Networks: From Inputs to Predictions | [Handout](day-08/handout.pdf) / [Notebook](day-08/notebooks/practice.ipynb) |
| 09 | Getting Started with Ollama | [Handout](day-09/handout.pdf) |
| 10 | Connect Python to Ollama and Reuse Prompts | [Handout](day-10/handout.pdf) / [Notebook](day-10/notebooks/practice.ipynb) |
| 11 | Join Steps Into a Chain | [Handout](day-11/handout.pdf) / [Notebook](day-11/notebooks/practice.ipynb) |
| 12 | Output Parsing and Chat Message Memory | [Handout](day-12/handout.pdf) / [Notebook](day-12/notebooks/practice.ipynb) |
| 13 | Chatbot with LangChain and Streamlit | [Handout](day-13/handout.pdf) / [App code](day-13/app.py) / [Setup](day-13/README.md) |
| 14 | Keep a Conversation's History | [Handout](day-14/handout.pdf) / [Notebook](day-14/notebooks/practice.ipynb) |
| 15 | Build a Chatbot Students Can Use | [Handout](day-15/handout.pdf) / [Notebook](day-15/notebooks/practice.ipynb) |
| 16 | Read a PDF Before Asking an LLM | [Handout](day-16/handout.pdf) / [Notebook](day-16/notebooks/practice.ipynb) |
| 17 | Turn a Webpage Into Useful Text | [Handout](day-17/handout.pdf) / [Notebook](day-17/notebooks/practice.ipynb) |
| 18 | Read Word, Excel, and PowerPoint Files | [Handout](day-18/handout.pdf) / [Notebook](day-18/notebooks/practice.ipynb) |
| 19 | Choose a Document Converter | [Handout](day-19/handout.pdf) / [Notebook](day-19/notebooks/practice.ipynb) |
| 20 | Split Long Text Into Useful Chunks | [Handout](day-20/handout.pdf) / [Notebook](day-20/notebooks/practice.ipynb) |
| 21 | Find Related Text With Embeddings | [Handout](day-21/handout.pdf) / [Notebook](day-21/notebooks/practice.ipynb) |
| 22 | Choose What Search Returns | [Handout](day-22/handout.pdf) / [Notebook](day-22/notebooks/practice.ipynb) |
| 23 | Answer From Your Own Documents | [Handout](day-23/handout.pdf) / [Notebook](day-23/notebooks/practice.ipynb) |
| 24 | Check RAG Answers and Summaries | [Handout](day-24/handout.pdf) / [Notebook](day-24/notebooks/practice.ipynb) |
| 25 | Give a Model a Small Python Tool | [Handout](day-25/handout.pdf) / [Notebook](day-25/notebooks/practice.ipynb) |
| 26 | Return Tool Results to the Model | [Handout](day-26/handout.pdf) / [Notebook](day-26/notebooks/practice.ipynb) |
| 27 | Build an Agent That Uses Tools | [Handout](day-27/handout.pdf) / [Notebook](day-27/notebooks/practice.ipynb) |
| 28 | Let an Agent Search Documents | [Handout](day-28/handout.pdf) / [Notebook](day-28/notebooks/practice.ipynb) |
| 29 | Ask a Small Database in Plain English | [Handout](day-29/handout.pdf) / [Notebook](day-29/notebooks/practice.ipynb) |
| 30 | Turn Profile Text Into Clear Fields | [Handout](day-30/handout.pdf) / [Notebook](day-30/notebooks/practice.ipynb) |
| 31 | Extract a Resume Into Checked JSON | [Handout](day-31/handout.pdf) / [Notebook](day-31/notebooks/practice.ipynb) |
| 32 | Build a Resume Upload App | [Handout](day-32/handout.pdf) / [Notebook](day-32/notebooks/practice.ipynb) |
| 33 | Prepare a Local LLM App for Deployment | [Handout](day-33/handout.pdf) / [Notebook](day-33/notebooks/practice.ipynb) |

## Run the two apps

From this repo folder, run one command at a time:

```powershell
.\.venv\Scripts\python.exe -m streamlit run day-13/app.py
.\.venv\Scripts\python.exe -m streamlit run day-32/app.py
```

Day 13 is a chat app. Day 32 reads a PDF resume and returns data. Use the fictional resumes in its assets folder for practice.

## Get class updates

Use `git pull` before class, or download the latest repo ZIP. Keep your own practice copies outside this repo if you want to keep your edits. The KGP Talkie team updates this repo from the source course.
