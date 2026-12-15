# Toolshop Automation – Đồ án cuối kỳ

[![Kiểm thử Toolshop](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/workflows/ci.yml/badge.svg)](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/workflows/ci.yml)
[![Kiểm tra mã nguồn](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/workflows/quality.yml/badge.svg)](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/workflows/quality.yml)

Đồ án cuối kỳ Chuyên đề Kiểm thử tự động: **Playwright + Pytest (Python), Page Object Model, API, BDD và GitHub Actions**.
Bộ test có **42 trường hợp**: 29 UI (gồm 2 route/mock), 11 API, 2 lượt Scenario Outline BDD.

Bản báo cáo chính dạng Word: [BAO_CAO_DO_AN_TOOLSHOP.docx](docs/BAO_CAO_DO_AN_TOOLSHOP.docx). File tổng hợp mục tiêu, thiết kế, toàn bộ bảng testcase, kết quả CI, chín lỗi kèm ảnh, hướng dẫn chạy và phân công thành viên theo trạng thái hiện tại.

Hướng dẫn tự thực hành: [Demo và giải thích code theo từng file/dòng](docs/THUC_HANH_DEMO_VA_VAN_DAP.md), gồm cách chạy Docker riêng và trả lời test kiểm tra gì, vì sao dùng locator, PASS/FAIL dựa vào đâu.

## Thành viên và phân công

