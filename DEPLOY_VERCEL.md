# Deploy on Vercel

This repository is a static React/Vite app. No backend, environment variables, database, or authentication are required.

1. Import this GitHub repository into Vercel.
2. Leave the root directory at the repository root (the directory containing `package.json`).
3. Use the Vite framework preset. The committed `vercel.json` specifies `npm run build`, `dist`, and an SPA rewrite to `index.html`.
4. Deploy. Open the provided URL, then test the dashboard, a lesson, quiz, and the 100-question mock.

The URL fragment navigation (`/#topic/grammar-3`) is handled in the browser. The SPA rewrite also serves `index.html` for direct paths. Browser progress is stored in each visitor's localStorage; it does not sync between devices. Use the JSON export/import controls to move progress manually.

Vercel documentation: https://vercel.com/docs/frameworks/frontend/vite and https://vercel.com/docs/project-configuration/vercel-json
