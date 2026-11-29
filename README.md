# Artificial Intelligence Simplified for Healthcare Professionals — Companion Notebooks

**Dr. Vikas Gaur** · Companion code to the optional advanced chapters (16–19) of the book.

These notebooks are for **education only**. They do not provide medical advice and must never be used to make patient-specific diagnoses or treatment decisions. They contain **synthetic examples or scikit-learn's public Wisconsin Diagnostic Breast Cancer teaching dataset**, not hospital records.

## Notebook contents

| Chapter | Notebook | What you learn |
|---|---|---|
| 16 | [`Chapter_16_Python_Basics.ipynb`](notebooks/Chapter_16_Python_Basics.ipynb) | Python, pandas, synthetic healthcare data, charts |
| 17 | [`Chapter_17_Machine_Learning.ipynb`](notebooks/Chapter_17_Machine_Learning.ipynb) | Classification, thresholds, cross-validation, clustering, neural networks |
| 18 | [`Chapter_18_Generative_AI_RAG.ipynb`](notebooks/Chapter_18_Generative_AI_RAG.ipynb) | Tokens, temperature, retrieval, source-linked RAG prompts, optional Chroma |
| 19 | [`Chapter_19_Agents_Explainability.ipynb`](notebooks/Chapter_19_Agents_Explainability.ipynb) | Default-deny agent approvals, permutation importance, local log-odds |

## Running with Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Select **File → Upload notebook** and choose one of the `.ipynb` files, or use **GitHub** after the repository is published.
3. Select **Runtime → Run all**. CPU is sufficient for the core examples.
4. Read the safety notices and explanatory markdown before modifying any code.

After this repository is published, the Colab launch link for each file will be:

`https://colab.research.google.com/github/OWNER/REPOSITORY/blob/main/notebooks/NOTEBOOK_FILE.ipynb`

Replace `OWNER` and `REPOSITORY` with the actual GitHub account and repository names. **Do not print these placeholders in the book.**

## Environment

- Python 3.10+ (tested here with Python 3.13; Colab Python versions may vary)
- Core packages: `numpy`, `pandas`, `matplotlib`, `scikit-learn`, `torch`
- Optional Chapter 18: `tiktoken`, `chromadb` (install separately in Colab if desired)
- No paid subscriptions, hosted AI models, API keys, personal health information, or GPU access are needed for core exercises.

`requirements.txt` contains reproducible version ranges for local use. The `tests` folder contains a basic notebook run check.

## Rules for safe use

- Never upload identifiable or confidential patient data to a public GitHub repository or unapproved cloud notebook.
- Never interpret numerical predictions in these examples as diagnostic probabilities for a patient.
- No part of the synthetic sepsis/ward policy or agent demonstration is a real clinical guideline.
- Chapter 19's agent **does not transmit messages, modify records, or request medical orders**. Important simulated actions are denied by default.
- Check local institutional policies and current clinical guidance before any real application.

## Reusing code in the printed book

See [`BOOK_INTEGRATION.md`](BOOK_INTEGRATION.md). The printed book should show a **small exact excerpt** from each notebook and direct readers to the full runnable notebook. Publication links and QR codes should only be inserted after the repository URL is verified.

## Attribution and licensing
Copyright and Licensing
Copyright © 2026 Dr. Vikas Gaur.
The companion software and notebook code in this repository are licensed under the Apache License, Version 2.0.
The associated book, Artificial Intelligence Simplified for Healthcare Professionals, including its manuscript, original figures, illustrations, and other separately published content, is copyrighted by Dr. Vikas Gaur. All rights reserved.
The Apache 2.0 license for this repository does not grant permission to reproduce, distribute, or commercially publish the book.
