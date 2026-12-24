"""Verify a research snapshot. Only --publish may contact the public GitHub remote."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

import verify

ROOT = Path(__file__).resolve().parents[1]
REPO = "CPTM511/time-observation-reality"


def require(test, why):
    if not test:
        raise SystemExit(why)


def run(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True).strip()


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def metadata():
    version = (ROOT / "VERSION").read_text().strip()
    require(re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-alpha\.[1-9]\d*)?", version), "Bad VERSION")
    tag = "v" + version
    cff = (ROOT / "CITATION.cff").read_text().splitlines()
    require(f'version: "{version}"' in cff, "Update CITATION.cff")
    date, = [x.split()[-1] for x in cff if x.startswith("date-released:")]
    log = (ROOT / "CHANGELOG.md").read_text().splitlines()
    require(next(x for x in log if x.startswith("## ")) == f"## {tag} · {date}",
            "Update the first CHANGELOG entry and date")
    notes = ROOT / f"releases/{tag}.md"
    require(notes.read_text().strip(), "Add release notes")
    assets = json.loads((ROOT / f"releases/{tag}.json").read_text())
    require(isinstance(assets, list), "The manifest must be a list")
    return tag, notes, assets


def bundle(assets):
    dist = ROOT / "dist"
    require(not dist.is_symlink(), "Unexpected dist symlink")
    dist.mkdir(exist_ok=True)
    paths = []
    lines = []
    for item in assets:
        path = ROOT / item["path"]
        require(path.is_file() and not path.is_symlink() and path.resolve().parent in (ROOT/"paper", dist)
                and re.fullmatch(r"[\w.-]+\.(zip|pdf)", path.name)
                and path.name not in {x.name for x in paths}, "Missing or unsafe asset: " + item["path"])
        digest = sha(path)
        require(path.stat().st_size == item["bytes"] and digest == item["sha256"],
                "Asset mismatch: " + path.name)
        if path.suffix == ".zip":
            with zipfile.ZipFile(path) as z:
                for key in z.namelist():
                    require(not Path(key).is_absolute() and ".." not in Path(key).parts, key)
                require(z.testzip() is None, "Damaged archive: " + path.name)
        lines.append(f"{digest}  {path.name}\n")
        paths.append(path)
    if paths:
        out = dist / "SHA256SUMS"
        require(not out.is_symlink(), "Unexpected checksum symlink")
        out.write_text("".join(lines))
        paths.append(out)
    return paths


def publish(tag, notes, paths):
    require(run("git", "remote", "get-url", "origin") == f"https://github.com/{REPO}.git"
            and run("git", "remote", "get-url", "--push", "origin") == f"https://github.com/{REPO}.git",
            "Unexpected origin")
    require(run("git", "branch", "--show-current") == "main"
            and not run("git", "status", "--porcelain"), "Need a clean main checkout")
    repo = json.loads(run("gh", "api", "repos/" + REPO))
    require(not repo["private"] and repo["full_name"] == REPO and repo["default_branch"] == "main",
            "Expected public repository on main")
    commit = run("git", "rev-parse", "HEAD")
    require(run("git", "ls-remote", "origin", "refs/heads/main").split()[0] == commit,
            "Publish the reviewed main commit first")
    ref = "refs/tags/" + tag
    existing = run("git", "ls-remote", "origin", ref, ref + "^{}")
    if existing:
        require(any(line.split()[0] == commit for line in existing.splitlines()),
                "Tag already points to a different commit")
    else:
        if not run("git", "tag", "-l", tag):
            run("git", "tag", "-a", tag, "-m", f"Time, Observation & Reality {tag}", commit)
        require(run("git", "rev-parse", tag+"^{commit}") == commit, "Local tag mismatch")
        run("git", "push", "origin", ref)
    title = f"{tag} · Time, Observation & Reality"
    prerelease = "-alpha." in tag
    flags = ["--prerelease"] if prerelease else []
    url = run("gh", "release", "create", tag, "--repo", REPO, "--verify-tag",
              "--title", title, "--notes-file", str(notes), *flags, *map(str, paths))
    result = json.loads(run("gh", "api", "repos/" + REPO + "/releases/tags/" + tag))
    require(not result["draft"] and result["tag_name"] == tag, "Check release state")
    require(result["prerelease"] == prerelease, "Check prerelease designation")
    actual = {v["name"]: v for v in result["assets"] if v["state"] == "uploaded"}
    require(set(actual) == {p.name for p in paths}, "Check attached files")
    for p in paths:
        item = actual[p.name]
        require(p.stat().st_size == item["size"], "Remote size mismatch")
        if item.get("digest"):
            require("sha256:"+sha(p) == item["digest"], "Remote hash mismatch")
    print(url)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", help="Create a new public GitHub release")
    args = parser.parse_args()
    tag, notes, assets = metadata()
    verify.main()
    paths = bundle(assets)
    print(tag, "validated.", len(paths), "release assets.", flush=True)
    if args.publish:
        subprocess.run([sys.executable, "tools/replay.py", "--peaks"], cwd=ROOT, check=True)
        publish(tag, notes, paths)
    else:
        print("Offline preflight only. No Git or GitHub changes.")
