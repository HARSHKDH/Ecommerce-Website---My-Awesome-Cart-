#!/bin/sh
set -eu
python manage.py migrate --noinput
python manage.py seed_catalog
python manage.py collectstatic --noinput
exec gunicorn Ecommerce.wsgi:application --bind "0.0.0.0:${PORT:-8000}"
