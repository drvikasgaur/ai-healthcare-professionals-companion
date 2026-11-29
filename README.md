# Artificial Intelligence Simplified for Healthcare Professionals — Companion Notebooks

**Dr. Vikas Gaur** · Companion learning materials for the optional advanced section *Going Deeper: Understanding and Building AI* (Chapters 16–19) of the book *Artificial Intelligence Simplified for Healthcare Professionals: From Fundamentals to Clinical Applications, Generative AI, and Hands-On Learning*.

The exercises are educational demonstrations, **not medical devices or clinical decision-support systems**. They use synthetic data and the publicly available Wisconsin Diagnostic Breast Cancer teaching dataset, **not patient records**.

## Which version matches the book?

The forthcoming printed edition will reference **v1.1**. Each notebook retains the original core v1.0 exercises and adds a final **Book examples** section containing the examples printed in the corresponding chapter. The [v1.0 release](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0) remains archived unchanged. Use the [v1.1 release](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.1) once it has been published rather than relying on the changing `main` branch.

| Chapter | Notebook | Versioned Colab launch | Topics |
|---|---|---|---|
| 16 | [`Chapter_16_Python_Basics.ipynb`](notebooks/Chapter_16_Python_Basics.ipynb) | [Open v1.1 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.1/notebooks/Chapter_16_Python_Basics.ipynb) | Python, pandas, synthetic healthcare data and clinic-attendance exercise |
| 17 | [`Chapter_17_Machine_Learning.ipynb`](notebooks/Chapter_17_Machine_Learning.ipynb) | [Open v1.1 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.1/notebooks/Chapter_17_Machine_Learning.ipynb) | Classification, calibration, neural networks and CNN code-reading |
| 18 | [`Chapter_18_Generative_AI_RAG.ipynb`](notebooks/Chapter_18_Generative_AI_RAG.ipynb) | [Open v1.1 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.1/notebooks/Chapter_18_Generative_AI_RAG.ipynb) | Tokens, embeddings, temperature, retrieval and worked Chroma RAG |
| 19 | [`Chapter_19_Agents_Explainability.ipynb`](notebooks/Chapter_19_Agents_Explainability.ipynb) | [Open v1.1 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.1/notebooks/Chapter_19_Agents_Explainability.ipynb) | Default-deny agent safeguards, permutation importance and log-odds |

## Open and run a notebook

1. Select a **v1.1 Colab link** after the release is published. Sign in with your Google account if prompted.
2. Choose **File → Save a copy in Drive** if you want to keep your edits.
3. Choose **Runtime → Run all**. A standard CPU runtime is sufficient; no paid API key or GPU is required for the provided examples.
4. Read the safety notes and learning objectives before modifying code.

**Chapter 18:** the new **Book examples** include `%pip install -q tiktoken chromadb`; the default Chroma embedding model may download on first use. Its similarity/distance values can differ by package version. Never transfer thresholds from a TF–IDF example into a Chroma example. The notebook prepares retrieved evidence and a prompt; it **does not call a hosted language model or provide medical recommendations**.

**Chapter 19:** the printed example sets `interactive_mode = False` to keep **Run all** noninteractive and to deny consequential actions by default. You may set it to `True` to try a simulated typed-YES approval. No messages are transmitted, no records changed, and no medical orders issued.

**Chapter 17:** the author’s TensorFlow/Keras chest-X-ray model is presented as a reading example, not a training run, because no X-ray training images are supplied.

## Testing and requirements

- The supplied v1.1 notebooks contained executed outputs without errors. The original examples were previously executed in Colab; learners should run the complete revised notebooks in their current Colab environment.
- Exact numerical results may change with package versions, random seeds, or hardware. The book includes examples of expected results, not guaranteed universal outputs.
- `requirements.txt` lists version ranges; `tests/validate_notebooks.py` executes notebook cells in separate kernels.
- For notes on differences and book excerpts, see [MANUSCRIPT_ALIGNMENT.md](MANUSCRIPT_ALIGNMENT.md), [BOOK_INTEGRATION.md](BOOK_INTEGRATION.md), and [CHANGELOG.md](CHANGELOG.md).

## Rules for safe use

- Never upload identifiable or confidential patient data to a public repository, personal cloud notebook, or unauthorized external AI service.
- De-identified research datasets still need appropriate institutional review and handling.
- These examples use invented clinical guidelines and outputs. They are **not** instructions for diagnosis, treatment, or patient-specific risk estimates.
- Evaluate any real clinical AI system against local policies, current guidelines, and the intended patient population.

## Copyright and licensing

**Copyright © 2026 Dr. Vikas Gaur.**

The **software and notebook code** in this repository are licensed under the **Apache License, Version 2.0**; see [LICENSE](LICENSE). The **separately published book**, including its prose, original figures, illustrations, cover and other artwork, is **all rights reserved**. The repository's software license does not authorize reproduction or commercial publication of the book. Third-party data and libraries retain their own terms. The code license remains applicable to Apache-licensed code reproduced in the book.
