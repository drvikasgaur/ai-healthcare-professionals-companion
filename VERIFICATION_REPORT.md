# Notebook verification results — 29 November 2026

All four `.ipynb` notebooks passed execution from the first cell to the last using **nbclient** in fresh Python kernels in this container runtime.

| Notebook | Core execution | Notes |
|---|---|---|
| Chapter 16 | PASS | Python, synthetic pandas table, chart and assertions |
| Chapter 17 | PASS | scikit-learn classification, cross-validation, PyTorch training and synthetic CNN |
| Chapter 18 | PASS | Offline TF–IDF retrieval, synthetic passages, temperature and prompt preparation; optional `tiktoken` and `chromadb` cells skipped because not installed |
| Chapter 19 | PASS | Default-deny simulated agent actions, scikit-learn permutation importance and log-odds contribution check |

**Test environment:** Python 3.13, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, PyTorch 2.10.0 CPU, matplotlib 3.10.8. Google Colab library versions may differ.

**Verification scope:** The examples run correctly in this environment, but a clean Google Colab run, optional dependency checks, reference review, and author approval are still recommended before announcing the companion as published.

**Scope limitation:** No GitHub repository was created or updated by this offline build; the GitHub connection did not expose repository writing actions in this session.
