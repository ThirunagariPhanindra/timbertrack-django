# TimberTrack — Django Inventory Management System

A beginner-friendly Django project for managing timber products and stock.

## Features
- Admin login (Django's built-in authentication)
- Add, view, edit and delete timber products
- Search products by name or wood type
- Track available stock and unit price
- SQLite database for local development

## Setup (Windows)
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Create and activate a virtual environment:
   ```powershell
   py -m venv venv
   .\venv\Scripts\activate
   ```
4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
5. Create the database tables:
   ```powershell
   py manage.py migrate
   ```
6. Create an admin account:
   ```powershell
   py manage.py createsuperuser
   ```
7. Start the server:
   ```powershell
   py manage.py runserver
   ```
8. Open http://127.0.0.1:8000/ for the inventory and
   http://127.0.0.1:8000/admin/ for Django Admin.

## Project structure
- `timbertrack/` — Django project settings and URL configuration
- `inventory/` — product model, views, forms and URLs
- `inventory/templates/` — HTML templates

## Notes
This is a local development starter project. Before production use, configure
secure settings, HTTPS, environment variables, backups, and production hosting.
Do not commit passwords, secret keys, or the local database to a public repository.
