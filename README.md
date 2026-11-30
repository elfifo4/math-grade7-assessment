# מוכנים לחנוכה? – Grade 7 Math Assessment

### 🔗 [לפתיחת המבדק באתר: https://elfifo4.github.io/math-grade7-assessment/](https://elfifo4.github.io/math-grade7-assessment/)

Independent, Hebrew RTL, browser-only assessment for the six topics in the Hanukkah reinforcement syllabus (2026). No institutional affiliation, tracking, login, backend or transmission of answers.

## Run
Open `index.html` directly, including offline. The social preview image is used only by platforms after deployment. The application stores one active session/report in localStorage (when available). A new activity replaces it; print the report before starting another if you want to keep it.

## Navigation
Each question and report has its own session-specific hash URL. Browser Back and Forward restore the corresponding screen without creating duplicate entries on answer changes. Answers stay in local storage; an old session link cannot reopen a replaced activity. Refreshing a valid route restores the corresponding screen when local storage is available.

## Coverage
Two forms, each with 48 questions (eight per topic): first-quadrant coordinates; signed numbers; addition and subtraction; angle notation and comparison; angle calculations, bisectors, adjacent and vertical angles; triangles and quadrilaterals. Some concept checks repeat across forms. Questions and diagrams are original and based on the supplied syllabus; the school documents and its logos are not redistributed.

The 8-question topic score is only indicative. Skipped and not-yet-taught questions reduce coverage and do not count towards accuracy; 'I don't know' counts as incorrect. Practice results are not diagnostic. The site does not assume a confirmed match between specific days and topics.

## Publish
Hosted with GitHub Pages from `main` (root). Live at `https://elfifo4.github.io/math-grade7-assessment/`; the social preview is `https://elfifo4.github.io/math-grade7-assessment/og-image.png` (1200×630). The HTML uses absolute OG/Twitter metadata for this URL; update it if the site is hosted elsewhere.

## Local checks
See `test_assessment.py` for browser smoke tests and `test_navigation.py` for browser history regression tests. Requires Python, Playwright, and Chromium. The app itself has no dependencies.
