#!/usr/bin/env python3
"""Report pending regular files larger than a byte threshold in a Git repo."""

from __future__ import annotations

import argparse
import json
import os
import stat
import subprocess
import sys
from pathlib import Path


def git_paths(repo: Path, *args: str) -> set[str]:
    result = subprocess.run(
        ["git", *args, "-z"],
        cwd=repo,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return {os.fsdecode(raw_path) for raw_path in result.stdout.split(b"\0") if raw_path}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path.cwd(),
        help="Git repository or subdirectory (default: current directory)",
    )
    parser.add_argument(
        "--threshold",
        type=int,
        default=1_000_000,
        help="Report files strictly larger than this many bytes (default: 1000000)",
    )
    args = parser.parse_args()
    if args.threshold < 0:
        parser.error("--threshold must be non-negative")

    try:
        root = Path(
            subprocess.run(
                ["git", "rev-parse", "--show-toplevel"],
                cwd=args.repo,
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            ).stdout.strip()
        )
        pending = set().union(
            git_paths(root, "diff", "--name-only", "--no-renames"),
            git_paths(root, "diff", "--cached", "--name-only", "--no-renames"),
            git_paths(root, "ls-files", "--others", "--exclude-standard"),
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"cannot inspect pending Git files: {exc}", file=sys.stderr)
        return 2

    files = []
    for relative_path in sorted(pending):
        path = root / relative_path
        try:
            info = path.lstat()
        except OSError:
            continue
        if stat.S_ISREG(info.st_mode) and info.st_size > args.threshold:
            files.append({"path": relative_path, "bytes": info.st_size})

    print(
        json.dumps(
            {
                "repo_root": str(root),
                "threshold_bytes": args.threshold,
                "files": files,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())