# How to incorporate the companion notebooks into Chapters 16–19

## Publication workflow

1. Approve the notebook code and educational explanations.
2. Run each notebook top-to-bottom in a clean Python/Colab runtime.
3. Reconcile any version-dependent printed numerical results; avoid promising identical training losses across versions.
4. Publish notebooks to a **private GitHub repository initially**. Verify files and Colab launch URLs, then make the repository public if desired.
5. Add the **verified** GitHub/Colab links and QR codes to the chapter headings in the book.
6. Freeze a release (`v1.0-book`) after page proofs, because `main` may change later.

## Precise book insertion choices

- **Chapter 16:** Print `age = 58` and `print(age, sex, systolic_bp, on_treatment)` for variables; use the `df.isna().sum()` result for missing data and a figure for the synthetic scatterplot. Full pandas/CSV exercise is in the notebook.
- **Chapter 17:** Print the train/test split, pipeline and confusion matrix; refer to the notebook for full cross-validation and PyTorch. The notebook adds the missing *new-house prediction* example. Be careful: a sigmoid output is not a calibrated probability by construction.
- **Chapter 18:** Print an optional `tiktoken` snippet and the **fully offline RAG retrieval** example. Mark it clearly as retrieval and prompt preparation, **not** a functioning LLM. This avoids ungrounded claims and API requirements. Optional Chroma uses explicit feature vectors without a model download.
- **Chapter 19:** Replace the old `human_approves(...)` function that returned `True` with the **default-deny** example in the notebook. Make the approval checkpoint explicit. For explainability, describe coefficient × standardized input as an additive contribution on the **log-odds** scale, not an output percentage and not SHAP itself.

## Suggested print note (one paragraph)

> Companion Colab notebooks for Chapters 16–19 reproduce the worked examples using synthetic or public teaching data. The notebooks contain additional explanations, safeguards, exercises and expected outputs. An internet connection is needed to use Google Colab; no paid API access is required for the core exercises. The latest verified links and version information are available in the book's companion GitHub repository.

## Suggested book table

| Chapter | Printed extract | Companion notebook |
|---|---|---|
| 16 | Variables, data cleaning | Chapter_16_Python_Basics.ipynb |
| 17 | Classifier, confusion matrix | Chapter_17_Machine_Learning.ipynb |
| 18 | Sampling, mini retrieval/RAG | Chapter_18_Generative_AI_RAG.ipynb |
| 19 | Human approval, local contributions | Chapter_19_Agents_Explainability.ipynb |

**Important:** Verify the final GitHub URL before replacing placeholders, and use a tagged permalink for printed QR codes where possible.
