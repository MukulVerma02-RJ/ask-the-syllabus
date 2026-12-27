# Ask the Syllabus: on-device Q&A

1. Install Python 3.10+ and Ollama (ollama.com).
2. `ollama pull qwen2.5:3b` and `ollama pull nomic-embed-text`
3. `pip install -r requirements.txt`
4. Put your PDF (40+ pages) in this folder as `doc.pdf`.
5. `streamlit run app.py`

## Evaluation
- `python evaluate.py dense` (before) and `python evaluate.py hybrid` (after)
- Mark `correct` and `made_up` (1/0) in both results files by hand. A right "Not in the document." counts as correct.
- `python evaluate.py summary results_dense.csv results_hybrid.csv`

Memory is Ollama's loaded models plus the Python process, sampled after each question.

## Results (fill in)
| Metric | Dense only | Hybrid |
|---|---|---|
| Accuracy | | |
| Made up | | |
| Avg time | | |
| Peak memory | | |

## Three worst failures and next fix
1.
2.
3.
