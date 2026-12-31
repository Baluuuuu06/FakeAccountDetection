# Fake Account Detection

An educational social-profile analysis and moderation application built with Flask and SQLite. It helps an administrator investigate suspicious accounts using transparent, rule-based risk indicators rather than a black-box classification model.

[Hosted demo](https://fake-account-detection-brown.vercel.app/) · [Source repository](https://github.com/Baluuuuu06/FakeAccountDetection)

## Features

- User registration, login, profile editing, image posts, likes and comments.
- Administrator dashboard with account search, profile inspection and risk-score analysis.
- Manual account classification, warnings and moderation actions.
- Demonstration accounts and local SQLite storage for a reproducible academic prototype.

## How risk scoring works

The application combines four indicators into a score between 0 and 1:

| Indicator | What is examined |
| --- | --- |
| Account age | Newly created profiles |
| Posting frequency | Unusually frequent posting relative to account age |
| Comment keywords | A simplified keyword-based signal |
| Engagement | Unusual like-to-post activity |

The score is a heuristic for review, not proof that an account is fake. An administrator can review and classify the profile. The project does not use a trained Random Forest model and does not claim a measured classification accuracy.

## Technology stack

| Area | Technology |
| --- | --- |
| Application | Python, Flask, Jinja templates |
| Authentication and database | Flask-Login, Flask-SQLAlchemy, Werkzeug password hashing, SQLite |
| Interface | HTML, CSS, Tailwind CSS |
| Images | Pillow |
| Hosting entry point | Vercel WSGI adapter |

## Architecture

```mermaid
flowchart LR
  A["User or administrator"] --> B["Flask routes"]
  B --> C["Authentication and profile logic"]
  B --> D["Risk scoring and moderation"]
  C --> E[("SQLite database")]
  D --> E
  B --> F["Jinja templates and uploaded images"]
```

## Project structure

```text
FakeAccountDetection/
├── api/            # Hosting entry point
├── app.py          # Routes, models and risk-scoring logic
├── instance/       # Local demonstration database
├── static/         # Styles and images
├── templates/      # User and administrator pages
├── requirements.txt
└── vercel.json
```

## Run locally

Use Python 3.10–3.12 and a clean virtual environment. This project includes demonstration data; run it locally with synthetic information.

```bash
git clone https://github.com/Baluuuuu06/FakeAccountDetection.git
cd FakeAccountDetection
python -m venv .venv
```

Activate the environment:

| Windows (PowerShell) | macOS / Linux |
| --- | --- |
| `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |

```bash
python -m pip install -r requirements.txt
```

Set a persistent, randomly generated `SECRET_KEY` in your local environment (required for deployment; fallback sessions expire on restart). Create or rotate the administrator password using the local CLI:

```bash
flask --app app set-admin-password
```

For first-run demonstration seeding, you can instead set `ADMIN_PASSWORD` in your environment (at least 12 characters) before starting Flask. Do not publish credentials or the demonstration database.

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Demonstration walkthrough

1. Register a test user and sign in.
2. Create an image post and explore the feed/profile.
3. Use the local administrator dashboard to search and analyze a demonstration profile.
4. Review the risk indicators before making a manual moderation decision.

## Verification and limitations

- Verify registration, login, profile pages, posting, invalid inputs and administrator authorization against a **disposable local database** before deploying changes.
- The code-hardening changes on this review branch ([PR #1](https://github.com/Baluuuuu06/FakeAccountDetection/pull/1)) passed isolated Flask/SQLite smoke tests. They have not been merged or deployed to the default branch; credential provisioning and full deployment verification are still pending.
- This academic implementation is not a production-ready social network. Review session configuration, credential provisioning, upload safety, CSRF protection and moderation behavior before public use.
- Do not publish real credentials, use demonstration credentials in production, or collect real user data with this prototype. Rotate previously exposed demonstration credentials before deployment.

## Maintainer

[Bala Subrahmanyam Pasumarty](https://github.com/Baluuuuu06) · [Portfolio](https://my-portfolio-cdxs.vercel.app/)
