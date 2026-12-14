"""Chờ HTTP sẵn sàng bằng deadline; không dùng time.sleep trong test."""

import argparse
import time
import urllib.error
import urllib.request
from threading import Event

parser = argparse.ArgumentParser()
parser.add_argument("url")
parser.add_argument("--timeout", type=int, default=240)
args = parser.parse_args()
deadline = time.monotonic() + args.timeout
while time.monotonic() < deadline:
    try:
        with urllib.request.urlopen(args.url, timeout=5) as response:
            if response.status == 200:
                print(f"Sẵn sàng: {args.url}")
                break
    except (urllib.error.URLError, OSError, TimeoutError):
        pass
    Event().wait(2)
else:
    raise SystemExit(f"Dịch vụ chưa sẵn sàng sau {args.timeout}s: {args.url}")
