#!/usr/bin/env bash
# Build script for Render deployment
# This script runs during the build phase on Render

set -o errexit  # Exit on error

# Install Python dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Collect static files for production
# This gathers all static files into STATIC_ROOT for WhiteNoise to serve
python manage.py collectstatic --noinput

# Run database migrations
# This ensures the database schema is up to date
python manage.py migrate --noinput

