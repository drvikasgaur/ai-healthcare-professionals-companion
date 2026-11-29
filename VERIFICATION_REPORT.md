# Notebook verification — 29 November 2026

The four core .ipynb notebooks passed **nbclient top-to-bottom execution in fresh local Python kernels** during preparation. The author additionally confirmed that **all four ran successfully in Google Colab** on 29 November 2026.

| Notebook | Local core test | Notes |
|---|---|---|
| Ch 16 | PASS | Python/pandas, synthetic data and chart |
| Ch 17 | PASS | Classification, cross-validation, PyTorch training and synthetic CNN |
| Ch 18 | PASS | Offline TF–IDF retrieval and source-grounded prompt preparation; optional `tiktoken` and `chromadb` may be skipped if absent |
| Ch 19 | PASS | Default-deny simulated agent and logistic-regression explanations |

Original local test environment: Python 3.13, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, PyTorch 2.10.0 CPU, Matplotlib 3.10.8. Numerical output can vary across versions and Colab environments.

**Scope:** No real patient data, clinical outcome testing, paid API, live agent action, or medical-device validation. These are educational demonstrations.

The [public release v1.0](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0) is the reference cited by the book.
