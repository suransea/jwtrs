"""Select the highest Conventional Commit bump since the current release tag."""
import re
import subprocess
from pathlib import Path


def next_version(current, messages):
    major, minor, patch = map(int, current.split("."))
    level = 0
    for message in messages:
        if re.search(r"^BREAKING[ -]CHANGE: ", message, re.M):
            return f"{major + 1}.0.0"
        match = re.match(r"([a-z]+)(?:\([^)]+\))?(!?): ", message)
        if not match:
            continue
        kind, breaking = match.groups()
        if breaking:
            return f"{major + 1}.0.0"
        if kind == "feat":
            level = 2
        elif kind in ("fix", "perf", "revert"):
            level = max(level, 1)
    if level == 2:
        return f"{major}.{minor + 1}.0"
    if level == 1:
        return f"{major}.{minor}.{patch + 1}"
    return None


if __name__ == "__main__":
    manifest = Path("Cargo.toml")
    text = manifest.read_text()
    match = re.search(r'^version = "(\d+\.\d+\.\d+)"$', text, re.M)
    if not match:
        raise SystemExit("Expected a stable package version in Cargo.toml")
    current = match[1]
    tag = f"refs/tags/{current}"
    subprocess.run(["git", "merge-base", "--is-ancestor", tag, "HEAD"], check=True)
    history = subprocess.check_output(
        ["git", "log", "-z", "--format=%B", f"{tag}..HEAD"], text=True
    )
    version = next_version(current, history.split("\0"))
    if version:
        manifest.write_text(text[:match.start(1)] + version + text[match.end(1):])
        print(version)
