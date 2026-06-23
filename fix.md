# Báo cáo công việc thực tập QA/QC

## Website thực hành
- Website được chọn: NatureTravel
- Lý do chọn: dự án đã có sẵn frontend/backend và các tính năng chính như đăng nhập, đăng ký, quản lý hồ sơ, danh sách tour và chi tiết tour.
- Mục tiêu kiểm thử: xác thực các dòng chảy người dùng chính, bao gồm đăng nhập/đăng ký, cập nhật profile, tìm kiếm và lọc tour.
- Outcomes:
  - Test Plan
  - Test Cases
  - Báo cáo kiểm thử
  - Bộ script tự động hóa Robot Framework cho các chức năng chính

## Cách thực hiện Test Plan và Test Cases
- Xây dựng Test Plan dựa trên yêu cầu chức năng của dự án:
  1. Xác định phạm vi kiểm thử: các trang `login`, `register`, `profile`, `tour list`, `tour detail`.
  2. Liệt kê mục tiêu kiểm thử: kiểm tra đăng nhập thành công, đăng ký mới, cập nhật profile, lọc tour và điều hướng chi tiết tour.
  3. Xác định loại kiểm thử: chức năng, Regression, Smoke.
  4. Xác định môi trường: `http://127.0.0.1:3001`, trình duyệt Selenium, Robot Framework.
  5. Ghi rõ dữ liệu thử nghiệm chính: email, mật khẩu, tên hiển thị, địa điểm lọc, khoảng giá, rating.
- Thiết kế Test Cases cụ thể:
  - Mỗi test case bao gồm mục tiêu, điều kiện đầu vào, bước thực hiện, kết quả mong đợi.
  - Dùng page object Robot Framework hiện có để tái sử dụng keyword cho các bước mở trang và thao tác UI.
  - Viết test case tiêu cực và tích cực, ví dụ:
    * `Login thành công`: mở trang login, nhập email/mật khẩu đúng, click login, chờ `navbar` hiển thị.
    * `Login sai mật khẩu`: mở trang login, nhập email đúng nhưng mật khẩu sai, verify toast lỗi.
    * `Register user mới`: mở trang đăng ký, nhập đầy đủ thông tin, check terms, submit, verify navbar.
    * `Apply filters tour`: mở trang tour list, chọn location/price/rating, click apply, verify grid cập nhật.
    * `Profile update`: đăng nhập, mở trang profile, thay đổi tên, verify tên hiển thị mới.
- Ghi lại Test Plan dưới dạng bảng hoặc checklist trong tài liệu:
  - Tên test case
  - Mô tả
  - Steps
  - Dữ liệu đầu vào
  - Kết quả mong đợi
  - Trạng thái

## Ví dụ một số Test Case chi tiết
| Test Case | Mô tả | Bước thực hiện | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|
| Login thành công | Xác nhận người dùng đăng nhập được | 1. Mở `/login` 2. Nhập email 3. Nhập password 4. Click login | email: Kcao360@gmail.com, password: caokien | Điều hướng tới `/profile`, hiển thị `navbar` |
| Login sai mật khẩu | Xác nhận thông báo lỗi khi password không đúng | 1. Mở `/login` 2. Nhập email đúng 3. Nhập password sai 4. Click login | email: Kcao360@gmail.com, password: wrongpass | Hiển thị toast lỗi `Email hoặc mật khẩu không chính xác.` |
| Register user mới | Xác nhận đăng ký người dùng mới thành công | 1. Mở `/register` 2. Nhập đầy đủ thông tin 3. Click accept terms 4. Submit | email: user1234@example.com | Điều hướng tới trang chính, hiển thị `navbar` |
| Apply filter tour | Xác nhận bộ lọc tour hoạt động | 1. Mở `/tour-list` 2. Chọn location 3. Chọn price/rating 4. Click apply | location: Quảng Ninh, price: 2500000, rating: 4.6 | Danh sách tour cập nhật, hiển thị `tours-grid-container` |
| Update profile | Xác nhận cập nhật thông tin profile | 1. Login 2. Mở `/profile` 3. Thay đổi tên 4. Save | new name: Test User 999 | `profile-name` hiển thị tên mới |

