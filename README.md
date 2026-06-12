# Sangeetha swaminathan — Portfolio (Django MVT + Tailwind CMS)

A premium, dark-mode developer portfolio powered by a Django backend where **every piece of
content is editable from the Django admin** — profile, hero keywords, stats, skills,
experience, projects, achievements, certifications, education, testimonials, SEO and site
settings. No code changes needed to update the site.

## Stack
- Python 3.12+ / Django 5+
- MVT architecture, two apps: `accounts` (custom UUID user) + `portfolio` (all content)
- SQLite by default (zero config) — PostgreSQL optional via `.env`
- Tailwind (Play CDN), AOS, Typed.js, Font Awesome on the frontend

## Quick start

```bash
cd portfolio_site
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # optional; SQLite works without it

python manage.py makemigrations accounts portfolio
python manage.py migrate
python manage.py seed_demo      # loads all the reference content shown in the design
python manage.py createsuperuser
python manage.py runserver
```

Then open:
- Site: http://127.0.0.1:8000/
- Admin (the CMS): http://127.0.0.1:8000/admin/

`seed_demo` populates the database with the content from the reference design so the homepage
looks complete immediately. Re-running it **resets** the content collections (singletons are
updated in place), so only run it again if you want to restore demo data.

## Switching to PostgreSQL
Edit `.env`:

```
DB_ENGINE=postgresql
DB_NAME=portfolio
DB_USER=postgres
DB_PASSWORD=yourpassword
DB_HOST=127.0.0.1
DB_PORT=5432
```

Install the driver (`pip install psycopg2-binary`), then run `migrate` again.

## Email notifications for the contact form
By default contact submissions are saved to the DB and printed to the console. To send real
email notifications, set the SMTP and `CONTACT_NOTIFY_TO` values in `.env`. Sending is
`fail_silently`, so a misconfigured mailer never breaks the form.

## Replacing placeholder assets
- **Profile photo:** upload via admin → Profile → `profile_image` (currently a "GS" monogram).
- **Project screenshots:** upload via admin → Projects → `image`. When no image is present the
  template renders an abstract SVG dashboard mock so cards never look empty.
- **Resume:** upload via admin → Profile → `resume`.

## Notes
- `requirements.txt` keeps PostgreSQL, CKEditor, gunicorn and whitenoise as commented optional
  lines — uncomment what you deploy with.
- For production, compile Tailwind instead of using the Play CDN, set `DEBUG=False`, and serve
  static/media through your web server (or whitenoise).
