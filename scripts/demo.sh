#!/usr/bin/env bash
# Chạy demo trên Toolshop Docker riêng; không đổi file .env của người dùng.
set -euo pipefail
demo_root=$(cd "$(dirname "$0")/.." && pwd)
cd "$demo_root"
demo_python="$demo_root/.venv/bin/python"
demo_command=${1:-help}

usage() {
  cat <<'HELP'
Cách dùng: bash scripts/demo.sh <lệnh>
  up      Dựng Toolshop PROD riêng, chờ sẵn sàng và đặt tồn kho 100
  check   Kiểm tra địa chỉ demo, API và sản phẩm còn hàng
  stock   Đặt lại tồn kho Combination Pliers thành 100 trong DB demo
  cart    Demo kiểm tra thành tiền, có cửa sổ trình duyệt
  smoke   Chạy 11 trường hợp quan trọng
  api     Chạy nhóm API
  bdd     Demo mua hàng BDD, có cửa sổ trình duyệt
  all     Chạy toàn bộ 41 trường hợp trên Chromium
  stop    Dừng và gỡ container của riêng môi trường demo

Báo cáo: reports/demo/<lệnh>.html
HELP
}

if [[ "$demo_command" == help || "$demo_command" == --help ]]; then
  usage
  exit 0
fi
case "$demo_command" in
  up|check|stock|cart|smoke|api|bdd|all|stop) ;;
  *) usage; exit 2 ;;
esac

if [[ ! -x "$demo_python" ]]; then
  echo 'Chưa có .venv. Làm theo bước cài đặt trong README trước.' >&2
  exit 1
fi

# Biến môi trường ưu tiên hơn .env: không thể chạy nhầm sang website công cộng.
export BASE_URL=http://localhost:4200
export API_URL=http://localhost:8091
export ROUTE_PREFIX=''
export ADDRESS_STYLE=nested
export TOKEN_STORAGE=localStorage
export TOKEN_KEY=auth-token
export TOOLSHOP_SPRINT=sprint5

find_docker() {
  if command -v docker >/dev/null 2>&1; then
    demo_docker=$(command -v docker)
  elif [[ -x /Applications/Docker.app/Contents/Resources/bin/docker ]]; then
    demo_docker=/Applications/Docker.app/Contents/Resources/bin/docker
  else
    echo 'Chưa có Docker. Cài Docker Desktop rồi mở ứng dụng trước.' >&2
    exit 1
  fi
  # Docker Desktop cần tìm credential helper trong cùng thư mục với docker.
  export PATH="$(dirname "$demo_docker"):$PATH"
  if ! "$demo_docker" info >/dev/null 2>&1; then
    echo 'Docker chưa chạy. Mở Docker Desktop, đợi Engine running rồi thử lại.' >&2
    exit 1
  fi
  "$demo_docker" compose version >/dev/null
}

compose() {
  "$demo_docker" compose -p toolshop-ltl-demo -f toolshop/compose.yml "$@"
}

wait_for_demo() {
  "$demo_python" scripts/wait_for_service.py "$API_URL/status"
  "$demo_python" scripts/wait_for_service.py "$BASE_URL"
}

check_demo() {
  "$demo_python" scripts/check_demo.py
}

stock_demo() {
  compose exec -T api php < scripts/demo_stock.php
}

run_tests() {
  check_demo
  mkdir -p reports/demo
  "$demo_python" -m pytest "$@" --browser chromium \
    --html="reports/demo/$demo_command.html" --self-contained-html \
    --junitxml="reports/demo/$demo_command.xml" --output="test-results/demo/$demo_command"
}

case "$demo_command" in
  up)
    find_docker
    bash scripts/prepare_toolshop.sh
    compose up -d --build
    wait_for_demo
    stock_demo
    check_demo
    echo 'Sẵn sàng. Demo giỏ hàng: bash scripts/demo.sh cart'
    ;;
  check) check_demo ;;
  stock)
    find_docker
    stock_demo
    check_demo
    ;;
  cart)
    run_tests tests/ui/test_product_cart.py -k cart_line_price --headed --slowmo 500
    ;;
  smoke) run_tests -m smoke ;;
  api) run_tests tests/api ;;
  bdd) run_tests tests/bdd --headed --slowmo 300 ;;
  all) run_tests ;;
  stop)
    find_docker
    compose down
    ;;
esac
