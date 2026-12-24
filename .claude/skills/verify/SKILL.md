---
name: verify
description: "Check a change to the GitHub profile by rendering it the way GitHub does and trying to find what broke. Use before shipping any change to README.md, but not for scripts or other docs alone."
user-invocable: true
---

Run everything from the repository root.

1. Render: push the branch, then `gh api "repos/natezimm/natezimm/readme?ref=$(git branch --show-current)" -H "Accept: application/vnd.github.html" > /tmp/profile.html`
2. Check the links: `python3 scripts/check_links.py /tmp/profile.html`. If your network blocks a site, use the pull request's Links check for it.
3. Try to break it. Screenshot the page at 850 px and 390 px wide, in light and dark, and look for: anything running off the side, Markdown showing as text, a tool named in the icon row's alt text but missing from the picture (the icon service drops names it doesn't know without an error), and a project line that contradicts that repository's own description.
4. Say what you ran and what it showed. If the page didn't render or a site couldn't be reached, give the error.
