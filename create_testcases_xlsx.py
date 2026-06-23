from openpyxl import Workbook
from openpyxl.utils import get_column_letter

wb = Workbook()

# Create TestPlan sheet
plan = wb.active
plan.title = 'TestPlan'

rows = [
    ['Section', 'Content'],
    ['Project Name', 'NatureTravel'],
    ['Objective', 'Xác thực các dòng chảy người dùng chính trên website NatureTravel.'],
    ['Scope In', 'Login, Register, Profile, Tour List, Tour Detail, Booking flow'],
    ['Scope Out', 'Performance/Load, 3rd party OAuth beyond basic click, database migration'],
    ['Test Types', 'Functional, Smoke, Regression, Data-driven, Exploratory'],
    ['Environment', 'http://127.0.0.1:3001, Selenium Chrome, Robot Framework'],
    ['Test Data Examples', 'Valid user: Kcao360@gmail.com / caokien; locations: Quảng Ninh, Lào Cai, Ninh Bình; prices: 1500000/2500000/4000000; ratings: 4.6/4.7'],
    ['Exit Criteria', 'Smoke suite pass 100%, no P0/P1 bugs, >=80% test cases documented and scripted by week 6'],
    ['Risk', 'Pages render with JS; click interception; redirect timeout'],
    ['Mitigation', 'Add waits, scroll into view, JS click, extended timeouts'],
]
for row in rows:
    plan.append(row)

for col in range(1, 3):
    plan.column_dimensions[get_column_letter(col)].width = 30

# Create TestCases sheet
cases = wb.create_sheet('TestCases')
headers = ['ID', 'Title', 'Preconditions', 'Steps', 'Test Data', 'Expected Result', 'Notes']
cases.append(headers)

cases_data = [
    ['TC-LOGIN-01', 'Login thành công', 'Có user hợp lệ; server chạy', '1. Mở /pages/auth/login/login.html\n2. Input id=email-input\n3. Input id=password-input\n4. Click id=btn-login', 'email: Kcao360@gmail.com; password: caokien', 'Điều hướng tới /profile; id=navbar hiển thị', 'Wait for id=btn-login enabled; Wait Until Location Contains /profile'],
    ['TC-LOGIN-02', 'Login sai mật khẩu', 'Server chạy', '1. Mở login page\n2. Nhập email hợp lệ\n3. Nhập password sai\n4. Click login', 'email: Kcao360@gmail.com; password: wrongpass', 'Hiển thị toast: Email hoặc mật khẩu không chính xác.', 'Verify toast text; timeout 5s'],
    ['TC-LOGIN-03', 'Login thiếu password', 'Server chạy', '1. Mở login page\n2. Nhập email\n3. Để trống password\n4. Click login', 'email: Kcao360@gmail.com; password: (empty)', 'Hiển thị toast: Vui lòng điền đầy đủ email và mật khẩu.', 'Client-side validation'],
    ['TC-LOGIN-04', 'Button state behavior', 'Server chạy', '1. Mở login page\n2. Ghi nhận id=btn-login state khi inputs empty\n3. Điền email only\n4. Điền password', 'n/a', 'id=btn-login disabled until inputs valid; enabled after both provided', 'Use Wait Until Element Is Enabled before click'],
    ['TC-REG-01', 'Register loads', 'Server running', '1. Mở /pages/auth/register/register.html', 'n/a', 'id=register-form visible; id=btn-register visible', 'Wait until visible'],
    ['TC-REG-02', 'Register thành công (sanity)', 'Server running, unique email', '1. Mở register page\n2. Fill full-name, email(user${RAND}@example.com), phone, password>=6, confirm\n3. Click id=terms-checkbox\n4. Click register', 'sample email unique', 'Điều hướng hoặc hiển thị navbar sau login', 'Use Execute JavaScript click if needed'],
    ['TC-REG-03', 'Register password ngắn', 'Server running', '1. Fill password less than 6\n2. Submit', 'password: 123', 'Hiển thị toast: Mật khẩu phải dài ít nhất 6 ký tự.', 'Validate client message'],
    ['TC-REG-04', 'Register without terms', 'Server running', '1. Fill form correctly\n2. Do not check terms\n3. Submit', 'proper data', 'Toast: Bạn phải đồng ý với Điều khoản dịch vụ.', 'Negative case'],
    ['TC-PRO-01', 'Profile page loads after login', 'Valid user logged in', '1. Login\n2. Go To Profile Page', 'n/a', 'id=profile-name visible', 'Use Wait Until Element Is Visible'],
    ['TC-PRO-02', 'Update profile name', 'Logged in', '1. Go to profile\n2. Input new name\n3. Click update', 'new name: Test User 999', 'id=profile-name shows updated name', 'Persist after page reload'],
    ['TC-TOUR-01', 'Tour list loads', 'Server running', '1. Open /tour-list', 'n/a', 'id=tours-grid-container visible; at least 1 card present or empty state message', 'Wait for JS render'],
    ['TC-TOUR-02', 'Apply filters — happy path', 'Server running with sample data', '1. Open /tour-list\n2. Select location (e.g., Quảng Ninh)\n3. Select price/rating\n4. Click apply', 'location: Quảng Ninh; price: 2500000; rating: 4.6', 'id=tours-grid-container updates with filtered tours', 'Use Scroll Element Into View + JS click if intercepted'],
    ['TC-TOUR-03', 'Filter no results', 'Server running', '1. Apply filters unlikely to match\n2. Click apply', 'location: X không tồn tại', 'Display empty state Không Có Trùng Khớp Nào', 'Validate empty message'],
    ['TC-TOUR-04', 'Pagination behavior', 'Server running with many items', '1. Open tour-list\n2. Click page 2', 'n/a', 'Grid updates to page 2 content; prev/next states correct', 'Use Wait Until for grid refresh'],
    ['TC-DETAIL-01', 'Tour detail loads with valid id', 'Server running', '1. Open /tour-detail?id=1', 'n/a', 'Title and booking button visible; dynamic fields loaded', 'Wait until element contains tour name'],
    ['TC-DETAIL-02', 'Booking click navigates/opens booking flow', 'On detail page', '1. Click booking button', 'n/a', 'Redirect to booking or show booking modal; no JS error', 'Use retry click pattern if needed'],
    ['TC-EDGE-01', 'Long input values', 'Forms', '1. Enter 500-char string into name field', 'long string', 'App handles gracefully (truncated or validation)', 'Check for UI overflow'],
    ['TC-EDGE-02', 'Rapid repeated clicks', 'Buttons', '1. Click register/login rapidly 5x', 'n/a', 'No duplicate submission; UI shows loading and prevents multiple sends', 'Use server-side dedupe if supported'],
]

for row in cases_data:
    cases.append(row)

for col in range(1, len(headers) + 1):
    cases.column_dimensions[get_column_letter(col)].width = 25

wb.save(r'd:\nature-travel\Test_Cases_NatureTravel.xlsx')
print('Created Test_Cases_NatureTravel.xlsx')
