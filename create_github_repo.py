import os
import json
import subprocess
import sys
import site


AUTHOR = "Patrick Stingley"


def run(cmd, exit_on_fail=True):
    print(f"→ {cmd}")
    result = subprocess.run(cmd, shell=True)
    if exit_on_fail and result.returncode != 0:
        print("❌ Command failed, aborting.")
        sys.exit(1)
    return result.returncode, result.stdout if hasattr(result, "stdout") else None


# -------- Ensure OpenAI Installed --------
def add_user_site_to_path():
    try:
        user_site = site.getusersitepackages()
        if user_site and user_site not in sys.path:
            print(f"Adding user site-packages to sys.path: {user_site}")
            sys.path.append(user_site)
    except:
        pass


def ensure_openai_installed():
    add_user_site_to_path()
    try:
        import openai
        return
    except ImportError:
        print("⚠️ Installing OpenAI package...")
        run(f'"{sys.executable}" -m pip install openai')
        add_user_site_to_path()


ensure_openai_installed()
from openai import OpenAI
client = OpenAI()


# -------- GitHub Login Check --------
def ensure_gh_ready():
    print("Checking GitHub CLI...")
    if run("gh --version", exit_on_fail=False)[0] != 0:
        print("GitHub CLI not installed. Visit https://cli.github.com")
        sys.exit(1)

    print("Checking GitHub auth...")
    if run("gh auth status", exit_on_fail=False)[0] != 0:
        print("You are not logged in. Running gh auth login...")
        run("gh auth login")


# -------- Big File Handling --------
def scan_large_files(base_dir, warn=50, block=100):
    warn *= 1024 * 1024
    block *= 1024 * 1024
    warn_list, block_list = [], []

    for root, _, files in os.walk(base_dir):
        for f in files:
            p = os.path.join(root, f)
            try:
                size = os.path.getsize(p)
            except:
                continue
            rel = os.path.relpath(p, base_dir).replace("\\", "/")
            if size >= block:
                block_list.append(rel)
            elif size >= warn:
                warn_list.append(rel)

    return warn_list, block_list


def update_gitignore(base_dir, block_list):
    if not block_list:
        return
    gi = os.path.join(base_dir, ".gitignore")
    existing = set()
    if os.path.exists(gi):
        with open(gi) as f:
            existing = set(line.strip() for line in f)

    with open(gi, "a") as f:
        f.write("\n# Auto ignore large files\n")
        for rel in block_list:
            if rel not in existing:
                f.write(rel + "\n")
            top = rel.split("/")[0] + "/"
            if top not in existing:
                f.write(top + "\n")

    print("✅ Updated .gitignore")


def handle_large_files(base_dir):
    warn, block = scan_large_files(base_dir)
    if warn:
        print("\n⚠️ Files >= 50MB detected:")
        for w in warn:
            print(" ", w)
    if block:
        print("\n⛔ Files >= 100MB detected — auto-ignoring")
        for b in block:
            print(" ", b)
        update_gitignore(base_dir, block)


# -------- README Generator --------
def summarize_files():
    out = []
    for f in os.listdir("."):
        if f.endswith(".py"):
            try:
                with open(f, "r", encoding="utf8", errors="ignore") as fh:
                    out.append(f"\n### {f}\n```python\n{fh.read()[:8000]}\n```")
            except:
                pass
    return "\n".join(out) if out else "No code files found."


def build_readme(repo):
    prompt = f"""
Write a professional README for this repo.

Author: {AUTHOR}
Repo: {repo}

Explain:
- what this does
- simple explanation
- usage idea
- summarize listed files
- be accurate and not fictional

Files:
{summarize_files()}
"""
    print("🧠 Asking OpenAI to write README...")
    resp = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": prompt}],
    )
    text = resp.choices[0].message.content
    with open("README.md", "w", encoding="utf8") as f:
        f.write(text)
    print("✅ README.md generated")


# -------- Git Repo Detection --------
def is_git_repo():
    return os.path.isdir(".git")


def has_remote():
    r = subprocess.run("git remote", shell=True, capture_output=True, text=True)
    return "origin" in r.stdout


# -------- MAIN --------
def main():
    base = os.getcwd()
    print("\n===================================")
    print(" Create GitHub Repo From This Folder")
    print("===================================\n")
    print("Working in:\n", base, "\n")

    ensure_gh_ready()

    repo = input("GitHub repo name: ").strip()
    if not repo:
        print("Repo name required")
        return

    pub = input("Public? (P=yes): ").strip().upper()
    visibility = "--public" if pub == "P" else "--private"

    run(f'git config --global --add safe.directory "{base.replace("\\", "/")}"')

    handle_large_files(base)
    build_readme(repo)

    if not is_git_repo():
        print("Initializing fresh git repo")
        run("git init")

    run("git add .")
    run('git commit -m "Initial commit"', exit_on_fail=False)
    run("git branch -M main", exit_on_fail=False)

    print("\nChecking if GitHub repo already exists...")
    exists = run(f'gh repo view "{repo}"', exit_on_fail=False)[0] == 0

    if exists:
        print("✔ Repo exists — linking instead of creating")
        if not has_remote():
            run(f'git remote add origin https://github.com/pstingley/{repo}.git')
    else:
        print("Creating new GitHub repo")
        run(f'gh repo create "{repo}" {visibility} --source=. --remote=origin')

    run("git push -u origin main")
    print("\n🎉 Completed successfully!")
    print(f"https://github.com/pstingley/{repo}")

    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
