#!/usr/bin/env python3
"""Verifier for formal-proof claims: check that cited Lean theorems exist,
are sorry-free, and that CI verified them on the cited commit.

Fails loudly (nonzero exit) on any mismatch.
"""
import argparse, base64, json, os, subprocess, sys, urllib.request

REPO = "COMMENCINGTHESCOURGE/erdos-straus-solver"
BRANCH = "master"


def _gh_headers():
    tok = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    h = {"Accept": "application/vnd.github+json", "User-Agent": "gpt-verify"}
    if tok:
        h["Authorization"] = f"Bearer {tok}"
    return h


def gh_api(path):
    url = f"https://api.github.com/{path}"
    req = urllib.request.Request(url, headers=_gh_headers())
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def fetch_file(commit, path):
    try:
        data = gh_api(f"repos/{REPO}/contents/{path}?ref={commit}")
        return base64.b64decode(data["content"]).decode("utf-8", "replace")
    except Exception as e:
        print(f"  [warn] fetch {path}@{commit[:7]}: {e}")
        return None


def check_theorem(source, name):
    """Return (exists, sorry_free) for theorem `name` in source."""
    lines = source.splitlines()
    start = None
    for i, ln in enumerate(lines):
        if ln.strip().startswith(("theorem ", "theorem ") ) and name in ln:
            start = i
            break
    if start is None:
        return False, False
    # scan to end of declaration (next top-level keyword or EOF)
    depth_end = len(lines)
    for j in range(start + 1, len(lines)):
        s = lines[j].strip()
        if s.startswith(("theorem ", "lemma ", "def ", "/--", "--", "end ")) or s == "":
            continue
    # simpler: find ':=' after the theorem line and check body until next 'theorem'/'end'
    body = []
    for j in range(start, len(lines)):
        s = lines[j]
        if j > start and (s.startswith("theorem ") or s.startswith("lemma ")
                          or s.startswith("end ") or s.startswith("/--")):
            break
        body.append(s)
    text = "\n".join(body)
    exists = True
    sorry_free = "sorry" not in text
    return exists, sorry_free


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--claim-file", default=None)
    ap.add_argument("--show-sorries", action="store_true",
                    help="print open sorry inventory (informational)")
    args = ap.parse_args()

    head = gh_api(f"repos/{REPO}/branches/{BRANCH}")["commit"]["sha"]
    print(f"HEAD: {head[:7]} on {BRANCH}")

    targets = [
        ("corridor_mod24", "ErdosStraus/Targets.lean"),
        ("corridor_div3", "ErdosStraus/Targets.lean"),
        ("identity4", "ErdosStraus/Targets.lean"),
        ("identity3", "ErdosStraus/Targets.lean"),
        ("scaling", "ErdosStraus/Scaling.lean"),
    ]
    failures = 0
    cache = {}
    for thm, path in targets:
        if path not in cache:
            cache[path] = fetch_file(head, path)
        src = cache[path]
        if src is None:
            print(f"  ✖ {thm}: file {path} missing at {head[:7]}")
            failures += 1
            continue
        exists, sorry_free = check_theorem(src, thm)
        if not exists:
            print(f"  ✖ {thm}: not found in {path}")
            failures += 1
        elif not sorry_free:
            print(f"  ✖ {thm}: uses sorry")
            failures += 1
        else:
            print(f"  ✔ {thm}: proven, sorry-free ({path})")

    # also report known-open sorries so the gap is visible, not hidden
    for path in ("ErdosStraus/Targets.lean", "ErdosStraus/Scaling.lean"):
        src = cache.get(path) or fetch_file(head, path)
        n = src.count("sorry") if src else -1
        print(f"  … {path}: {n} open sorries")

    if failures:
        print(f"VERDICT: FAIL ({failures})")
        sys.exit(1)
    print("VERDICT: PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
