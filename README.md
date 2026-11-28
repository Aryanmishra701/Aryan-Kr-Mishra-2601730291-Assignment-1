# Smart Personal Portfolio & Career Showcase — Integrated Capstone

**B.Tech AIML | Web Development I | Assignments 1, 2 and 3 integrated**

## Project overview
This capstone consolidates the learning outcomes of the three uploaded Web Dev I lab assignments into one working full-stack portfolio application.

### Assignment 1 — HTML foundation
- Semantic `header`, `nav`, `main`, `section`, and `footer`.
- Hero and About sections with a profile image and meaningful alt text.
- Project articles, skills data table, and contact form with labels and required fields.
- Internal navigation and a keyboard-accessible “Skip to main content” link.
- Organized lowercase filenames and clean HTML templates.

### Assignment 2 — CSS Core
- External stylesheet, consistent HEX theme and Google Fonts.
- Element/class/ID selectors, box model spacing, borders and shadows.
- Styled navigation, skills table, buttons, visual separators.
- Sticky navigation and fixed back-to-top control.

### Assignment 3 — Advanced CSS
- Flexbox for navigation and hero layout; CSS Grid for skills and projects.
- Responsive media queries and relative units.
- Hover states, transitions, transforms and keyframe animation.
- Reduced-motion accessibility support.

## Full-stack capstone extensions
- Flask backend and SQLAlchemy persistence.
- SQLite database initialized automatically.
- Contact messages stored in database.
- Admin authentication and dashboard to add/delete projects and skills and review messages.
- TF-IDF FAQ retrieval assistant using a curated FAQ corpus (not a generative LLM).

## Requirements and setup
Python 3.10+. Install dependencies:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```
Copy `.env.example` to `.env`. Change `SECRET_KEY`, `ADMIN_USERNAME`, and `ADMIN_PASSWORD`.

Run `python app.py`, then open `http://127.0.0.1:5000`. Admin login: `/admin/login`.
Development default credentials are `admin` / `ChangeMe123!`; change them before use.

## Personalization
Update profile details in `.env`; rewrite About content; replace `static/images/profile-avatar.svg` with your own photo if desired while retaining descriptive alt text; replace sample projects/skills through the dashboard; update FAQ entries in `assistant.py`; add a resume and link if required.

## Testing
Test 375px, 430px, 768px, 1024px, 1366px and 1920px viewports. Verify keyboard skip link, navigation, profile image alt text, skills table, contact form and persistence, FAQ answers, admin login and dashboard operations.

## Security and limitations
This is an academic prototype. Use a strong secret and admin password. Before public deployment, add CSRF protection, rate limiting, secure cookie settings, HTTPS, password reset, audit logging and automated tests. The FAQ assistant performs similarity-based retrieval from manually maintained answers; it is not generative AI.

## GitHub submission
```bash
git init
git add .
git commit -m "Build integrated AIML portfolio capstone"
git branch -M main
git remote add origin https://github.com/<username>/<repository>.git
git push -u origin main
```
