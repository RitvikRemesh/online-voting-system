# Student election application

This Django 5.2 project runs a single student election per database. Each student can apply for one position and vote once per eligible position across all scheduled windows. Department and year determine representative eligibility. Other positions are open to all students. Polls include the opening time and exclude the closing time.

## Repository layout

- `apps/` contains the Django applications. Each app owns its models, views, URL routes, migrations, tests and templates.
- `apps/portal/` serves the home page and dashboards. The existing `/temp/` routes, `temp` app label and `temp/` template namespace remain compatible.
- `online_voting/` contains settings, root URL routing and the ASGI and WSGI entry points.
- `static/assets/` contains shared stylesheets, scripts, images and vendor assets.
- `scripts/` contains the development server launcher used by npm.

Run management commands from the repository root. Use dotted package paths for individual test suites, such as `python manage.py test apps.vote`.

## Local setup in PowerShell

The project has been tested with Python 3.12. If you already have a working `.venv`, keep it. Installing another Python version with uv does not require recreating the environment. For a fresh setup, run the following commands from the repository root.

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
$env:DJANGO_DEBUG = "1"
$env:DJANGO_SECRET_KEY = (.venv/Scripts/python -c "import secrets; print(secrets.token_urlsafe(64))")
.venv/Scripts/python manage.py migrate
.venv/Scripts/python manage.py test
```

The election dashboard uses its own Login table. Run this once for a fresh database and enter a strong, unique password at the prompt.

```powershell
.venv/Scripts/python manage.py shell -c "from getpass import getpass; from apps.login.models import Login; from django.contrib.auth.hashers import make_password; from django.contrib.auth.password_validation import validate_password; password=getpass(); validate_password(password); Login.objects.create(username='election-admin', password=make_password(password), type='admin', u_id=0)"
.venv/Scripts/python manage.py runserver
```

### Starting the development server

After setup, run `npm run dev` from the repository root if you have Node.js and npm. This shortcut starts Django with debug enabled using the Python interpreter inside `.venv`. It needs no npm dependencies, virtual environment activation or changes to your Python PATH. Stop it with Ctrl+C. To use a different port, run `npm run dev -- 8001`.

You can also use the Python runserver command above with `DJANGO_DEBUG=1`. Use only one launcher at a time.

Open http://127.0.0.1:8000/ and sign in as **election-admin**. Register students using their phone numbers and individual initial passwords. Supply the following environment variables before starting the server for live integrations.

- `FAST2SMS_KEY` enables student SMS verification. Codes expire after five minutes or five wrong submissions.
- `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` enable the INR 500 candidate fee. Use test credentials for development. Payment must be captured before approval. If a callback fails or capture is delayed, reconcile the order with the provider before retrying. There is no background reconciliation.
- `DJANGO_TIME_ZONE` defaults to Asia/Kolkata. Set `DJANGO_HOSTS` as a comma-separated list. Keep a persistent, private `DJANGO_SECRET_KEY` across workers and restarts or sessions will be invalidated. Disable debug outside local development.

## Database and deployment limits

SQLite is the local default. For MySQL install mysqlclient and set `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, and optionally `MYSQL_HOST` and `MYSQL_PORT`.

Back up legacy data and test migrations on a separate copy first. Replacement initial migrations assume previously migrated unmanaged tables already match the models, including vote.vpost and foreign key columns. Inspect the actual schema before upgrading. Resolve duplicate usernames, applications and votes per student per normalized position before applying constraints. Migrations hash existing plaintext passwords irreversibly. Rotate legacy passwords, especially dates of birth, and any credentials exposed in Git history. Verify historical paid flags and tallies against independent records.

Tests use simulated SMS and payment responses. This project stores voter identities alongside votes and shows live results. It lacks ballot secrecy, independent auditing, login rate limiting across sessions and verified production deployment settings. Keep it for demonstration until these limitations and provider integration testing are addressed.
