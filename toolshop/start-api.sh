#!/usr/bin/env bash
set -euo pipefail
php artisan key:generate --force
php artisan jwt:secret --force
php artisan migrate --seed --force
exec php artisan serve --host=0.0.0.0 --port=8091
