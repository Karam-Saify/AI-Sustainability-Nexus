# EcoWise

## Local setup (Windows / PowerShell)
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# create a local .env from .env.example (and set SECRET_KEY)
# then:
python manage.py migrate
python manage.py runserver
