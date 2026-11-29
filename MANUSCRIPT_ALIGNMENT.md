# Manuscript and notebook alignment — v1.1

**Book:** *Artificial Intelligence Simplified for Healthcare Professionals: From Fundamentals to Clinical Applications, Generative AI, and Hands-On Learning*  
**Code repository:** https://github.com/drvikasgaur/ai-healthcare-professionals-companion  
**Book-matched release:** [v1.1](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.1)

Each v1.1 notebook retains the original v1.0 core exercises and adds a **Book examples** section after them, containing the printed demonstrations in chapter order. Cached outputs in the supplied ZIP may not be retained in the GitHub notebook file; running cells in Colab regenerates them.

| Chapter | v1.1 additions | Important qualification |
|---|---|---|
| 16 | Basic Python and pandas examples; synthetic 300-appointment attendance exercise | Illustrative numbers, not hospital attendance research |
| 17 | Calibration slope and Brier score, comparison of models, house-price prediction, CNN reading example | The TensorFlow/Keras CNN is displayed in Markdown and **not run or validated on X-rays** |
| 18 | `tiktoken`, embeddings, temperature, Chroma retrieval with current/superseded document statuses and citation IDs | Optional downloads; Chroma scores vary by version; this is **retrieval plus prompt construction, not a complete running LLM** |
| 19 | A safe default-deny simulated agent and global/local model explanations | Real messages and clinical actions are **never** executed; contributions are on a log-odds scale |

For precise permanent links and print instructions, see [BOOK_INTEGRATION.md](BOOK_INTEGRATION.md). The previously tagged [v1.0 release](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0) remains unchanged.

**Editorial note:** After the v1.1 release is published, update the final Word manuscript hyperlinks and QR codes if they still point to v1.0. Neither these notebooks nor this repository contain the copyrighted complete book manuscript.
