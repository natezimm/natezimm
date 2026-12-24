# CLAUDE.md

This repository holds only Nathan's GitHub profile README (`README.md`), shown on github.com/natezimm.

**Before you change it,** write the goal and a `done_when` (what the rendered profile should show) in your first reply.

**Done means checked:** the `verify` skill (`.claude/skills/verify/SKILL.md`) has been followed, and the pull request's checks pass.

**What the profile is for:** someone who has never met Nathan should see in a few seconds what he builds and where to try it.

- Lead with C#, .NET and Angular, his specialty, rather than a long list of stacks.
- The tools row is what he uses now, at work as well as in these repositories. Don't trim a tool because no public repository uses it, and ask before adding or removing one.
- Each project gets one line: what it is in plain words, then what it's built with. No "case study" or other jargon.
- Link projects to their repositories. The live demos are reached through nathanzimmerman.com.
- Keep it short. History, badges and plans don't belong here.

**Rules a check enforces** on pull requests (`agent-rules.yml` runs `scripts/check_agent_rules.py`, and `links.yml` runs `scripts/check_links.py`):

- Branch names never start with `claude`.
- No IP addresses, home folder paths, SSH user names or private instance names; the `AGENT_RULES_FORBIDDEN` repository variable lists the private terms.
- Every link and image in `README.md` works, and every image has alt text.
