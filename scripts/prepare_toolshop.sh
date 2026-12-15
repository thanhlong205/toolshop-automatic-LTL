#!/usr/bin/env bash
# Chỉ tải bản chính thức đã khóa SHA; không sửa mã nguồn ứng dụng được kiểm thử.
set -euo pipefail
cd "$(dirname "$0")/.."
revision=$(cat toolshop/UPSTREAM_REVISION)
if [ ! -d toolshop/.upstream/.git ]; then
  git init toolshop/.upstream
  git -C toolshop/.upstream remote add origin https://github.com/testsmith-io/practice-software-testing.git
fi
git -C toolshop/.upstream fetch --depth=1 origin "$revision"
git -C toolshop/.upstream checkout --detach FETCH_HEAD
