# Publishing and maintenance guide

**Repository:** https://github.com/drvikasgaur/ai-healthcare-professionals-companion

## Status
The repository is public. Release [v1.0](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/tag/v1.0) is archived and must not be changed. The updated Chapter 16–19 notebooks and the current documentation are being prepared for **v1.1** on the `main` branch.

## Create release v1.1
1. Verify all four notebooks and their final source files on `main`.
2. Open [Draft a new release](https://github.com/drvikasgaur/ai-healthcare-professionals-companion/releases/new).
3. Enter tag `v1.1`, choose **Create new tag on publish**, and target **main**.
4. Title: **AI for Healthcare Professionals — Companion Notebooks v1.1**.
5. In the notes, summarize the additions in [CHANGELOG.md](CHANGELOG.md).
6. Leave **pre-release** unchecked, and click **Publish release**.
7. Verify the release page, tag commit and all [tagged Colab links](BOOK_INTEGRATION.md).

No extra ZIP upload is required; GitHub automatically provides source-code archives for each release. Do not force-move or delete the existing v1.0 tag.

## For future updates
Edit and test on `main` or a review branch, rerun the notebook validator and Colab, scan for confidential data/API keys, update the changelog, and publish a **new** tag for any future book-matched version. The book's prose and artwork are copyrighted and all rights reserved; the separately published software is Apache-2.0.
