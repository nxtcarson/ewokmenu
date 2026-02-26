# Boss Quest: Operation Yub Nub — Endor Ewok Academy

Secure Django portal for the Endor Ewok Academy. Public landing page; Secret Lunch Menu locked behind login so the Empire stays out.

## Grading credentials

- **Username:** `Wicket`
- **Password:** `YubNub2026!`

Create this user before testing: `python manage.py createsuperuser` and enter the above.

## Run locally

1. **Phase 1 — Shield up**
   - Windows: `python -m venv venv` then `.\venv\Scripts\activate`
   - Mac: `python3 -m venv venv` then `source venv/bin/activate`
   - Install: `pip install -r requirements.txt`

2. **Migrations and superuser**
   - `python manage.py migrate`
   - `python manage.py createsuperuser` (use Wicket / YubNub2026! for grading)

3. **Launch**
   - `python manage.py runserver`
   - Open http://127.0.0.1:8000/

## What’s inside

- **Landing (public):** Endor Ewok Academy homepage + “Cafeteria Login” link.
- **Login:** Django auth; redirects to Secret Menu on success.
- **Secret Menu:** Protected with `@login_required`; 3+ Ewok-themed dishes and images.

AI-generated assets in `cafeteria/static/cafeteria/`: academy image (landing), Ewok lunch image (secret menu).

## Submission checklist

1. Push to a **public** GitHub repo.
2. Ensure `.gitignore` excludes `venv/` and `db.sqlite3`.
3. Add **mjsekol** as a Collaborator.
4. Submit to Google Classroom: repo URL + screenshots (Landing, Secret Menu, `views.py` with `@login_required`).

Yub nub.
