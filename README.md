# TNPSC Tamil Master Academy

React + Vite frontend-only learning site for TNPSC Group IV Tamil and Group II/IIA Tamil. Opens at the dashboard without login. All app data, scripts and Tamil fonts ship locally; no backend or runtime API.

## Start

```bash
npm install
npm run dev -- --host 127.0.0.1
```

For Vercel deployment, import the GitHub repository and see [DEPLOY_VERCEL.md](DEPLOY_VERCEL.md). The committed `vercel.json` sets the Vite build and static output.

Create a production bundle with `npm run build`. Serve `dist/` as static files. A locally served copy works without internet. A remote installation is **not** pre-cached by a service worker for offline reloads; download the build first and serve it locally.

## Learning

- Group IV Code 496 and Group II/IIA 2026 preliminary Tamil: seven official units, indicative 100-question distribution, 120 editorial topic cards. All 120 cards have a Tamil introduction, Tanglish explanation, further explanation, five examples, contextual note, memory prompt, exam note, common-error note and revision summary. The original ten showcase lessons are longer; remaining cards are concise.
- Group II/IIA 2026 Main Paper I: seven descriptive task areas with original writing prompts, examples, self-check lists and saved answers. The model answer is for self-review; the app does not automatically grade prose.
- 1,947 model question records from 649 distinct underlying prompt concepts. Three differently worded questions often share one concept. Each topic has at least five concepts. Basic/intermediate/advanced labels identify practice rounds; the difficulty of reworded items has not been independently calibrated.
- The 100-question Group IV Tamil-only practice mock selects 100 distinct concepts, uses the indicative unit distribution, tracks answers and review marks, and provides a 90-minute **practice** timer, scoring, explanations and weak units. The official Group IV *whole paper* has 200 questions / 3 hours and Tamil accounts for 100 questions / 150 marks. The 80/100 indicator is a practice target, not an official score or guarantee.
- 18 memory cards, topic tests, daily practice, flip flashcards, matching, drag/drop with touch fallback, fill-in, clickable visual steps and mind map, slow learner mode and browser text-to-speech.
- localStorage: completion, notes, bookmarks, quizzes, mock results, revision, XP, streak and theme. JSON export/import and reset in the footer.

## Source status

The unit distribution and the 2026 Group II/IIA Main task list follow official TNPSC documents. The 120 topic cards are an **editorial index** of the syllabus, with some official clauses grouped and supplemental Kural chapter/scholar drill cards. They are not a line-by-line reproduction of all wording in the PDFs. Model questions are original practice. No individual previous-year question is marked official because source paper and final-key verification has not been completed; the previous-year page links to TNPSC indices. See `RESEARCH_SOURCES.md`, `SYLLABUS_COVERAGE.md` and `CONTENT_STATUS.md`.

## Verification

`npm test` tests structure, all-topic coverage, model-question integrity, mock concept uniqueness, scoring and stored progress validation. `npm run build` produces the static bundle. Browser visual testing still requires a working Chromium installation; see `TEST_REPORT.md`.

## Language and previous papers

Navigation, buttons and study instructions are in English; Tamil subject material stays in Tamil. The Previous-Year page links the official 2024 Group IV Tamil booklet and final key, with a small verified answer reference. PDF links require internet; lessons, model questions and progress remain local.