## Ghi chú thực hiện
- Ưu tiên viết Test Plan trước, sau đó chuyển từng Test Case sang Robot Framework.
- Với mỗi test case, kiểm tra lại selector trong HTML/JS, đặt wait phù hợp để tránh lỗi do load chậm.
- Sử dụng `tests/resources/page_objects/*.resource` để tổ chức POM và giảm trùng lặp.

## Tuần 1 — Khảo sát dự án (Đã hoàn thành)

- Mục tiêu:
  - Nắm cấu trúc dự án, xác định các trang chức năng và selectors quan trọng cho kiểm thử.
- Các bước thực hiện:
  1. Đọc cấu trúc thư mục `d:/nature-travel` và liệt kê các file liên quan: `tests/suites/*`, `tests/resources/page_objects/*`, `frontend/pages/*`.
  2. Chạy thủ công một vài trang (nếu môi trường sẵn có) để kiểm tra luồng đăng nhập/đăng ký/tour.
  3. Ghi lại danh sách selectors và các điểm cần chờ (wait) trong `Test Plan` sơ khởi.
- Deliverables:
  - Bảng selector và luồng (embedded trong `fix.md`).
  - Danh sách Test Cases sơ khởi.
- Tiêu chí hoàn thành:
  - Có file `fix.md` chứa phân tích, POM hiện có đã được rà soát.

## Tuần 2 — Xây dựng Test Plan & Thiết kế Test Cases (Đang tiến hành)

- Mục tiêu:
  - Hoàn thiện Test Plan; thiết kế test cases chi tiết (positive & negative) cho các chức năng chính.
- Các bước thực hiện:
  1. Soạn Test Plan gồm: phạm vi, mục tiêu, môi trường, dữ liệu test, rủi ro, tiêu chí kết thúc.
  2. Viết Test Cases chi tiết theo template: `ID`, `Tiêu đề`, `Mô tả`, `Tiền điều kiện`, `Bước thực hiện`, `Dữ liệu`, `Kết quả mong đợi`, `Ghi chú`.
  3. Lưu Test Cases dưới dạng bảng Excel/Google Sheets và đồng bộ nội dung vào `fix.md`.
- Deliverables:
  - `Test_Plan_NatureTravel.docx` (hoặc Google Doc).
  - `Test_Cases_NatureTravel.xlsx` (sheet: Login, Register, Profile, Tours).
- Tiêu chí hoàn thành:
  - Toàn bộ test case chính (ít nhất 20 case) được lập và review với mentor/đội.

## Tuần 3 — Manual Testing & Báo cáo lỗi

- Mục tiêu:
  - Thực thi các Test Cases thủ công, báo cáo và theo dõi lỗi.
- Các bước thực hiện:
  1. Chuẩn bị môi trường local: đảm bảo `http://127.0.0.1:3001` chạy (hoặc môi trường staging).
  2. Thực hiện test theo từng test case, ghi nhận kết quả (Pass/Fail) và lưu evidence (ảnh chụp màn hình).
  3. Tạo báo cáo lỗi (bug report) bao gồm: Mô tả, bước tái tạo, ảnh chụp, severity, assignee.
  4. Theo dõi trạng thái lỗi và thực hiện Regression test cho bản vá.
- Deliverables:
  - `Manual_Test_Results.xlsx` (kết quả từng case + link evidence).
  - Các issue/ticket (ví dụ: GitHub/GitLab/Excel) cho bug được phát hiện.
- Tiêu chí hoàn thành:
  - Hoàn thành ít nhất 80% các Test Cases thủ công; mọi bug nghiêm trọng (P0/P1) được report.

