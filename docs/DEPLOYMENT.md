# Deployment

1. Provision MySQL, create a database/user with only required database privileges,
   and configure credentials in the hosting environment (not in source control).
2. Install `backend/requirements.txt`; set `SECRET_KEY`, `DEBUG=False`,
   `ALLOWED_HOSTS`, and MySQL `DB_*` variables.
3. Run `python manage.py migrate` and `python manage.py collectstatic`.
4. Configure a production WSGI/ASGI server to use `config.wsgi:application`
   (ensure `backend/` is on `PYTHONPATH`; the root `manage.py` already does this),
   and route HTTPS traffic through a production web server.
5. Configure durable media storage for uploaded resumes, blog covers and
   certificates. The application does not include or invent a resume PDF.
6. Configure SMTP variables to enable Django email delivery if it is needed.

Production settings enable HTTPS redirects and secure session/CSRF cookies. Ensure
the reverse proxy forwards HTTPS correctly before enabling those settings.
