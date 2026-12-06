<img src="assets/icon.svg" width="64" height="64" alt="">

# leetmaxxing

Self-hosted DSA sheet: topics, problems, and links (video / LeetCode / GfG / article), rebuilt from archived pages. Progress (done ✓ and revise ★) is kept in browser `localStorage`, so it persists per browser/device.

## Run locally

```
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Rebuild data

`data.js` is generated from two saved archive pages:

```
python3 scripts/extract.py NEW_PAGE.html OLD_PAGE.html data.js
```

- `NEW_PAGE`: 2025 Next.js version (topics, problems, video/LeetCode/article links).
- `OLD_PAGE`: 2023 WordPress version, used only for GfG links. Its bit.ly links are resolved via `scripts/bitly_resolved.json`.
