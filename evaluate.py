import sys, pandas as pd, psutil, requests
from rag import Index, URL

if sys.argv[1] == "summary":
    for f in sys.argv[2:]:
        d = pd.read_csv(f)
        if d[["correct", "made_up"]].isna().any().any():
            sys.exit(f"{f}: fill every 'correct' and 'made_up' cell with 1 or 0 first.")
        print(f"{f}: accuracy {d.correct.mean():.0%}, made up {d.made_up.mean():.0%}, "
              f"avg time {d.seconds.mean():.1f}s, peak memory {d.memory_gb.max():.2f} GB")
    sys.exit()

mode = sys.argv[1]  # dense (before) or hybrid (after)
index, rows = Index(), []
for r in pd.read_csv("questions.csv").itertuples():
    answer, hits, secs = index.ask(r.question, mode)
    mem = sum(m["size"] for m in requests.get(URL + "ps").json()["models"])
    mem += psutil.Process().memory_info().rss
    rows.append({"type": r.type, "question": r.question, "expected": r.expected, "answer": answer,
                 "pages": [p for p, _ in hits], "seconds": round(secs, 2),
                 "memory_gb": round(mem / 1e9, 2), "correct": "", "made_up": ""})
    print(len(rows), answer[:80])
pd.DataFrame(rows).to_csv(f"results_{mode}.csv", index=False)
