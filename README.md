# מוכנים לחנוכה? – Grade 7 Math Assessment

Independent, Hebrew RTL, browser-only assessment for the six topics in the Hanukkah reinforcement syllabus (2026). No institutional affiliation, tracking, login, backend or transmission of answers.

## Run
Open `index.html` directly, including offline. The social preview image is used only by platforms after deployment. The application stores one active session/report in localStorage (when available). A new activity replaces it; print the report before starting another if you want to keep it.

## Coverage
Two forms, each with 48 questions (eight per topic): first-quadrant coordinates; signed numbers; addition and subtraction; angle notation and comparison; angle calculations, bisectors, adjacent and vertical angles; triangles and quadrilaterals. Some concept checks repeat across forms. Questions and diagrams are original and based on the supplied syllabus; the school documents and its logos are not redistributed.

The 8-question topic score is only indicative. Skipped and not-yet-taught questions reduce coverage and do not count towards accuracy; 'I don't know' counts as incorrect. Practice results are not diagnostic. The site does not assume a confirmed match between specific days and topics.

## Publish
1. Create an empty public repository `elfifo4/math-grade7-assessment`.
2. Upload `index.html`, `og-image.png`, `README.md`, `.nojekyll` at the root of `main`.
3. Settings → Pages → Deploy from a branch → `main` / `(root)` → Save.
4. Verify `https://elfifo4.github.io/math-grade7-assessment/` and `https://elfifo4.github.io/math-grade7-assessment/og-image.png` after deployment. The HTML uses absolute OG/Twitter metadata for this URL; update if hosted elsewhere.

## Local checks
See `test_assessment.py` for browser smoke tests. Requires Python, Playwright, and Chromium. The app itself has no dependencies.
