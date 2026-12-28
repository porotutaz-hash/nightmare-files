---
name: open-montage
description: Produce or edit a video with OpenMontage (pipelines for script, assets, voice, editing, rendering). Use when the user asks for OpenMontage by name, or wants a video made through its pipelines. Not for the regular Bolt vs Brick episodes, which use studio/.
---

# OpenMontage

OpenMontage is a full project, not a single skill. It lives outside this repository, in `~/OpenMontage` (or `$OPENMONTAGE_DIR`).

1. If `~/OpenMontage/.venv` is missing, run `bash .claude/skills/open-montage/install.sh`.
2. Read `~/OpenMontage/AGENT_GUIDE.md` and follow its production workflow from that directory.
3. Run `make -C ~/OpenMontage preflight` to see which tools work without an API key.

The rules of this repository's CLAUDE.md still win. Never write API keys in this repository: it is public. Ask before any paid generation.
Source: https://github.com/OpenMontageInc/OpenMontage (AGPL-3.0).
