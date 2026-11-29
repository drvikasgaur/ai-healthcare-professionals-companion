# Linking the published companion notebooks to Chapters 16–19

The repository is **public**. The author reports that all four core notebooks ran successfully in Google Colab; the repository's [v1.0 release](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0) is published.

## Versioned links for the printed book
- **Chapter 16:** `notebooks/Chapter_16_Python_Basics.ipynb` — [open tagged v1.0 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.0/notebooks/Chapter_16_Python_Basics.ipynb)
- **Chapter 17:** `notebooks/Chapter_17_Machine_Learning.ipynb` — [open tagged v1.0 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.0/notebooks/Chapter_17_Machine_Learning.ipynb)
- **Chapter 18:** `notebooks/Chapter_18_Generative_AI_RAG.ipynb` — [open tagged v1.0 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.0/notebooks/Chapter_18_Generative_AI_RAG.ipynb)
- **Chapter 19:** `notebooks/Chapter_19_Agents_Explainability.ipynb` — [open tagged v1.0 in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.0/notebooks/Chapter_19_Agents_Explainability.ipynb)

Place the corresponding URL (or a QR code encoding that exact URL) in the beginning of each advanced chapter. Link the repository and v1.0 release in the copyright page and How to Use This Book. Do not use `main` for a fixed edition.

## Educational correspondence (important)
The notebooks demonstrate the **core techniques**, but some extended printed examples intentionally use separate code. Do not claim all printed blocks appear verbatim in v1.0.

- **16:** Six-row patient table in notebook; 300-appointment attendance example in print only.
- **17:** PyTorch synthetic CNN in notebook; extended printed calibration-slope and TensorFlow/Keras chest-X-ray code-reading demonstrations are separate.
- **18:** Offline TF–IDF retrieval in notebook; optional Chroma hashing-vector illustration. The printed Chroma default-embedding example can download a model and has different distance thresholds. No LLM is called by the notebook.
- **19:** Noninteractive default refusal in notebook allows unattended Run all; the book also illustrates interactive typed-YES approval. All actions are simulated and local.

Use only synthetic/public educational data. The book text and artwork are all rights reserved; repository software is Apache-2.0 (see LICENSE). Future changes should receive **a new version tag**, rather than silently changing the already cited v1.0 release.
