# Charitha Varshini – Django Portfolio

A responsive, Bootstrap 5 personal portfolio powered by Django and **SQLite only**. All portfolio content is managed through Django Admin, including profile photo, project images, resume, skills, education, internship experience, certifications and social links.

## Technology
- Backend: Python + Django 5.2
- Database: SQLite (`db.sqlite3`) only
- Frontend: HTML5, custom CSS, Bootstrap 5.3, Bootstrap Icons
- Image uploads: Pillow + Django media storage
- Production server: Gunicorn
- Static files: WhiteNoise

## 1. Requirements
Install Python 3.12 (64-bit) and VS Code. During Python installation, select **Add Python to PATH**.

## 2. Run on Windows / VS Code
1. Extract the ZIP.
2. In VS Code choose **File → Open Folder** and select `charitha_django_portfolio`.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:

   ```powershell
   py -3.12 -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal, then activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

6. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Create the SQLite database tables:

   ```powershell
   python manage.py migrate
   ```

8. Create your private admin login:

   ```powershell
   python manage.py createsuperuser
   ```

   Enter your own username, email and password when prompted.

9. Start the development server:

   ```powershell
   python manage.py runserver
   ```

10. Open the portfolio: http://127.0.0.1:8000  
    Open the admin panel: http://127.0.0.1:8000/admin/

## 3. IMPORTANT – Populate the site from Admin
The website is intentionally data-driven. Do not edit the HTML to change your personal details.

1. Log in at `/admin/` using the superuser account.
2. Open **Portfolio → Profile** and add your name, headline, introduction, about text, location, email, phone, education summary, CGPA, graduation year, profile photo and resume.
3. Add **Skills** one by one (Frontend, Backend, Programming, Database, Tools).
4. Add **Education** records.
5. Add **Projects**. Upload a relevant image, enter the description and comma-separated technologies, add demo/GitHub links, and tick Published.
6. Add **Experiences** (internships, roles, project experience).
7. Add **Certifications** and optional certificate images.
8. Add **Social links** such as GitHub and LinkedIn.
9. Contact form messages appear in **Contact messages** in the admin panel.

The home page reads its content from the database. A blank section simply means no record has been added for it yet.

## 4. Update your content later
Visit `/admin/` whenever you want to update your profile, replace images, add a new project, change skills, or view contact messages. Only users with admin credentials can edit the portfolio. Keep your password private.

## 5. Free hosting with SQLite – PythonAnywhere
This guide uses PythonAnywhere because your requirement is SQLite-only and uploaded media plus the SQLite file need persistent storage. Free-account allowances can change; check the current plan limits before deploying. PythonAnywhere's free plan currently lists limited CPU, disk, one web app and a one-month expiry. See https://help.pythonanywhere.com/pages/FreeAccountsFeatures/

### A. Create account and upload project
1. Create a free account at https://www.pythonanywhere.com/
2. Open **Files** and upload this ZIP, then use a Bash console to unzip it; or upload the extracted project files into `/home/YOUR_USERNAME/charitha_django_portfolio`.
3. Open a **Bash console** and run:

   ```bash
   cd ~/charitha_django_portfolio
   python3.12 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```

   If Python 3.12 is not available for your account, select a Python version offered in the Web tab and create the virtual environment with that same version.

### B. Create the web app
1. Open the **Web** tab → **Add a new web app**.
2. Select your free domain, choose **Manual configuration**, and select the same Python version used above.
3. In the Web tab, set **Source code** and **Working directory** to:

   `/home/YOUR_USERNAME/charitha_django_portfolio`

4. Open the **WSGI configuration file** shown in the Web tab. Replace its contents with:

   ```python
   import os
   import sys

   project_home = "/home/YOUR_USERNAME/charitha_django_portfolio"
   if project_home not in sys.path:
       sys.path.insert(0, project_home)

   os.environ["DJANGO_SETTINGS_MODULE"] = "portfolio_project.settings"

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

   Replace `YOUR_USERNAME` with your actual PythonAnywhere username.

5. In the Web tab, set **Virtualenv** to:

   `/home/YOUR_USERNAME/charitha_django_portfolio/.venv`

### C. Set environment variables and production settings
For a safe public deployment, edit `portfolio_project/settings.py` using the hosting values:
- Set `DEBUG = False`.
- Set `SECRET_KEY` to a long, private random value (never publish it).
- Add your exact PythonAnywhere hostname to `ALLOWED_HOSTS`, for example `yourusername.pythonanywhere.com`.
- Keep `DATABASES` configured for SQLite.
- WhiteNoise middleware and compressed static-file storage are already configured in this project.

For a simple beginner deployment, you may keep `DEBUG = True` only while testing locally. Never leave debug mode enabled on the public website.

### D. Configure static and uploaded media files
In the Web tab → **Static files** add:
- URL: `/static/`
- Directory: `/home/YOUR_USERNAME/charitha_django_portfolio/staticfiles`

Add another mapping for uploaded media:
- URL: `/media/`
- Directory: `/home/YOUR_USERNAME/charitha_django_portfolio/media`

Run again after changing static settings:

```bash
cd ~/charitha_django_portfolio
source .venv/bin/activate
python manage.py collectstatic --noinput
python manage.py check --deploy
```

For the media mapping, use the exact `MEDIA_ROOT` folder above. Do not upload private documents; only publish a resume intended for public viewing.

### E. Reload and verify
1. Click **Reload** in the PythonAnywhere Web tab.
2. Open `https://YOUR_USERNAME.pythonanywhere.com`.
3. Open `https://YOUR_USERNAME.pythonanywhere.com/admin/` and sign in.
4. Add your profile photo, project images, resume and remaining portfolio details in Admin.
5. Submit a test contact message and confirm it appears in Admin → Contact messages.

## 6. Important SQLite hosting note
Do not deploy this SQLite application to a free Render web service if you need permanent admin data and uploaded images. Render documents that its free web service filesystem is ephemeral: SQLite files and uploaded media are lost on restarts, redeploys or spin-down. This project deliberately does not switch to PostgreSQL because you requested SQLite only. PythonAnywhere is the suggested route here, but its free plan has resource and expiry limits. Back up `db.sqlite3` and the `media/` folder regularly.

## 7. Backup your content
Before changing or redeploying:
- Copy `db.sqlite3` to a safe private location.
- Copy the entire `media/` folder (profile images, project images, certificates and resume).
- Never commit your database, media uploads, secret key or admin password to a public Git repository.

## 8. Troubleshooting
- `No module named django`: activate `.venv`, then run `pip install -r requirements.txt`.
- Image upload error: install Pillow with `pip install Pillow`.
- CSS missing: run `python manage.py collectstatic --noinput`, check the static-file mapping, then reload.
- Admin login fails: run `python manage.py createsuperuser` or `python manage.py changepassword YOUR_ADMIN_USERNAME`.
- Website says DisallowedHost: add the exact host to `ALLOWED_HOSTS`.
- Changes do not appear: save in Admin, refresh the browser, and clear cache if necessary.

## 9. Theme reference and design
The layout takes inspiration from the education-template category you supplied: an academic hero section, clear about/skills/education/project sections, timeline-style experience, and contact area. It is an original Bootstrap implementation, not a copied ThemeWagon template. ThemeWagon listing: https://themewagon.com/theme-tag/education-template/

## 10. Final security checklist
- [ ] DEBUG is False on the public website.
- [ ] SECRET_KEY is private and unique.
- [ ] ALLOWED_HOSTS contains only your actual host.
- [ ] A strong admin password is set.
- [ ] Do not expose private files or credentials.
- [ ] Back up SQLite database and uploaded media.