## Tuần 4 — Học Python & Robot Framework; Viết Automation đầu tiên

- Mục tiêu:
  - Viết và chạy thành công các script Robot Framework cho các test case ưu tiên (Smoke).
- Các bước thực hiện:
  1. Thiết lập môi trường: `python`, `pip install robotframework seleniumlibrary`, chuẩn hoá `requirements.txt`.
  2. Chọn 5–7 test case quan trọng (login, register sanity, profile load, tour list load, apply filters) để tự động hoá.
  3. Viết Page Objects trong `tests/resources/page_objects/*.resource` và test suites trong `tests/suites/*.robot`.
  4. Chạy local và sửa các waits/selectors cho ổn định.
- Deliverables:
  - `requirements.txt` (nếu thiếu).
  - Robot suites: `tests/suites/LoginTests.robot`, `RegisterTests.robot`, `TourListTests.robot` (updated).
  - Page objects: `tests/resources/page_objects/*` với keywords reusable.
- Tiêu chí hoàn thành:
  - Các test script smoke chạy ổn định (>= 80% pass) trên môi trường local.

## Tuần 5 — Mở rộng Automation & Áp dụng POM

- Mục tiêu:
  - Hoàn chỉnh POM, mở rộng số lượng test cases tự động hoá lên 50–70% các case đã viết.
- Các bước thực hiện:
  1. Refactor các page object để loại bỏ duplicate và thêm helper keywords chung (`common_keywords.resource`).
  2. Viết thêm test suites cho profile update, tour detail booking flow, và data-driven filter tests.
  3. Thêm CI-local notes (cách chạy robot) vào `README.md` dự án.
- Deliverables:
  - Mở rộng `tests/suites/*.robot` (thêm test suites và data-driven templates).
  - Cập nhật `README.md` với hướng dẫn chạy Robot Framework.
- Tiêu chí hoàn thành:
  - Ít nhất 50% Test Cases được tự động hoá và chạy qua local môi trường.

## Tuần 6 — Chạy toàn bộ, tổng hợp kết quả và hoàn thiện báo cáo

- Mục tiêu:
  - Chạy toàn bộ test suites, tổng hợp kết quả, hoàn thiện Test Report và báo cáo thực tập.
- Các bước thực hiện:
  1. Chạy toàn bộ suites: `robot --outputdir results tests/suites` và thu thập `output.xml`, `report.html`, `log.html`.
  2. Tổng hợp kết quả vào `Test_Report.docx` hoặc Google Doc: pass rate, các bug nổi bật, lesson learned.
  3. Hoàn thiện báo cáo thực tập: tóm tắt công việc từng tuần, kết quả và đề xuất cải thiện quy trình.
- Deliverables:
  - `results/` chứa `output.xml`, `report.html`, `log.html`.
  - `Test_Report_NatureTravel.docx`.
  - Báo cáo thực tập hoàn chỉnh (nộp cho mentor).
- Tiêu chí hoàn thành:
  - Test Report nêu rõ trạng thái quality, list bug và các script tự động hoá sẵn sàng để bảo trì.

## 1.1 Phân tích chi tiết công việc

### 1.1.1 Tìm hiểu cấu trúc dự án và môi trường làm việc
- Thời gian: 4 ngày
- Nội dung:
  - Đọc cấu trúc dự án `d:/nature-travel` và xác định các thành phần frontend/backend.
  - Kiểm tra các tập tin Robot Framework trong `tests/suites/` và page object trong `tests/resources/page_objects/`.
  - Xác định điểm vào của ứng dụng web là `http://127.0.0.1:3001` và các trang chức năng: login, register, profile, tour list, tour detail.
  - Tìm hiểu cách mã frontend sử dụng template HTML và JavaScript để xử lý form đăng nhập/đăng ký và bộ lọc tour.
