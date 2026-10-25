#!/usr/bin/env bash
# Render (and any similar host) runs this on every deploy.
set -o errexit

pip install -r expense_tracker/requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
