#!/usr/bin/env bash
set -euo pipefail
php artisan key:generate --force
php artisan jwt:secret --force
php artisan migrate --seed --force
# Cố định cấu hình runtime từ environment của container.
php artisan config:cache
chown -R www-data:www-data storage bootstrap/cache
exec php-fpm -F
