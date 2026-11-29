# Manuscript–notebook alignment (November 2026)

The 19-chapter *Artificial Intelligence Simplified for Healthcare Professionals* manuscript is **not** included in this code repository. The book-linked code reference is the [public release v1.0](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0).

| Chapter | v1.0 core demonstration | Additional printed teaching material |
|---|---|---|
| 16 | Introductory Python, a six-row synthetic table, pandas and plotting | Separate simulated 300-appointment study |
| 17 | Breast cancer teaching dataset, thresholds, cross-validation, small PyTorch network and synthetic-image CNN | Calibration-slope and author TensorFlow/Keras CNN code-reading examples |
| 18 | Tokenization, temperature, TF–IDF retrieval, source-grounded prompt; optional hashing-vector Chroma | Chroma default-embedding example with its own setup and score thresholds |
| 19 | Simulated default-deny agent, prompt-injection illustration, permutation importance, local log-odds contributions | Printed interactive approval code variant |

The core notebooks have been executed successfully and the author confirmed they run in Google Colab. This verifies computational exercises, **not** clinical safety or use with patient information. The Ch18 notebook retrieves passages but does **not** query a live large language model. The Ch19 notebook sends **no real messages**.

Use the exact Colab paths in [BOOK_INTEGRATION.md](BOOK_INTEGRATION.md). Do not imply that printed numeric outputs necessarily match every notebook cell or future library version.
