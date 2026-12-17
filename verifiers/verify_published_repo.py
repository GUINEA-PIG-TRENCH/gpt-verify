#!/usr/bin/env python3
"""Reproduce the green checks for the three repos published on 2026-12-17.

Clones the pinned SHA, runs the repo's own test/verification command, and
exits nonzero on any mismatch. Structural presence is not treated as proof.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPOS = {
    "shadergate-mvp": (
        "https://github.com/GUINEA-PIG-TRENCH/shadergate-mvp.git",
        "5b25cf17be724deb9c695e80af09565be692cfea",
    ),
    "simp-voxel-core": (
        "https://github.com/GUINEA-PIG-TRENCH/simp-voxel-core.git",
        "45a8c62d384ef701303d19fe3f69aaf13cb17b39",
    ),
    "cinema-fabric": (
        "https://github.com/GUINEA-PIG-TRENCH/cinema-fabric.git",
        "ec014262396722369a21ea85431d05ee63480554",
    ),
}


def run(cmd, cwd=None):
    print("+", " ".join(cmd) if isinstance(cmd, list) else cmd, flush=True)
    r = subprocess.run(
        cmd, cwd=cwd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
    )
    out = r.stdout or ""
    print(out[-4000:] if len(out) > 4000 else out, end="", flush=True)
    return r


def clone(url, sha, dest):
    subprocess.run(["git", "init", "-q", str(dest)], check=True)
    subprocess.run(["git", "-C", str(dest), "remote", "add", "origin", url], check=True)
    subprocess.run(
        ["git", "-C", str(dest), "fetch", "-q", "--depth", "1", "origin", sha],
        check=True,
    )
    subprocess.run(["git", "-C", str(dest), "checkout", "-q", "FETCH_HEAD"], check=True)


def npm_cmd():
    if os.name == "nt":
        for candidate in (
            shutil.which("npm.cmd"),
            shutil.which("npm"),
            r"C:\Program Files\nodejs\npm.cmd",
        ):
            if candidate:
                return candidate
    return "npm"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", choices=sorted(REPOS))
    args = ap.parse_args()

    url, sha = REPOS[args.repo]
    with tempfile.TemporaryDirectory(prefix="verify-published-") as td:
        root = Path(td) / "repo"
        clone(url, sha, root)
        print(f"cloned {args.repo} at {sha}", flush=True)

        if args.repo == "shadergate-mvp":
            r = run([npm_cmd(), "test"], cwd=root)
            ok = r.returncode == 0 and "pass 13" in r.stdout and "fail 0" in r.stdout
        elif args.repo == "simp-voxel-core":
            r = run([sys.executable, "-m", "pip", "install", "-e", ".[dev]"], cwd=root)
            if r.returncode != 0:
                ok = False
            else:
                r2 = run([sys.executable, "-m", "pytest", "-q"], cwd=root)
                ok = r2.returncode == 0 and "22 passed" in r2.stdout
        else:
            r = run([sys.executable, "-m", "pytest", "-q"], cwd=root / "gif-engine/fluxflip")
            pytest_ok = r.returncode == 0 and "29 passed" in r.stdout
            r2 = run(
                ["node", "scripts/verify_fluxflip_cleanroom.mjs", "--tamper-test"],
                cwd=root,
            )
            clean_ok = (
                r2.returncode == 0
                and "STATUS     : PASS" in r2.stdout
                and "REJECTED" in r2.stdout
            )
            ok = pytest_ok and clean_ok

        print(f"VERDICT: {'PASS' if ok else 'FAIL'} [{args.repo}]")
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()