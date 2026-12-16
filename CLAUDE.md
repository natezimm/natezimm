# CLAUDE.md

This repository holds only Nathan's GitHub profile README (`README.md`), shown on github.com/natezimm.

**Before you change it,** write the goal and a `done_when` (what the rendered profile should show) in your first reply.

**Done means checked:** `python3 scripts/check_agent_rules.py` passes, and every link and image in the diff resolves.

**Rules a check enforces** (`agent-rules.yml` runs `scripts/check_agent_rules.py` on pull requests):

- Branch names never start with `claude`.
- No IP addresses, home folder paths, SSH user names or private instance names; the `AGENT_RULES_FORBIDDEN` repository variable lists the private terms.
