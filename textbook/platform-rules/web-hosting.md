# Web and WebGPU Hosting Basics Précis

> **Not authoritative.** Summary in our own words, last verified **2026-12-30**. The live pages win. Index: [scripts/platform_rules_index.json](../../scripts/platform_rules_index.json).

**Confidence:** medium. Hosting is spread across many providers; this covers common basics only.

## Sources

| ID | Source | What it covers |
|---|---|---|
| gh_pages | [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) | Allowed use and size limits |
| webgpu | [MDN: WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API) | Secure context requirement |
| coi | [MDN: crossOriginIsolated](https://developer.mozilla.org/en-US/docs/Web/API/Window/crossOriginIsolated) | SharedArrayBuffer headers |
| itch_html5 | [itch.io HTML5 games](https://itch.io/docs/creators/html5) | Embedded browser games |

## Summary

- A web game must follow the rules of wherever it is hosted and of any portal that embeds it (for example itch.io). Read that host's terms at project start and before publishing.
- GitHub Pages is not allowed as free hosting for an online business, e-commerce site, or a site mainly facilitating commercial transactions or commercial SaaS, and must not handle sensitive transactions such as passwords or card numbers. Published sites have a 1 GB size limit. A free hobby game is fine; a game that sells items through the site may need different hosting.
- WebGPU is available only in secure contexts (HTTPS) and is not supported by every major browser, so provide a WebGL fallback or a clear message.
- `SharedArrayBuffer` (used by some threaded engines) needs cross-origin isolation headers (COOP `same-origin` and COEP `require-corp` or `credentialless`). Hosts that cannot set headers, such as plain GitHub Pages, cannot enable it directly.
- Privacy: web games that add analytics or cookies must follow privacy law, including children's privacy rules when directed to children, and disclose as described in [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md).

## Open questions

- Portal-specific rules (Poki, CrazyGames, Newgrounds and others) were not reviewed.
- Browser support for WebGPU changes often; check current support before choosing it.
