"""Đọc cấu hình bên ngoài; test và Page Object không chứa URL môi trường."""

import os
from dataclasses import dataclass
from urllib.parse import urlparse

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    base_url: str
    api_url: str
    route_prefix: str
    address_style: str
    token_storage: str
    token_key: str

    @classmethod
    def from_env(cls):
        load_dotenv(os.getenv("ENV_FILE", ".env"), override=False)
        values = {key: os.getenv(key, "").rstrip("/") for key in ("BASE_URL", "API_URL")}
        for key, value in values.items():
            if urlparse(value).scheme not in ("http", "https") or not urlparse(value).netloc:
                raise ValueError(f"Thiếu/sai {key}. Sao chép .env.example thành .env trước khi chạy.")
        storage = os.getenv("TOKEN_STORAGE", "localStorage")
        style = os.getenv("ADDRESS_STYLE", "nested")
        if storage not in ("localStorage", "sessionStorage") or style not in ("nested", "legacy"):
            raise ValueError("TOKEN_STORAGE hoặc ADDRESS_STYLE không hợp lệ")
        return cls(
            values["BASE_URL"],
            values["API_URL"],
            os.getenv("ROUTE_PREFIX", ""),
            style,
            storage,
            os.getenv("TOKEN_KEY", "auth-token"),
        )

    def web(self, path=""):
        return f"{self.base_url}{self.route_prefix}/{path.lstrip('/')}"

    def api(self, path):
        return f"{self.api_url}/{path.lstrip('/')}"
