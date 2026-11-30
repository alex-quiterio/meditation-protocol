"""Pull the author's latest version of the book into book/, keeping our tidy layout.

    python3 site/sync.py      then review and `git push` to redeploy

1. Fetches https://github.com/meditationstuff/protocol_1 (adds the `upstream` remote if missing).
2. Merges it with the subtree strategy, so every upstream change lands inside book/. Git follows our
   renames, so edits to chapters and scripts land on their files in book/chapters/ and book/scripts/.
3. Brand-new upstream files arrive at book/'s top level, so they're filed where they belong:
   Markdown into book/chapters/, shell and Ruby scripts into book/scripts/. That gets its own commit.
"""
import pathlib
import subprocess
import sys

UPSTREAM = "https://github.com/meditationstuff/protocol_1.git"
root = pathlib.Path(__file__).resolve().parent.parent
book = root / "book"


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=root, check=check, text=True, capture_output=True)


if git("status", "--porcelain").stdout.strip():
    sys.exit("working tree has uncommitted changes: commit or stash them first")
if git("remote", "get-url", "upstream", check=False).returncode != 0:
    git("remote", "add", "upstream", UPSTREAM)
git("fetch", "upstream")

merge = git("merge", "--no-edit", "-X", "subtree=book", "upstream/master", check=False)
print(merge.stdout.strip() or merge.stderr.strip())
if merge.returncode != 0:
    sys.exit("merge stopped on a conflict. book/ should never be edited here, so take upstream's side:\n"
             "  git checkout --theirs book/<file> && git add book/<file> && git commit")

homes = {".md": "chapters", ".sh": "scripts", ".rb": "scripts"}
moved = []
for f in sorted(book.iterdir()):
    folder = homes.get(f.suffix)
    if f.is_file() and folder and f.name != "README.md":
        git("mv", str(f.relative_to(root)), f"book/{folder}/{f.name}")
        moved.append(f"{f.name} -> book/{folder}/")
if moved:
    git("commit", "-m", "File new upstream files into book/chapters and book/scripts\n\n" + "\n".join(moved))
    print("filed new upstream files:\n  " + "\n  ".join(moved))
print("done. review with `git log --stat -3`, then `git push` to redeploy")