| Thành viên | MSSV | Lớp | GitHub | Công việc |
|---|---|---|---|---|
| Lý Thành Long | 23IT145 | — | [thanhlong205](https://github.com/thanhlong205) | POM, fixture, UI, API, BDD, CI và tài liệu hiện có, có AI hỗ trợ |
| Le Van Cam | 23IT156 | 23SE3 | [CamLeVan](https://github.com/CamLeVan) | Phần API/BDD do [Duong22222](https://github.com/Duong22222) thực hiện thay |

Nhóm đã có thông tin hai thành viên theo yêu cầu 2–3 sinh viên. Xem [quy trình nhóm](docs/QUY_TRINH_NHOM.md).

## Cài đặt

Yêu cầu Python 3.11+. Docker chỉ cần khi tự dựng Toolshop hoặc chạy CI.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
playwright install chromium firefox webkit
cp .env.example .env
```

Trên Windows PowerShell, chạy từ thư mục gốc của repo:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Get-Location) '.venv/playwright-browsers'
.\.venv\Scripts\python.exe -m playwright install chromium firefox webkit
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Nếu mở phiên PowerShell mới, đặt lại `PLAYWRIGHT_BROWSERS_PATH` trước khi chạy test. Trên Linux, cài cả thư viện hệ thống bằng `playwright install --with-deps chromium firefox webkit`. Khi chạy demo Docker, cài và mở Docker Desktop trước. Mỗi máy tự tạo `.venv`, `.env` và dữ liệu Docker bằng các lệnh cài đặt và khởi tạo.

Khi dựng Docker trực tiếp từ bản checkout Windows, lưu `toolshop/start-api.sh` với xuống dòng LF để Bash trong container đọc được. Đặt `$env:PYTHONUTF8 = '1'` trước khi chạy các script Python của demo để in được tiếng Việt trong PowerShell.

`BASE_URL` và `API_URL` bắt buộc. Có thể đặt biến môi trường hoặc file `.env`; biến môi trường đã có sẽ được ưu tiên. Không commit `.env`, mật khẩu, token hoặc file đăng nhập.

## Chạy trên PROD công khai

```bash
pytest --browser chromium
pytest -m smoke --browser chromium
pytest tests/ui --browser chromium --headed
pytest tests/api --browser chromium
pytest tests/bdd --browser chromium
pytest -m mocking --browser chromium
pytest -n 2 --browser chromium
pytest --browser chromium --browser firefox --browser webkit
pytest --browser chromium --html=reports/prod.html --self-contained-html \
  --junitxml=reports/prod.xml --output=test-results/prod
```

Tất cả test độc lập; fixture tạo tài khoản riêng bằng API. Không dùng tài khoản chung của lớp. Mật khẩu ngẫu nhiên mạnh và email ngẫu nhiên được tạo tự động. Các test thay đổi giỏ/liên hệ/đơn hàng chỉ dùng dữ liệu do bộ test tạo.

Test tìm kiếm đọc `data/search_cases.json`. Test sắp xếp, hồ sơ và số lượng cũng dùng `parametrize`. Không assert số lượng sản phẩm hoặc ID cố định giữa các môi trường.

Trong phần việc do Duong22222 phụ trách, lệnh `python -m pytest tests/api tests/bdd --browser chromium` chạy trên Windows với Python 3.11.1 và Toolshop PROD công khai. Kết quả **13/13 đạt** (11 API, gồm test chi tiết sản phẩm, và 2 BDD). Lệnh `python -m pytest --collect-only --browser chromium` thu thập đủ 42 lượt trong toàn bộ bộ test.

## Chạy nguyên bộ test trên BUGGY

```bash
ENV_FILE=.env.buggy.example pytest --browser chromium -n 2 \
  --html=reports/buggy.html --self-contained-html \
  --junitxml=reports/buggy.xml --output=test-results/buggy
```

PowerShell: đặt `$env:ENV_FILE='.env.buggy.example'` rồi chạy pytest; xóa biến bằng `Remove-Item Env:ENV_FILE` khi trở lại PROD. Nếu terminal đã có `BASE_URL`/`API_URL`, phải đổi hoặc xóa các biến này vì chúng ưu tiên hơn file env.

BUGGY dùng `ROUTE_PREFIX=/#`, `ADDRESS_STYLE=legacy`, `TOKEN_STORAGE=sessionStorage`. Cấu hình và fixture xử lý khác biệt địa chỉ/token; test và assertion giữ nguyên. Không có test gọi `/carts` trực tiếp nên không phụ thuộc endpoint mà BUGGY chưa hỗ trợ.

Test đỏ trên BUGGY là đầu vào điều tra. Chỉ tính lỗi khi cùng test xanh trên PROD, xác định được hành vi sai và có ảnh/trace. Xem [báo cáo lỗi](docs/BUG_REPORT.md) và [kết quả kiểm chứng](docs/KET_QUA_KIEM_THU.md).

## Cấu trúc

```text
.github/workflows/   ci.yml, quality.yml
pages/              BasePage, CatalogPage, ProductPage, CartPage, LoginPage...
tests/ui/           giao diện và route/mock
tests/api/          REST APIRequestContext
tests/bdd/          features/ và step_defs/
data/               dữ liệu JSON
docs/               báo cáo lỗi, ảnh chứng cứ, ôn vấn đáp
toolshop/           Docker và SHA mã nguồn Toolshop chính thức
scripts/            tải Toolshop, chờ dịch vụ sẵn sàng
config.py           đọc BASE_URL, API_URL và khác biệt môi trường
conftest.py         fixture, đăng nhập một lần, storage_state, screenshot
pytest.ini          marker và cấu hình trace/screenshot
```

POM chỉ chứa locator/thao tác, assertion nằm ở test/Then. Locator ưu tiên `data-test` rồi role/label/CSS. `playwright.selectors.set_test_id_attribute('data-test')` được gọi trong fixture autouse session; không đặt tùy chọn này trong pytest.ini.

## CI/CD và Docker

Workflow chạy khi push main, pull request hoặc workflow_dispatch. Ba job PROD dùng Chromium/Firefox/WebKit trên ubuntu-latest, `fail-fast: false`. Job BUGGY dùng cùng code test, `continue-on-error: true`.

Runner dựng **Toolshop chính thức trong Docker**, tránh Cloudflare của site công khai. PROD dùng thư mục sprint5; BUGGY dùng sprint5-with-bugs của cùng revision trong `toolshop/UPSTREAM_REVISION`. Mã nguồn ứng dụng tải vào thư mục được gitignore, không chép bộ test của nhóm khác. Toolshop giữ nguyên chức năng; chỉ cung cấp DB và cấu hình runtime.

API chạy qua Nginx/PHP-FPM để hỗ trợ phương thức HTTP QUERY của Toolshop mới. UI bật cấu hình production để có footer giống site công khai nhưng trỏ API local và không bật Google Analytics. Email được đưa vào queue database; bộ test không kiểm tra việc gửi email ra ngoài.

### Demo trên máy trước khi thi

Trên macOS/Linux, mở Docker Desktop trước, sau đó chạy:

```bash
bash scripts/demo.sh up
bash scripts/demo.sh api
bash scripts/demo.sh bdd
bash scripts/demo.sh cart
bash scripts/demo.sh smoke
```

Lệnh `up` dựng PROD tại `http://localhost:4200`, API `http://localhost:8091`, rồi đặt tồn kho Combination Pliers thành 100 trong DB riêng. Việc này tránh phụ thuộc tình trạng hết hàng trên website công cộng. Không mock hoặc sửa assertion của test giỏ hàng. Script luôn đặt cấu hình local cho tiến trình con, không đổi file `.env` của bạn.

Môi trường demo được dựng bằng Docker Compose trên Windows. Kết quả chạy với Chromium là **11/11 API** và **2/2 BDD** đạt. Báo cáo HTML nằm trong `reports/demo/api.html` và `reports/demo/bdd.html` trên máy chạy.

Các lệnh khác: `check` kiểm tra trước demo, `stock` chuẩn bị lại kho, `all` chạy toàn bộ 42 trường hợp Chromium, `stop` dừng container demo. Dùng `bash scripts/demo.sh <lệnh>`. HTML nằm ở `reports/demo/<lệnh>.html`; ảnh/trace khi lỗi nằm ở `test-results/demo/<lệnh>/`. Lần dựng đầu cần mạng để tải mã nguồn, image và thư viện; nên chuẩn bị trước buổi thi. Project Docker riêng có tên `toolshop-ltl-demo`.

### Các lệnh Docker dùng trong CI

```bash
bash scripts/prepare_toolshop.sh
docker compose -f toolshop/compose.yml up -d --build
BASE_URL=http://localhost:4200 API_URL=http://localhost:8091 pytest --browser chromium
docker compose -f toolshop/compose.yml down -v
```

Với BUGGY Docker: đặt `TOOLSHOP_SPRINT=sprint5-with-bugs` trước lệnh compose và dùng env BUGGY với URL localhost. Mỗi môi trường cần DB mới; chạy `down -v` trước khi đổi phiên bản. Không chạy lệnh migrate/seed trên website công khai.

CI dùng `-n 2` để giới hạn CPU/RAM và request đồng thời, `--reruns 1` để kiểm tra lại lỗi mạng thoáng qua. Mỗi worker có tài khoản và đăng nhập session riêng. Không tăng rerun để che lỗi ổn định.

HTML dùng `--self-contained-html`; JUnit, log Docker, trace lỗi và screenshot được upload bằng `if: always()`. Tên artifact riêng cho từng môi trường/trình duyệt, giữ 7 ngày. Huy hiệu xanh không có nghĩa BUGGY không lỗi vì job này cho phép thất bại; cần mở artifact BUGGY.

Tải artifact từ Actions → lượt chạy → Artifacts. Mở file HTML trực tiếp, hoặc:

```bash
playwright show-trace test-results/duong-dan-test-loi/trace.zip
```

Ảnh CI và Trace Viewer thực tế nằm trong [kết quả kiểm chứng](docs/KET_QUA_KIEM_THU.md). Lỗi hạ tầng, Cloudflare hoặc site sập cần đối chiếu log/trace, không tự tính thành lỗi nghiệp vụ.

## Bảng test case

Mỗi dòng dưới đây là một kịch bản; các giá trị ở cột input là các lượt parametrize/Examples. Mục tiêu, tiền điều kiện và mong đợi được ghi thêm trong docstring của từng test.

| ID | Chức năng / mô tả | Các bước thực hiện | Input | Kết quả mong đợi |
|---|---|---|---|---|
| UI01 | Danh sách | Mở trang chủ; đọc tên và giá | — | Có sản phẩm, giá có ký hiệu tiền |
| UI02 | Tìm kiếm từ JSON | Nhập từ; tìm; đọc mọi tên | pliers, hammer, wrench | Có kết quả; mọi tên chứa từ khóa |
| UI03 | Tìm không có kết quả | Tìm từ không tồn tại | ltlzzznoproduct987654321 | Hiện từ đã tìm và danh sách rỗng |
| UI04 | Sắp xếp | Chọn từng kiểu; đọc tên/giá | Giá/tên tăng/giảm, 4 lượt | Đúng thứ tự đã chọn |
| UI05 | Lọc danh mục | Chọn Pliers; đối chiếu category từng sản phẩm qua API | Pliers | Mọi sản phẩm thuộc danh mục Pliers |
| UI06 | Slider giá | Kéo nút max; đọc max thực và giá | Khoảng 30 | Mọi giá không vượt max đã chọn |
| UI07 | Tab mới | Bấm GitHub ở footer | — | Mở GitHub trong tab khác; giữ tab Toolshop |
| UI08 | Chi tiết | Tìm và mở Combination Pliers | — | Đúng tên, giá, mô tả, số lượng ban đầu 1 |
| UI09 | Tăng số lượng | Mở sản phẩm; bấm cộng | 1 | Thành 2 |
| UI10 | Giảm số lượng | Điền 3; bấm trừ | 3 | Còn 2 |
| UI11 | Thêm giỏ | Điền lượng; thêm; mở giỏ | 1, 3 | Đúng tên, lượng và badge |
| UI12 | Thành tiền | Thêm 3 sản phẩm; đọc dòng giỏ | 3 | Thành tiền = đơn giá × 3 |
| UI13 | Xóa giỏ | Thêm 1; mở giỏ; xóa | 1 | Không còn dòng sản phẩm |
| UI14 | Đăng nhập đúng | Tái dùng phiên; mở account | Tài khoản fixture | Trang account và tên người dùng hiển thị |
| UI15 | Đăng nhập rỗng | Mở login; submit trống | Email/password rỗng | Hiện lỗi bắt buộc |
| UI16 | Đăng nhập sai | Điền email không tồn tại; submit | Email riêng không tồn tại | Báo lỗi; chưa đăng nhập |
| UI17 | Hồ sơ | Mở profile; so sánh dữ liệu đăng ký | first_name, last_name, city | Đúng tên, họ, thành phố |
| UI18 | Contact rỗng | Mở Contact; submit | Trống | Báo lỗi tên và nội dung |
| UI19 | Upload Contact | Điền form; đính kèm; gửi | File TXT 0 byte, email riêng | Gửi thành công |
| UI20 | Route chặn ảnh | Đặt route; mở trang chủ | Request image | Ảnh bị chặn; tên sản phẩm còn dùng được |
| UI21 | Route danh sách rỗng | Mock products; mở trang | JSON data=[] | Không có card; bộ lọc vẫn hiện |
| API01 | GET status | Gọi status; kiểm tra JSON | — | 200; version chuỗi |
| API02 | Schema products | GET products; kiểm tra từng sản phẩm | — | data list; total int; id/name/price đúng kiểu |
| API03 | Search API | GET products/search | pliers, hammer | Mọi tên chứa từ khóa |
| API04 | Sort API | GET products với sort | price,asc | Giá tăng dần |
| API05 | POST login | Đăng ký tài khoản riêng; login | Email/password fixture | Có access_token và Bearer |
| API06 | Login sai | POST login email không tồn tại | Thông tin sai | 401; không token |
| API07 | Không có token | GET users/me trong context mới | — | 401 |
| API08 | Có token | GET users/me với Bearer | Token session | Đúng email, first_name, last_name |
| API09 | Đăng ký rỗng | POST users/register | {} | 422 và lỗi email/password |
| API10 | Chi tiết sản phẩm | GET `/products`; lấy ID từ danh sách; GET `/products/{id}` | ID sản phẩm đầu tiên trong kết quả | 200; tên và giá khớp với danh sách |
| BDD01 | Mua hàng | Given phiên riêng → tìm → thêm → kiểm giỏ → COD | Combination Pliers; lượng 1, 2 | Thanh toán thành công |

Các test đọc dữ liệu hiện có theo hành vi. Với luồng mua hàng, Combination Pliers là dữ liệu nghiệp vụ chung của hai bản, không phải ID cố định. Nếu dữ liệu site công khai thay đổi hoặc hết hàng, lưu log để phân loại và cập nhật dữ liệu đầu vào phù hợp.

## Git và ôn thi

Lịch sử PR và CI xem tại [Pull requests](https://github.com/thanhlong205/toolshop-automatic-LTL/pulls?q=is%3Apr+is%3Amerged) và [Actions](https://github.com/thanhlong205/toolshop-automatic-LTL/actions). Main được cấu hình bảo vệ, thay đổi qua PR. Xem [ôn vấn đáp và demo 10 phút](docs/ON_TAP_VAN_DAP.md).

## AI hỗ trợ

Codex/ChatGPT hỗ trợ thiết kế POM/fixture, viết và sửa test UI/API/BDD, cấu hình Docker/GitHub Actions, phân tích trace, soạn báo cáo và tài liệu. Kết quả chạy, ảnh và lỗi được thu từ hệ thống thật; không tạo số liệu hoặc bằng chứng giả. Mã được commit dưới tài khoản được người dùng cho phép. Sinh viên phải đọc hiểu và giải thích được từng phần đứng tên khi vấn đáp.

## Tham khảo

- [Playwright Python](https://playwright.dev/python/), [Pytest](https://docs.pytest.org/), [pytest-bdd](https://pytest-bdd.readthedocs.io/).
- [GitHub Actions](https://docs.github.com/en/actions).
- [Toolshop chính thức và giấy phép](https://github.com/testsmith-io/practice-software-testing), [Swagger API](https://api.practicesoftwaretesting.com/api/documentation).
