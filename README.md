# Artificial Intelligence Simplified for Healthcare Professionals — Companion Notebooks

**Author:** Dr. Vikas Gaur  
**Book:** *Artificial Intelligence Simplified for Healthcare Professionals*  
**Public repository:** https://github.com/drvikasgaur/ai-healthcare-professionals-companion  
**Book-linked release:** [v1.0](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0)

These four notebooks support the optional advanced Chapters 16–19. They are educational demonstrations, **not medical devices or clinical decision-support systems**. Only synthetic data and a publicly available teaching dataset are used.

## Open the published notebooks in Google Colab

| Chapter | Filename | Frozen Colab link |
|---|---|---|
| 16 | [Chapter_16_Python_Basics.ipynb](notebooks/Chapter_16_Python_Basics.ipynb) | [Open v1.0 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.0/notebooks/Chapter_16_Python_Basics.ipynb) |
| 17 | [Chapter_17_Machine_Learning.ipynb](notebooks/Chapter_17_Machine_Learning.ipynb) | [Open v1.0 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.0/notebooks/Chapter_17_Machine_Learning.ipynb) |
| 18 | [Chapter_18_Generative_AI_RAG.ipynb](notebooks/Chapter_18_Generative_AI_RAG.ipynb) | [Open v1.0 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.0/notebooks/Chapter_18_Generative_AI_RAG.ipynb) |
| 19 | [Chapter_19_Agents_Explainability.ipynb](notebooks/Chapter_19_Agents_Explainability.ipynb) | [Open v1.0 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.0/notebooks/Chapter_19_Agents_Explainability.ipynb) |

1. Select a **v1.0 Colab link** (a Google account may be required).
2. In Colab select **Runtime → Run all**. The core lessons need only CPU.
3. To retain your own changes, select **File → Save a copy in Drive**. This does not modify GitHub's v1.0 release.

The printed book uses **v1.0** rather than the changing `main` branch. GitHub provides source-code ZIP/tar archives automatically on the [release page](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0).

## What the companion contains

| Chapter | Tested notebook core | Additional printed example |
|---|---|---|
| 16 | Python; six-row synthetic pandas data; missing values, CSV and plotting | 300-appointment attendance simulation (standalone) |
| 17 | Classification, thresholds, validation, neural networks and a **synthetic** PyTorch CNN | Extended calibration slope and TensorFlow/Keras chest-X-ray code-reading example |
| 18 | Offline TF–IDF retrieval, source-grounded prompt construction; optional Chroma hashing vectors | Longer Chroma example using a default embedding model with different distances |
| 19 | Default-deny simulated agent actions and explainability on log-odds scale | Printed interactive approval simulation, also without real external actions |

**The notebooks reproduce core teaching concepts but are not exact copies of every printed code block.** See [Manuscript alignment](MANUSCRIPT_ALIGNMENT.md) and [Book integration](BOOK_INTEGRATION.md). Chapter 18's notebook **does not call a hosted LLM or generate medical advice**.

## Environment and safe use

- Core libraries: NumPy, pandas, Matplotlib, scikit-learn and PyTorch. Optional: `tiktoken`, `chromadb`.
- No paid API keys, GPU, or real patient data are required for the core exercises.
- Never upload identifiable/confidential patient information to GitHub or an unapproved cloud notebook.
- Numerical model outputs are **teaching demonstrations**, not patient-specific probabilities, verified guidelines, or instructions for treatment.
- Chapter 19 never transmits messages, modifies records, or places clinical orders; simulated consequential actions are denied by default.

See [Verification report](VERIFICATION_REPORT.md) and `requirements.txt` for further detail.

## Copyright and licensing

Copyright © 2026 Dr. Vikas Gaur.

**The companion software and notebooks in this repository are licensed under the Apache License, Version 2.0** (see [LICENSE](LICENSE)); reuse is subject to that license. The Wisconsin diagnostic breast-cancer dataset and third-party libraries retain their own terms.

**The separately published book's prose, figures, illustrations and cover are © 2026 Dr. Vikas Gaur, all rights reserved.** The repository's Apache-2.0 software license does not grant permission to reproduce those separately published book materials. Where Apache-licensed code appears in the book, its applicable code-license conditions remain in force.
