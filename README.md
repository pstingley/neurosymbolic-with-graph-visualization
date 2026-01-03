# neurosymbolic with graph visualization

**Author:** Patrick Stingley

---

## Overview

This repository provides a Python tool for streamlined creation and publishing of GitHub repositories directly from your local project folder. It includes advanced features such as automated detection and ignoring of large files, installation of required dependencies, and professional README generation using OpenAI. This is particularly useful for projects with code and graph/network-like data (potentially for neurosymbolic AI or graph visualization), enabling seamless and professional project publishing.

---

## Simple Explanation

**`create_github_repo.py`** guides users through creating a GitHub repository from the current folder in just a few steps, even if you need dependencies installed or files ignored. It automates best practices (like `.gitignore` management and README.md creation via OpenAI), making it easy to publish your code professionally.

---

## Typical Usage

- **For local projects you want to share on GitHub:**  
  Run this script in your project folder.  
  It will:
  - Check/install requirements (like the OpenAI API client).
  - Check your GitHub CLI authentication.
  - Scan for large files and automatically update `.gitignore` to avoid pushing huge files.
  - Prompt for repository details (name/public or private).
  - Initialize git if needed.
  - Auto-create a professional `README.md` (using OpenAI GPT-4, if available).
  - Push the project to your GitHub account.

**Example:**
```bash
python create_github_repo.py
```
_Follow on-screen prompts to set up the new repo._

---

## Key Features

- **Automatic Dependency Installation:** Installs missing packages (notably `openai`) if needed.
- **Large File Detection & Ignore:** Warns about files ≥50MB, auto-adds files ≥100MB to `.gitignore`.
- **Professional README Generation:** Uses OpenAI GPT-4.1 to write a polished `README.md` summarizing your code and files.
- **Simple GitHub Setup:** Initializes git, adds remote & branch, commits, and pushes.
- **Safe and Repeatable:** Detects if it's already a git repo, links to existing remote if found.

---

## File Summary

### `create_github_repo.py`

A self-contained script that:

- Checks for and installs the `openai` Python package if missing.
- Checks for GitHub CLI (`gh`) and authentication status.
- Detects large files, adds them to `.gitignore` if over 100MB.
- Summarizes Python files and generates a professional `README.md` via an OpenAI GPT API call.
- Sets up a local git repo, stages/commits all files, creates or links to a GitHub repo, and pushes changes.
- Supports both public and private repositories.
- Simple, interactive command-line UX.

Full code follows (abridged for README):

```python
# Snippet: See full source for details
import os, sys, subprocess, site
...
# OpenAI & GitHub CLI checks
...
# Large file scan & .gitignore update
...
# README auto-generation (via GPT-4.1)
...
# Git initialization, commit, GitHub repo creation/linking
...
if __name__ == "__main__":
    main()
```

---

## Requirements

- **Python 3.7+**
- **GitHub CLI (`gh`)**: [Installation guide](https://cli.github.com)
- **OpenAI Account & API key** (to generate README.md)
- Internet connection

---

## Notes

- This project is particularly useful for AI, code, or graph-based projects where code, documentation, and data all need to be managed cleanly before open-sourcing.
- No fictional or placeholder demo content; all automation is directly observable in the provided script.

---

## License

[Specify your license here if applicable.]

---

**Questions or issues?**  
Contact [Patrick Stingley](https://github.com/pstingley).