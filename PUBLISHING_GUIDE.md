# Maintenance and publication guide

**Status on 29 November 2026:** repository is public and [v1.0](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0) is published. The author reported successful execution of all four notebooks in Google Colab.

## For learners
Choose a versioned **Open in Colab** link in README, select **Runtime → Run all**, and use **File → Save a copy in Drive** for personal edits. The book-linked tag remains unchanged by saving a copy.

## For future revisions
1. Edit on `main` or a review branch. Do not alter the archived book-linked v1.0 release.
2. Run `python tests/validate_notebooks.py` and independently test all affected notebooks in a fresh Colab runtime.
3. Check that no patient records, identifying data, private files, passwords, or API tokens have been committed.
4. Compare the printed book examples with updated notebooks and revise [MANUSCRIPT_ALIGNMENT.md](MANUSCRIPT_ALIGNMENT.md) if their scope changes.
5. Publish a **new** release/tag (e.g. `v1.1`) before changing book links or QR codes.
6. Respect Apache-2.0 code licensing, third-party package terms, and the book's separate all-rights-reserved copyright.

GitHub automatically offers release ZIP/tar source archives. A separate ZIP upload is normally unnecessary.
