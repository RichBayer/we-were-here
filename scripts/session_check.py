"""Read-only We Were Here V2 check against fetched Git refs. Python 3.9+."""
import re
import subprocess
import sys

MENU = "docs/ai-operations/resume_prompt.md"
RULES = "docs/operations/operating_rules.md"
CHECKER = "scripts/session_check.py"
SECTIONS = ["Purpose", "Gates", "Last session", "Decisions in force",
            "Next", "Read before working", "Closeout updates"]


def git(*args):
    return subprocess.check_output(["git", "--no-pager", *args], text=True)


def document(ref, path):
    value = git("show", ref + ":" + path)
    return re.sub(r"\A---\n.*?\n---\n", "", value, count=1, flags=re.S)


def inspect(branch, name=None):
    errors = []

    def check(condition, description):
        print("OK" if condition else "FAIL", description)
        if not condition:
            errors.append(description)

    git("check-ref-format", "--branch", branch)
    root = "origin/main"
    remote = "origin/" + branch
    check(git("branch", "--show-current").strip() == branch, "selected branch")
    dirty = git("status", "--porcelain")
    ahead, behind = git("rev-list", "--left-right", "--count",
                        "HEAD..." + remote).split()
    print("Ahead:", ahead, "Behind:", behind, "Working tree:", dirty or "clean")
    if branch != "main":
        changed = git("diff", "--name-only", root + "..." + remote, "--",
                      "docs/ai-operations", "docs/operations", CHECKER)
        check(not changed, "shared continuity files unchanged on work branch")
    files = {"README.md": 80, MENU: 20, RULES: 150}
    for path, limit in files.items():
        count = len(document(root, path).splitlines())
        check(0 < count <= limit, f"{path} {count}/{limit}")
    document(root, CHECKER)
    if name:
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", name):
            raise ValueError("invalid work log name")
        path = f"docs/logs/{name}.md"
        menu = document(root, MENU)
        check(any(path in line and f"`{branch}`" in line
                  for line in menu.splitlines()), "live branch and log route")
        log = document(remote, path)
        check(len(log.splitlines()) <= 80, "work log cap")
        blocks = re.split(r"(?m)^## (.+)$", log)
        check(blocks[1::2] == SECTIONS, "seven headings in order")
        sections = dict(zip(blocks[1::2], blocks[2::2]))
        check(all(sections.get(key, "").strip() for key in SECTIONS), "sections populated")
        rows = [line.strip("| ").split("|") for line in
                sections.get("Gates", "").splitlines() if line.startswith("|")]
        rows = [[cell.strip() for cell in row] for row in rows]
        check(rows[:1] == [["Gate", "Status", "Evidence and limits"]], "gate header")
        gates = rows[2:]
        check(bool(gates) and all(len(g) == 3 and g[0] and g[2] and
              g[1] in {"OPEN", "PASS", "FAIL"} for g in gates), "gate records")
        check(len({g[0] for g in gates}) == len(gates), "unique gates")
        paths = re.findall(r"(?m)^- `([^`]+)`", sections.get("Read before working", ""))
        check(len(paths) <= 6, "reading limit")
        for source in paths:
            try:
                content = document(remote, source)
            except subprocess.CalledProcessError:
                content = document(root, source)
            check(content.strip(), source)
        print("Next", sections.get("Next", ""))
        print("Connector conflict warning:", bool(int(ahead) or path in dirty or errors))
    print(git("log", "-15", "--oneline", remote))
    print(git("log", "-10", "--extended-regexp", "--grep=^(save|handoff|closeout)\\(",
              "--name-only", "--oneline", remote))
    return errors


if __name__ == "__main__":
    try:
        problems = inspect(*sys.argv[1:])
    except Exception as exc:
        problems = [str(exc)]
    print("SESSION CHECK: FAIL (" + ", ".join(problems) + ")" if problems
          else "SESSION CHECK: PASS")
    sys.exit(int(bool(problems)))
