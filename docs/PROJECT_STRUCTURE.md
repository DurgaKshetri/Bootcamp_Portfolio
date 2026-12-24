# Project structure

- `backend/config/` — Django settings, root URLs and ASGI/WSGI entry points.
- `backend/portfolio/` — portfolio data models, admin, form handling and views.
- `backend/portfolio/migrations/` — schema creation and factual initial records.
- `frontend/templates/` — shared layout, single-page portfolio and blog templates.
- `frontend/templates/portfolio/sections/` — one template per page section.
- `frontend/static/` — responsive CSS, theme switch, navigation and contact form scripts.
- `database/` — database configuration notes and migration entry point.
- `docs/` — installation, structure, and deployment instructions.

The portfolio content sections use anchors on one responsive home page, in the
order set in the admin. Blog entries have separate index/detail routes.
