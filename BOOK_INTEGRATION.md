# Book integration — companion edition v1.1

The companion repository is public: https://github.com/drvikasgaur/ai-healthcare-professionals-companion

The published book should refer to the fixed **v1.1** release rather than the changing `main` branch. The earlier [v1.0](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0) remains archived.

## Chapter-specific Google Colab links

- **Chapter 16:** [Open `Chapter_16_Python_Basics.ipynb` in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.1/notebooks/Chapter_16_Python_Basics.ipynb)
- **Chapter 17:** [Open `Chapter_17_Machine_Learning.ipynb` in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.1/notebooks/Chapter_17_Machine_Learning.ipynb)
- **Chapter 18:** [Open `Chapter_18_Generative_AI_RAG.ipynb` in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.1/notebooks/Chapter_18_Generative_AI_RAG.ipynb)
- **Chapter 19:** [Open `Chapter_19_Agents_Explainability.ipynb` in Colab](https://colab.research.google.com/github/drvikasgaur/ai-healthcare-professionals-companion/blob/v1.1/notebooks/Chapter_19_Agents_Explainability.ipynb)

## What to insert in the manuscript

1. At the beginning of Chapters 16–19, give the matching Colab hyperlink (and optionally a QR code encoding the **exact v1.1 URL**).
2. In the introductory pages, explain that these are optional, educational programming exercises needing a browser and Google account, not patient-care tools.
3. Show concise, source-checked excerpts in print; direct readers to each notebook's **Book examples** section for the complete, runnable sequence. The Chapter 17 TensorFlow/Keras CNN is a code-reading example, not executed.
4. Explain that code outputs may vary with current library versions, and direct readers to [requirements](requirements.txt) and [CHANGELOG.md](CHANGELOG.md).
5. Avoid including real patient data or access credentials in educational demonstrations.
6. Clearly distinguish the book's all-rights-reserved copyright from the repository code's Apache-2.0 license.

## Verification checklist

- Confirm [v1.1 release](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.1) exists and points to the intended commit on `main`.
- Open each **tagged** link in a clean Colab session and run the notebook end-to-end.
- Verify all four QR codes decode to the tagged links.
- Ensure the text in the final typeset manuscript says **v1.1**, not `main` or `v1.0`, where it claims to match the printed code.
- Preserve v1.0 and publish any later changes under another tag.

## Safety notes

All data are synthetic or public educational material. Chapter 18 retrieves example text but does not invoke a hosted LLM. Chapter 19 simulates messages only and refuses them by default. Neither is a validated clinical tool.
