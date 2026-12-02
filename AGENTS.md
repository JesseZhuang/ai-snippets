# Workspace

Multi-repo learning and tooling under `/Users/zzhuang/workspace`.

## Repos

- work — Personal work repo (trace logs, `pins` mirrors, skills); see [work/AGENTS.md](../work/AGENTS.md)
- ai-snippets — Agent skills and config (this repo)
- algorithm-java — Java algorithm practice and LeetCode solutions with Gradle
- astro-leet — Astro blog for LeetCode explanations
- CSAPP — Computer Systems course work with C/C++ and LeetCode
- in_code_learning_rust — Rust learning and LeetCode with Cargo
- InCodeLearning-Python3 — Python3 learning and LeetCode
- leetcode-companywise-interview-questions — LeetCode questions by company (CSV)
- shoplist — Mobile shopping list app with ML backend

## Workspace skills (`.agents/skills`)

When the workspace root is open, agent skills are merged under **`.agents/skills/`** (absolute symlinks per skill):

| Skill | Source |
| --- | --- |
| `article`, `leet`, `pr-review`, `wrap` | `ai-snippets/skills/<name>` |
| `pins`, `stl-jz` | `work/skills/<name>` |

**`.cursor/skills`**, **`.claude/skills`**, and **`.codex/skills`** point at `.agents/skills`. Per-skill copies also live in **`~/.agents/skills/<name>`** for sessions outside this workspace tree.

Skill versions are in each `SKILL.md` `metadata.version` (`wrap` **2.0.0** includes 1 MB gating + push; ai-snippets skills otherwise **1.0.0**).

## Wrap

Invoke **`wrap`** / **`$wrap`** to finish in any workspace repo: [`skills/wrap/SKILL.md`](skills/wrap/SKILL.md).