"""Kiểm tra dữ liệu demo trước khi mở trình duyệt; chỉ đọc API localhost."""

import json
import sys
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config import Settings  # noqa: E402


def main():
    settings = Settings.from_env()
    if settings.base_url != "http://localhost:4200" or settings.api_url != "http://localhost:8091":
        raise SystemExit("Dùng bash scripts/demo.sh check để chọn đúng môi trường Docker demo.")

    def get_json(path):
        with urlopen(settings.api(path), timeout=10) as response:
            return json.load(response)

    try:
        with urlopen(settings.web(), timeout=10) as response:
            if response.status != 200:
                raise ValueError("Trang chủ demo chưa sẵn sàng.")
        status = get_json("status")
        products = get_json("products/search?" + urlencode({"q": "Combination Pliers"}))["data"]
        selected = next((p for p in products if p["name"] == "Combination Pliers"), None)
        if selected is None:
            raise ValueError("DB demo chưa có Combination Pliers.")
        product = get_json(f"products/{selected['id']}")
        if not product.get("in_stock"):
            raise ValueError("Sản phẩm đã hết hàng. Chạy bash scripts/demo.sh stock.")
    except (URLError, OSError, ValueError, KeyError) as error:
        raise SystemExit(f"Chưa thể demo: {error}\nKhởi động bằng: bash scripts/demo.sh up") from error

    print(f"Website demo: {settings.base_url}")
    print(f"API demo: {settings.api_url} | phiên bản: {status.get('version', 'không rõ')}")
    print(f"Sản phẩm: {product['name']} | giá: {product['price']} | còn hàng: {product['in_stock']}")
    print("Dữ liệu kho thuộc Docker riêng trên máy, không phải dữ liệu mock.")


if __name__ == "__main__":
    main()
