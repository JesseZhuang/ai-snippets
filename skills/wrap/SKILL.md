---
name: wrap
description: Wrap up in any workspace repo—gate pending files over 1 MB, commit, and push. No pull request. User may name the repo or use the current Git checkout.
metadata:
  version: "2.0.0"
  display_name: Wrap
  authors:
    - zzhuang
  tags:
    - git
    - push
    - commit
---

# Wrap (`$wrap`)

Use when the user asks to **wrap up**, **commit and push**, or invoke **`$wrap`** / **wrap**. Works for any Git repository under the workspace (or pass `--repo` to the scanner), not only `work`.

## Pick the repository

1. If the user names a workspace repo (e.g. `work`, `algorithm-java`), use `<workspace>/<name>` as the Git root.
2. Otherwise use `git rev-parse --show-toplevel` from the current working directory.
3. If the target repo’s `AGENTS.md` defines commit/branch rules, **follow those** for the commit message and push style.

## Workflow

1. Run `git fetch origin` in the target repo. Inspect branch, `git status`, pending diff, and whether the branch is ahead of upstream. Fast-forward with `git pull --ff-only` when only behind; if **diverged** (ahead and behind), stop and explain—do not reset or rebase unless the user asks.
2. Before staging or pushing, run the bundled large-file scanner (from this skill’s `scripts/` directory):

   ```bash
   python3 ai-snippets/skills/wrap/scripts/pending_large_files.py --repo <repository-path>
   ```

   When the shell cwd is already `ai-snippets`, use `skills/wrap/scripts/pending_large_files.py` instead. The scanner reports staged, unstaged, and non-ignored untracked **regular** files strictly larger than **1,000,000** bytes.

3. If the scan finds large pending files, **stop** and ask whether to **delete** those exact paths. Do not commit or push while waiting. If the user deletes them, rescan. If the user keeps them, continue. If unanswered, do not continue.
4. If there are **no** pending changes and **nothing** to push, stop and report nothing to do.
5. Stage pending files by **explicit path** only (do not use `git add .` or `git add -A`). Omit caches, build outputs, and other paths the repo’s context excludes.
6. Run `git diff --check` and `git diff --cached --check`; fix trailing whitespace on staged lines when reasonable.
7. Commit with a message that matches the repo (e.g. leet repos: short summary; `work`: Conventional Commit). Review staged diff for credentials.
8. **Push** to `origin` (`git push` or `git push -u origin <branch>` if upstream is missing). **Do not** open a pull request.

## Large-file scan output

JSON: `repo_root`, `threshold_bytes`, and `files` with `path` and `bytes`. Symlinks are not reported as large regular files. The scanner is read-only; deletion only happens after the user confirms.