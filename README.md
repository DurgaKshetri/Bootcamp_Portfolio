# Durga Bahadur Kshetri — Portfolio

A Django portfolio whose content is edited in the admin panel. The design is black
and white with one accent colour.

## Editing the site

Sign in at `/admin/`. Changes show on the site as soon as they are saved.

| In the admin | What it controls |
|---|---|
| Profile | Name, title, photo, about text, email, phone, location |
| Page sections | Heading, intro, menu name, order and visibility of each section |
| Site settings | Accent colour, default background, button text, contact form text, footer |
| Projects, Experience, Education, Skill groups, Certificates, Blog posts | The entries in each section |
| Resume | The PDF behind the download button |
| Social links | GitHub, LinkedIn and any others |
| Contact messages | Messages sent through the form |

A section with no entries stays hidden, with its menu link, until something is added.

## Requirements

- Python 3.10+
- MySQL 8+ for production (SQLite is the zero-configuration local default)

## Run locally

```bash
cd durga-portfolio
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the portfolio and
`http://127.0.0.1:8000/admin/` to manage content.

The content migrations create the profile, known project, experience and
education records from the supplied brief. No certificates, blog articles, resume
PDF, project statistics, or additional projects are fabricated. Upload a real PDF
resume from the admin when available.

## MySQL

Create a database and a least-privilege database user, then set the following in
`.env`:

```dotenv
DEBUG=False
ALLOWED_HOSTS=your-domain.example
DB_ENGINE=django.db.backends.mysql
DB_NAME=durga_portfolio
DB_USER=durga_portfolio
DB_PASSWORD=your-database-password
DB_HOST=127.0.0.1
DB_PORT=3306
```

Run `python manage.py migrate` after setting the database values. Never commit
`.env` or production credentials.
Install `backend/requirements-mysql.txt` instead of the base requirements when
using MySQL; building `mysqlclient` may require MySQL development headers.

## Static files and deployment

Set `DEBUG=False`, a unique `SECRET_KEY`, and production `ALLOWED_HOSTS`. Configure
HTTPS and secure cookies at the hosting layer, run `python manage.py collectstatic`,
and serve `staticfiles/` via a web server or object storage. Configure `MEDIA_ROOT`
and `MEDIA_URL` storage for uploaded article covers and resume PDFs. See
[`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md).

## Features

- Light and dark backgrounds, with the visitor's choice saved in the browser.
- CSRF-protected, server-validated contact form that stores messages in the admin.
- Blog index and individual article pages.
