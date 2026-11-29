# Publish to GitHub (after reviewing files)

**Recommended repository name:** `ai-healthcare-professionals-companion`

1. On github.com, select **New repository**. Start **Private** so you can verify the material before public release.
2. Choose the repository name above (or another short name). Do not initialize with extra files if uploading this folder by Git.
3. From a terminal inside the extracted folder:

```sh
git init -b main
git add .
git commit -m "Add companion Colab notebooks for Chapters 16–19"
git remote add origin https://github.com/YOUR_USERNAME/ai-healthcare-professionals-companion.git
git push -u origin main
```

If Git prompts for credentials, authenticate with your GitHub account through an approved method. **Do not enter tokens in notebooks or chat messages.** You may instead upload files through the GitHub web interface.

4. In GitHub, confirm all four files appear in `/notebooks`.
5. Open each through Google Colab using File → Open notebook → GitHub. Run all cells in a clean runtime and confirm results.
6. Check that no patient data, passwords, or tokens are present. Make the repository Public only when ready.
7. Create release/tag `v1.0-book` for a stable printable reference. Use a permanent tag link rather than `main` in the book if stability matters.

**Licensing:** No open-source license has been chosen. The book's author should decide whether to keep all rights reserved or explicitly permit reuse. Do not add a permissive license without that decision.
