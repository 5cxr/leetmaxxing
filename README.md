<img src="assets/icon.svg" width="64" height="64" alt="">

# leetmaxxing

Self-hosted A–Z DSA sheet: 18 topics, 455 problems, each with links to video / LeetCode / GfG / article, rebuilt from archived pages.

**Live:** https://5cxr.github.io/leetmaxxing/

## Features

- **The wall** — one square per problem, grouped by topic. Done squares fill in, revise squares get a pink outline. Click a square to jump to that problem.
- **Progress** — solved count with Easy / Medium / Hard splits, per-topic progress, and a "Cleared" stamp on finished topics.
- **Revise list** — ✦ marks a problem for revision; the `✦ Revise` filter shows only those.
- **Filters** — search by name (`/` to focus, `Esc` to clear), difficulty, and todo / done.
- Works on phone and desktop. Respects reduced-motion settings.

Progress (done and revise marks) is stored in browser `localStorage`, so it persists per browser and device. It doesn't sync between devices, and clearing site data resets it. On iPhone, add the site to the home screen so Safari doesn't wipe it after 7 days without a visit.