- Kết quả thực hiện:
  - Nắm được cấu trúc dữ liệu kiểm thử của dự án, bao gồm các page object và cách tổ chức POM trong Robot Framework.
  - Hiểu được môi trường chạy tự động: Robot Framework + SeleniumLibrary, file ngữ cảnh `common_keywords.resource`, các resource page object riêng cho login/register/profile/tour list.
  - Xác định được các thành phần UI cần kiểm thử: `id=email-input`, `id=password-input`, `id=btn-login`, `id=register-form`, `id=terms-checkbox`, `id=tours-grid-container`, `id=btn-apply-filters`.
- Khó khăn gặp phải:
  - Dự án có nhiều thành phần frontend tách biệt, cần đọc cả HTML và JS để xác định đúng selector và luồng hành vi.
  - Một số trang load dữ liệu và điều khiển bằng JavaScript, nên phải thêm wait hợp lý trong test để tránh lỗi do trang chưa render kịp.
  - Cần phân biệt giữa các trang `login`, `register`, `profile`, `tour list` và `tour detail` để không dùng nhầm đường dẫn trong test.

### 1.1.2 Thiết kế giao diện trang đăng nhập
- Nội dung:
  - Phân tích file `frontend/pages/auth/login/login.html` và `frontend/pages/auth/login/login.js` để hiểu cấu trúc form và cơ chế submit.
  - Thiết kế page object Robot Framework trong `tests/resources/page_objects/LoginPage.resource` với các keyword: `Go To Login Page`, `Login With Credentials`.
  - Xác định các bước kiểm thử chính: mở trang login, nhập email/mật khẩu, click `Đăng Nhập`, chờ navbar hiển thị và chuyển hướng tới profile.
  - Bổ sung validate cho các tình huống tiêu cực: sai mật khẩu, thiếu mật khẩu, sai email, thiếu email.
- Kết quả thực hiện:
  - Hoàn thành thiết kế kiểm thử trang đăng nhập với kịch bản thành công và các trường hợp lỗi.
  - Page object được hoàn chỉnh để tái sử dụng cho các suite khác, giảm trùng lặp mã kiểm thử.
  - Ghi nhận cách xử lý submit bằng JavaScript và thêm wait cho element visible/enabled trước khi click.
- Khó khăn gặp phải:
  - Form login dùng `submit` event handler và redirect sau timeout, dẫn tới test cần chờ `window.location.href` chuyển page.
  - Nút `Đăng Nhập` bị disable/enable động trong JS, nên test phải đợi `id=btn-login` enabled trước khi click.
  - Cần xử lý cả thông báo lỗi toast hiển thị khi login không thành công.

## 1.2 Những khó khăn gặp phải và cách giải quyết
- Khó khăn:
  - Đợi trang frontend load đầy đủ dữ liệu trước khi thao tác, đặc biệt ở các trang dùng JS để render nội dung.
  - Lỗi `ElementClickInterceptedException` khi click nút filter hoặc button đăng ký do overlay hoặc chưa scroll đúng vị trí.
  - Xác định đúng selectors và đường dẫn URL trong dự án để không test nhầm trang.
  - Phải phù hợp hóa thử nghiệm với cơ chế JavaScript xử lý form thay vì submit mặc định.
- Cách giải quyết:
  - Dùng các keyword như `Wait Until Element Is Visible`, `Wait Until Element Is Enabled`, `Scroll Element Into View` trước khi thao tác.
  - Sử dụng `Execute JavaScript ...click()` khi click trực tiếp không ổn định do overlay hoặc event listener.
  - Đọc kỹ mã nguồn frontend (`login.js`, `register.js`, `tour_list.js`) để hiểu luồng hoạt động và xác định chỗ cần wait thêm.
  - Lập page object rõ ràng, tách riêng `Go To Login Page`, `Go To Register Page`, `Apply Filters`, giúp test dễ mở rộng và bảo trì.
