#!/usr/bin/env bash
set -euo pipefail
php artisan key:generate --force
php artisan jwt:secret --force
php artisan migrate --seed --force
# artisan serve chỉ chuyển một phần biến môi trường cho PHP web server.
# Cache cấu hình từ environment của container trước khi tạo tiến trình con.
php artisan config:cache
exec php artisan serve --host=0.0.0.0 --port=8091
