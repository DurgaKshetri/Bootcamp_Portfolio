# Installation

1. Install Python 3.10 or later. For MySQL, install MySQL 8 and its development headers.
2. Create and activate a virtual environment.
3. Install `pip install -r backend/requirements.txt` for SQLite; use
   `pip install -r backend/requirements-mysql.txt` when using MySQL.
4. Copy `.env.example` to `.env` and configure secrets/database settings.
5. Run `python manage.py migrate`, then `python manage.py createsuperuser`.
6. Start `python manage.py runserver` and visit `http://127.0.0.1:8000/`.

SQLite is enabled by default for local development. To use MySQL, set
`DB_ENGINE=django.db.backends.mysql` and provide `DB_NAME`, `DB_USER`,
`DB_PASSWORD`, `DB_HOST`, and `DB_PORT`.
