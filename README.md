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
| Accuracy | 76% | 80% |
| Made up | 20% | 20% |
| Avg time | 5.6 s | 5.5 s |
| Peak memory | 2.62 GB | 2.62 GB |

## Three worst failures and next fix
1.Semester III vs V credits:** the model made up totals. Fix: extract tables properly and add credits in code.
2.Environmental Science:** it gave the wrong credit value. Fix: keep each course's heading and credits in one chunk.
3.Semester I courses:** it did not list the courses. Fix: split the document by semester headings.

**Demo video:** 
https://drive.google.com/drive/folders/1jgdYgZrd1rB-w5zcgJ6yJhbdw7H9VTw3?usp=sharing
