# Joshua Jay Castino — Personal Portfolio

A premium **blue & black** personal portfolio website built with **Python Flask**, HTML, CSS, and JavaScript. It showcases projects, tech stack, skills, achievements, gallery, and a working contact form.

## Features
- Hero section with typing effect and real profile photo
- About Me with animated stat counters
- Project gallery with working filters (All / AI / Web / System) and a details modal
- Tech stack grid, skills with animated progress bars
- Achievements (verified items only — placeholders are clearly marked)
- Gallery (real photo + placeholders for future photos)
- Contact form that saves messages to SQLite (`messages.db`)
- Admin page at `/messages` listing contact messages
- Dark / light mode toggle (saved in localStorage)
- Fully responsive (desktop, tablet, mobile), smooth scrolling, scroll-reveal animations
- SEO meta tags; Google Fonts (Poppins/Inter) with system-font fallbacks if offline

## Run locally

### Windows (PowerShell, from this project folder)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000

### Linux / macOS
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000

## How to add a project
Edit `data.py` and add a dict to `PROJECTS` (copy an existing one). Fields:
- `slug` — unique, lowercase, no spaces (used in the URL `/project/<slug>`)
- `title`, `category` — category must be `AI`, `Web`, or `System` to match the filter buttons
- `description`, `tech` — list of technologies
- `status` — `Completed`, `In Development`, or `Proposal`
- `gradient` — a blue-toned CSS gradient for the card cover
- `demo_url`, `github_url` — leave as `None` until you have a REAL link. The site shows "Coming soon" instead of a fake link.

## How to change links / statuses
- **Contact links (email, Facebook, GitHub, LinkedIn):** edit the Contact section in `templates/index.html` — they are marked as placeholders.
- **Project status or links:** edit the matching dict in `data.py`.
- **Achievements / gallery:** edit `ACHIEVEMENTS` / `GALLERY` in `data.py`. Replace placeholder cards with real ones; do not add certificates or wins you do not have.
- **Profile photo:** replace `static/images/profile.jpg`.

## Contact messages
Messages from the form are saved in `messages.db` (SQLite, auto-created). View them at http://127.0.0.1:5000/messages.
**Security note:** that page has no login. Before deploying publicly, protect it (for example, add a login or remove the route).

## Deploy on Render (free tier)
1. Push this folder to a public GitHub repo (do NOT commit `messages.db`, `venv/`, or any `.env` — they are in `.gitignore`).
2. On Render: **New → Web Service**, pick the repo, Branch `main`.
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app` (`gunicorn` is already in `requirements.txt`).
5. Free tier sleeps after ~15 minutes idle; the first load after that takes 30–60 seconds.
6. Note: on Render's free tier the filesystem resets on redeploy, so contact messages in `messages.db` will not persist long-term. For real use, switch to a hosted database later.

## Project structure
```
joshua-portfolio/
  app.py            Flask app: routes /, /project/<slug>, /contact, /messages
  data.py           All portfolio content (projects, tech, skills, achievements, gallery)
  requirements.txt  flask==3.0.0
  README.md
  .gitignore
  templates/
    base.html       Navbar, footer, project modal, theme toggle
    index.html      All sections of the single-page portfolio
    messages.html   Admin list of contact messages
  static/
    css/style.css   Blue & black theme, glassmorphism, responsive
    js/main.js      Typing effect, filters, modal, counters, theme, contact form
    images/profile.jpg
```
