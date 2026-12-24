# Database

MySQL is the recommended production database. Configuration is read from `.env`;
see the root README for database creation and required settings.

For a quick local setup, Django uses SQLite by default. Apply Django migrations
with `python manage.py migrate`; the portfolio migration creates the schema and
initial factual profile, project, experience, and education entries.
