# Test report · 26 December 2026

## Automated checks passed

- `npm test`: 8/8 tests passed. Both preliminary unit distributions total 100; all 120 topic cards exist with five examples and expected fields; all model questions have four unique options and explanations; every topic has five distinct concept IDs; 100-question mock selects distinct concepts in the indicative unit distribution; grading and progress import work; the seven descriptive tasks contain practice prompts and self-checks.
- `npm run build`: production Vite bundle built successfully with locally bundled Tamil font assets.
- `node tests/render-smoke.mjs`: server-rendered all 22 app routes without a render exception. This checks route component rendering but not browser clicks or responsive layout.
- Archive integrity: ZIP contents tested during packaging.

## Not exercised by an actual browser in this environment

Playwright's bundled Chromium executable is missing and the installed system Chromium wrapper points to a missing binary. The included optional browser smoke script could not run. Desktop/mobile layout, console state, localStorage interactions and accessibility therefore still need manual browser verification on a computer with a working browser.

## Limits

The 1,947 question records derive from 649 concepts, not 1,947 independent concepts. Generated distractors and difficulty labels need a human Tamil subject review. No verified official previous-year question or final key has been imported. The 90-minute 100-question mock is a Tamil-only practice format rather than the full official Group IV paper.

## English-interface update · 26 December 2026

- All 8 core tests pass; 22 routes server-render; Vite production build succeeds after localization.
- Navigation, controls and guidance use English while Tamil subject material is preserved. The Previous-Year page now links a 2024 official paper and final key with a three-answer Version A cross-check.
- The optional browser smoke test still needs a local Playwright/Chromium installation. No browser click-through or responsive screenshot was completed in this run.
