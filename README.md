# Nature Travel - QA Automation Framework

## Project Overview

**Nature Travel** là một nền tảng web cho phép người dùng tìm kiếm, xem chi tiết và đặt tour du lịch. Dự án bao gồm hệ thống authentication, quản lý tour, xử lý booking, và quản lý hồ sơ người dùng.

### Mục tiêu Automation

Framework QA Automation được xây dựng với các mục tiêu chính:

- ✅ **Automation Coverage**: Đảm bảo coverage cho các module chính (Auth, Tours, Booking, Profile)
- ✅ **Quality Assurance**: Xác minh tính chính xác của các chức năng chính trước khi release
- ✅ **Regression Testing**: Phát hiện sớm các lỗi regression trong quá trình phát triển
- ✅ **Test Maintenance**: Dễ dàng quản lý, bảo trì và mở rộng test suite
- ✅ **Continuous Integration**: Tích hợp với CI/CD pipeline để chạy test tự động

---

## Technology Stack

| Component | Technology | Version | Mục đích |
|-----------|-----------|---------|---------|
| **Test Framework** | Robot Framework | ≥ 6.0.0 | Định nghĩa test cases bằng BDD |
| **Automation Library** | SeleniumLibrary | ≥ 6.0.0 | Tương tác với web application |
| **Language** | Python | 3.8+ | Viết locators và custom keywords |
| **Frontend** | React + TypeScript | 19.x | Ứng dụng web cần test |
| **Backend** | Express.js | 4.21.x | API server |
| **Database** | SQLite | 3.x | Lưu trữ dữ liệu |
| **Config Management** | PyYAML | ≥ 6.0 | Quản lý environment variables |

---

## Requirements

### Phần mềm bắt buộc

1. **Python 3.8+**
   ```bash
   python --version
   # Kỳ vọng: Python 3.8.x hoặc cao hơn
   ```

2. **Node.js 16+**
   ```bash
   node --version
   # Kỳ vọng: v16.x hoặc cao hơn
   ```

3. **Google Chrome Browser**
   - Phiên bản tương thích với Selenium WebDriver
   - Kiểm tra: `chrome://version`

4. **Git**
   ```bash
   git --version
   # Kỳ vọng: git version 2.x hoặc cao hơn
   ```

### Kiểm tra phiên bản

```bash
# Kiểm tra tất cả dependencies
python --version
node --version
npm --version
git --version

# Kiểm tra Robot Framework
robot --version

# Kiểm tra Selenium
python -c "import SeleniumLibrary; print(SeleniumLibrary.__version__)"
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/nature-travel.git
cd nature-travel
```

### 2. Tạo Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Cài đặt Python Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Cài đặt Node.js Dependencies

```bash
npm install
```

### 5. Kiểm tra cài đặt

```bash
# Kiểm tra Robot Framework
robot --version

# Kiểm tra Selenium Library
python -c "from SeleniumLibrary import SeleniumLibrary; print('✓ SeleniumLibrary installed')"

# Kiểm tra PyYAML
python -c "import yaml; print('✓ PyYAML installed')"
```

---

## Project Structure

```
nature-travel/
├── backend/                              # Backend API Server
│   ├── src/
│   │   ├── app.js                       # Express app configuration
│   │   ├── server.js                    # Server entry point
│   │   ├── config/
│   │   │   └── database.js              # Database configuration
│   │   ├── controllers/                 # Business logic layer
│   │   │   ├── authController.js
│   │   │   ├── bookingController.js
│   │   │   ├── profileController.js
│   │   │   └── tourController.js
│   │   ├── middlewares/
│   │   │   └── authMiddleware.js        # Authentication middleware
│   │   ├── models/                      # Data models
│   │   │   ├── User.js
│   │   │   ├── Tour.js
│   │   │   └── Booking.js
│   │   ├── repositories/                # Data access layer
│   │   │   ├── authRepository.js
│   │   │   ├── bookingRepository.js
│   │   │   ├── profileRepository.js
│   │   │   └── tourRepository.js
│   │   ├── routes/                      # API endpoints
│   │   │   ├── authRoutes.js
│   │   │   ├── bookingRoutes.js
│   │   │   ├── profileRoutes.js
│   │   │   └── tourRoutes.js
│   │   └── services/                    # Business services
│   │       ├── authService.js
│   │       ├── bookingService.js
│   │       ├── profileService.js
│   │       └── tourService.js
│   └── database/
│       └── init.sql                     # Database initialization script
│
├── frontend/                             # Frontend Web Application
│   ├── pages/
│   │   ├── auth/
│   │   │   ├── login/
│   │   │   │   ├── login.html
│   │   │   │   ├── login.css
│   │   │   │   └── login.js
│   │   │   └── register/
│   │   │       ├── register.html
│   │   │       ├── register.css
│   │   │       └── register.js
│   │   ├── home/
│   │   │   ├── home.html
│   │   │   ├── home.css
│   │   │   └── home.js
│   │   ├── tours/
│   │   │   ├── tour_list/
│   │   │   └── tour_detail/
│   │   ├── booking/
│   │   │   ├── booking.html
│   │   │   ├── booking.css
│   │   │   └── booking.js
│   │   └── profile/
│   │       ├── profile.html
│   │       ├── profile.css
│   │       └── profile.js
│   └── shared/
│       ├── navbar.html
│       ├── footer.html
│       ├── global.css
│       └── utils.js
│
├── tests/                                # QA Automation Test Suite
│   ├── suites/                          # Test suites by module
│   │   ├── LoginTests.robot
│   │   ├── RegisterTests.robot
│   │   ├── HomeTests.robot
│   │   ├── TourListTests.robot
│   │   ├── TourDetailTests.robot
│   │   ├── BookingTests.robot
│   │   ├── ProfileTests.robot
│   │   ├── output.xml
│   │   ├── report.html
│   │   └── log.html
│   ├── resources/
│   │   ├── common_keywords.resource    # Shared keywords
│   │   ├── environment.variables.yml   # Environment configuration
│   │   ├── locators/                   # Element locators
│   │   │   ├── LoginPageLocators.py
│   │   │   ├── RegisterPageLocators.py
│   │   │   ├── HomePageLocators.py
│   │   │   ├── TourListPageLocators.py
│   │   │   ├── TourDetailPageLocators.py
│   │   │   ├── BookingPageLocators.py
│   │   │   └── ProfilePageLocators.py
│   │   └── page_objects/               # Page Object Models
│   │       ├── LoginPage.resource
│   │       ├── RegisterPage.resource
│   │       ├── HomePage.resource
│   │       ├── TourListPage.resource
│   │       ├── TourDetailPage.resource
│   │       ├── BookingPage.resource
│   │       └── ProfilePage.resource
│   └── screenshot/                      # Screenshot outputs
│       ├── login/
│       ├── register/
│       ├── home/
│       ├── tour_list/
│       ├── tour_detail/
│       ├── booking/
│       └── profile/
│
├── results/                              # Test result reports
│   ├── output.xml
│   ├── report.html
│   └── log.html
│
├── package.json                          # Node.js dependencies
├── requirements.txt                      # Python dependencies
├── README.md                             # Tài liệu dự án này
└── metadata.json                         # Metadata configuration

```

---

## Automation Architecture

### Architecture Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    TEST EXECUTION FLOW                           │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│  TEST SUITES (Robot Framework)                               │
│  ├── LoginTests.robot                                        │
│  ├── RegisterTests.robot                                     │
│  ├── HomeTests.robot                                         │
│  ├── TourListTests.robot                                     │
│  ├── TourDetailTests.robot                                   │
│  ├── BookingTests.robot                                      │
│  └── ProfileTests.robot                                      │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────────┐
│  COMMON KEYWORDS (BDD Layer)                                 │
│  └── common_keywords.resource                                │
│      ├── Open Application                                    │
│      ├── Close Application                                   │
│      ├── Capture Screenshot For Test                         │
│      └── Custom business keywords                            │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────────┐
│  PAGE OBJECTS (POM Pattern)                                  │
│  ├── LoginPage.resource                                      │
│  ├── RegisterPage.resource                                   │
│  ├── HomePage.resource                                       │
│  ├── TourListPage.resource                                   │
│  ├── TourDetailPage.resource                                 │
│  ├── BookingPage.resource                                    │
│  └── ProfilePage.resource                                    │
│                                                               │
│  [Functions: Page setup, action, verification]               │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────────┐
│  LOCATORS (Element Identification)                           │
│  ├── LoginPageLocators.py                                    │
│  ├── RegisterPageLocators.py                                 │
│  ├── HomePageLocators.py                                     │
│  ├── TourListPageLocators.py                                 │
│  ├── TourDetailPageLocators.py                               │
│  ├── BookingPageLocators.py                                  │
│  └── ProfilePageLocators.py                                  │
│                                                               │
│  [CSS/XPath selectors centralized]                           │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────────┐
│  SELENIUM LIBRARY (Web Interaction)                          │
│  ├── Browser automation                                      │
│  ├── Element interaction                                     │
│  └── Wait mechanisms                                         │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────────┐
│  WEB APPLICATION (Target System Under Test)                  │
│  ├── Frontend: React + TypeScript                            │
│  ├── Backend: Express.js API                                 │
│  └── Database: SQLite                                        │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│  TEST REPORTS (Output)                                       │
│  ├── report.html    [Visual test results]                    │
│  ├── log.html       [Detailed execution logs]                │
│  └── output.xml     [Machine-readable results]               │
└──────────────────────────────────────────────────────────────┘
```

### Design Principles

1. **Page Object Model (POM)**: Tách isolate UI elements thành page objects
2. **Keyword-Driven**: Sử dụng Business-readable keywords
3. **Locator Centralization**: Tập trung quản lý locators trong Python files
4. **DRY (Don't Repeat Yourself)**: Common keywords được tái sử dụng
5. **Maintainability**: Dễ update khi UI thay đổi

---

## Test Coverage

### Module Coverage Overview

| Module | Test Suite | Số Test Cases | Trạng thái |
|--------|-----------|--------------|-----------|
| **Authentication** | LoginTests.robot | 5+ | ✅ Active |
| | RegisterTests.robot | 4+ | ✅ Active |
| **Home Page** | HomeTests.robot | 3+ | ✅ Active |
| **Tours Management** | TourListTests.robot | 6+ | ✅ Active |
| | TourDetailTests.robot | 5+ | ✅ Active |
| **Booking** | BookingTests.robot | 7+ | ✅ Active |
| **User Profile** | ProfileTests.robot | 5+ | ✅ Active |
| | | **~35 test cases** | **TOTAL** |

### Test Cases by Functional Area

#### 1. Authentication & Authorization (9 test cases)

| Test Case | Mô tả | Trạng thái |
|-----------|------|-----------|
| TC_LOGIN_001 | Valid login with correct credentials | ✅ |
| TC_LOGIN_002 | Login failure with wrong password | ✅ |
| TC_LOGIN_003 | Login failure with non-existent account | ✅ |
| TC_LOGIN_004 | Remember me functionality | ✅ |
| TC_LOGIN_005 | Session timeout handling | ✅ |
| TC_REG_001 | Successful user registration | ✅ |
| TC_REG_002 | Registration with duplicate email | ✅ |
| TC_REG_003 | Password validation rules | ✅ |
| TC_REG_004 | Email verification process | ✅ |

#### 2. Tours & Listing (11 test cases)

| Test Case | Mô tả | Trạng thái |
|-----------|------|-----------|
| TC_HOME_001 | Home page loads correctly | ✅ |
| TC_HOME_002 | Featured tours display | ✅ |
| TC_HOME_003 | Search functionality | ✅ |
| TC_TOURS_LIST_001 | Tour list page loads | ✅ |
| TC_TOURS_LIST_002 | Pagination functionality | ✅ |
| TC_TOURS_LIST_003 | Filter by category | ✅ |
| TC_TOURS_LIST_004 | Filter by price range | ✅ |
| TC_TOURS_LIST_005 | Sort by price | ✅ |
| TC_TOURS_LIST_006 | Sort by rating | ✅ |
| TC_TOURS_DETAIL_001 | Tour detail page loads | ✅ |
| TC_TOURS_DETAIL_002 | Display tour information correctly | ✅ |

#### 3. Booking Management (7 test cases)

| Test Case | Mô tả | Trạng thái |
|-----------|------|-----------|
| TC_BOOKING_001 | Initiate booking from tour detail | ✅ |
| TC_BOOKING_002 | Select travel dates | ✅ |
| TC_BOOKING_003 | Calculate booking cost | ✅ |
| TC_BOOKING_004 | Payment processing | ✅ |
| TC_BOOKING_005 | Booking confirmation | ✅ |
| TC_BOOKING_006 | Cancel booking | ✅ |
| TC_BOOKING_007 | Booking history display | ✅ |

#### 4. User Profile (5 test cases)

| Test Case | Mô tả | Trạng thái |
|-----------|------|-----------|
| TC_PROFILE_001 | View profile information | ✅ |
| TC_PROFILE_002 | Edit profile details | ✅ |
| TC_PROFILE_003 | Change password | ✅ |
| TC_PROFILE_004 | View booking history | ✅ |
| TC_PROFILE_005 | Logout functionality | ✅ |

---

## Running Tests

### 1. Khởi động Application

**Terminal 1 - Start Backend Server:**
```bash
npm run dev
# hoặc
node backend/src/server.js
```

**Kiểm tra Backend:**
```
http://127.0.0.1:3001
```

### 2. Chạy Test Suite

#### Run All Tests
```bash
robot tests/suites/
```

Kỳ vọng output:
```
Suites      7 passed
Tests      35 passed
```

#### Run Specific Test Suite
```bash
# Login tests only
robot tests/suites/LoginTests.robot

# Home tests only
robot tests/suites/HomeTests.robot

# Booking tests only
robot tests/suites/BookingTests.robot
```

#### Run Tests with Tags

```bash
# Chạy tất cả tests với tag 'smoke'
robot --include smoke tests/suites/

# Chạy tất cả tests ngoại trừ tests có tag 'slow'
robot --exclude slow tests/suites/

# Chạy tests với tag 'auth' hoặc 'profile'
robot --include auth --include profile tests/suites/
```

#### Run with Custom Output Path
```bash
robot --outputdir results/ tests/suites/
```

#### Run with Multiple Options
```bash
robot \
  --outputdir results/ \
  --loglevel DEBUG \
  --include smoke \
  tests/suites/
```

### 3. Headless Mode (CI/CD)

```bash
robot \
  --variable BROWSER:headlesschrome \
  --outputdir results/ \
  tests/suites/
```

### 4. Parallel Execution (Nếu cần)

```bash
# Cài pabot
pip install robotframework-pabot

# Chạy tests song song
pabot --processes 4 tests/suites/
```

---

## Test Report

### Report Files

Sau khi chạy test, 3 file được tạo trong `tests/suites/` hoặc thư mục được chỉ định:

#### 1. **report.html** - Test Execution Report
- 📊 Biểu đồ kết quả test (Passed/Failed/Skipped)
- 📋 Danh sách tất cả test cases và kết quả
- ⏱️ Execution time cho mỗi test
- 🏷️ Tag-based filtering
- 📈 Trend analysis

**Mở:** `reports/report.html` trong trình duyệt

#### 2. **log.html** - Detailed Execution Logs
- 🔍 Chi tiết từng step execution
- 🖼️ Screenshot khi test fail
- 📝 Keyword arguments và return values
- 🕐 Timestamp cho mỗi action
- 🔴 Error messages và stack traces

**Mở:** `tests/suites/log.html` trong trình duyệt

#### 3. **output.xml** - Machine-Readable Results
- 🤖 XML format cho CI/CD integration
- 📊 Programmatic parsing
- 🔗 Dùng để merge reports từ parallel runs
- 📤 Import vào monitoring systems

**Xem:** Dùng text editor hoặc linting tools

### Report Summary Example

```
=========================================================
Test Execution Summary
=========================================================
Execution Date: 2026-06-23 10:30:45
Total Duration: 245 seconds

Suites:
  ✅ LoginTests
     ├── Successful Login                    PASSED  (3.2s)
     ├── Invalid Login With Wrong Password   PASSED  (2.8s)
     └── Logout                              PASSED  (2.5s)

  ✅ BookingTests
     ├── Create New Booking                  PASSED  (5.1s)
     ├── Payment Processing                  PASSED  (8.2s)
     └── Cancel Booking                      PASSED  (4.3s)

Overall Statistics:
  Total Tests:     35
  Passed:         34  ✅
  Failed:         1   ❌
  Skipped:        0   ⏭️
  Pass Rate:      97.14%
=========================================================
```

### Viewing Reports

```bash
# Windows
start tests/suites/report.html
start tests/suites/log.html

# macOS
open tests/suites/report.html
open tests/suites/log.html

# Linux
xdg-open tests/suites/report.html
xdg-open tests/suites/log.html

# Python HTTP Server
cd tests/suites/
python -m http.server 8000
# Mở: http://localhost:8000/report.html
```

---

## Environment Configuration

### Configuration Files

#### 1. **environment.variables.yml** - Test Environment Setup
```yaml
# Location: tests/resources/environment.variables.yml

BASE_URL: http://127.0.0.1:5173
TEST_USER_EMAIL: testuser@example.com
TEST_USER_PASSWORD: secret123
```

**Sử dụng trong test:**
```robot
*** Settings ***
Variables    ../resources/environment.variables.yml

*** Test Cases ***
Test Case Example
    Go To    ${BASE_URL}/login
    Input Text    email_field    ${TEST_USER_EMAIL}
    Input Text    password_field    ${TEST_USER_PASSWORD}
```

#### 2. **.env** - Backend Configuration (Backend App)
```bash
# Location: .env (tại root hoặc backend/)

DATABASE_URL=sqlite:///db.sqlite3
JWT_SECRET=your_secret_key_here
NODE_ENV=development
PORT=3001
```

#### 3. **common_keywords.resource** - Shared Keywords
```robot
# Location: tests/resources/common_keywords.resource

*** Keywords ***
Open Application
    [Arguments]    ${url}
    Open Browser    ${url}    chrome
    Set Window Size    1920    1080
    Set Selenium Implicit Wait    2s
    Maximize Browser Window

Close Application
    Close All Browsers

Capture Screenshot For Test
    [Arguments]    ${test_name}
    Capture Page Screenshot    ../screenshot/${test_name}_{index}.png
```

#### 4. **Locators Configuration** - Page Locators (Python)
```python
# Example: tests/resources/locators/LoginPageLocators.py

class LoginPageLocators:
    EMAIL_INPUT = "id:email_input"
    PASSWORD_INPUT = "id:password_input"
    LOGIN_BUTTON = "xpath://button[contains(text(), 'Login')]"
    ERROR_MESSAGE = "css:.toast.error"
    NAVBAR = "id:navbar"
```

### Environment Variables in Robot Tests

```robot
*** Settings ***
Variables    ../resources/environment.variables.yml

*** Variables ***
${BROWSER}    chrome
${IMPLICIT_WAIT}    2s

*** Keywords ***
Login With Test Credentials
    Input Text    id:email    ${TEST_USER_EMAIL}
    Input Text    id:password    ${TEST_USER_PASSWORD}
    Click Button    Login
    Wait Until Element Is Visible    id:navbar    5s
```

### Running Tests in Different Environments

```bash
# Development environment
robot \
  --variable BASE_URL:http://localhost:3001 \
  --variable ENVIRONMENT:dev \
  tests/suites/

# Staging environment
robot \
  --variable BASE_URL:https://staging.nature-travel.com \
  --variable ENVIRONMENT:staging \
  tests/suites/

# Production environment (smoke tests only)
robot \
  --variable BASE_URL:https://nature-travel.com \
  --include smoke \
  tests/suites/
```

---

## Troubleshooting

### Common Issues & Solutions

#### ❌ Problem 1: "WebDriverException: Unable to locate ChromeDriver"

**Nguyên nhân:** Chrome WebDriver không tìm thấy

**Giải pháp:**
```bash
# Cách 1: Cài đặt webdrivermanager
pip install webdrivermanager
webdrivermanager chrome

# Cách 2: Chỉ định Chrome binary path
robot --variable CHROME_BINARY:/path/to/chrome tests/suites/

# Cách 3: Cài chromedriver thủ công
# Download từ: https://chromedriver.chromium.org/
# Thêm vào PATH
```

---

#### ❌ Problem 2: "TimeoutException: Element not found"

**Nguyên nhân:** Element load chậm hoặc locator sai

**Giải pháp:**
```robot
# Tăng implicit wait
Set Selenium Implicit Wait    5s

# Hoặc dùng explicit wait
Wait Until Element Is Visible    id:booking_button    timeout=10s

# Kiểm tra locator
Open Browser    ${BASE_URL}    chrome
${element}=    Get WebElement    id:booking_button
```

---

#### ❌ Problem 3: "Module 'SeleniumLibrary' not found"

**Nguyên nhân:** Dependencies chưa được cài đặt

**Giải pháp:**
```bash
# Kiểm tra virtual environment active
which python  # macOS/Linux
where python  # Windows

# Cài lại dependencies
pip install -r requirements.txt

# Kiểm tra cài đặt
python -c "from SeleniumLibrary import SeleniumLibrary; print('OK')"
```

---

#### ❌ Problem 4: "Connection refused" khi kết nối Backend

**Nguyên nhân:** Backend server không chạy

**Giải pháp:**
```bash
# Terminal 1: Khởi động backend
npm run dev

# Terminal 2: Kiểm tra backend
curl http://127.0.0.1:3001/health

# Nếu lỗi, kiểm tra port
lsof -i :3001  # macOS/Linux
netstat -ano | findstr :3001  # Windows
```

---

#### ❌ Problem 5: Database Connection Error

**Nguyên nhân:** Database chưa initialize

**Giải pháp:**
```bash
# Chạy database init script
sqlite3 < backend/database/init.sql

# Hoặc từ Node.js
node -e "require('./backend/src/config/database.js')"
```

---

#### ❌ Problem 6: "Screenshot directory not found"

**Nguyên nhân:** Thư mục screenshot chưa tồn tại

**Giải pháp:**
```bash
# Tạo thư mục screenshot
mkdir -p tests/screenshot/{login,register,home,booking,profile,tour_list,tour_detail}

# Hoặc dùng script
python scripts/create_screenshot_dirs.py
```

---

#### ❌ Problem 7: "Permission denied" on shell scripts

**Nguyên nhân:** File script không có quyền execute

**Giải pháp:**
```bash
# macOS/Linux
chmod +x scripts/*.sh

# Windows (chạy PowerShell as Admin)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### Debug Mode

```bash
# Chạy test với log level DEBUG
robot --loglevel DEBUG tests/suites/LoginTests.robot

# Lưu output chi tiết
robot --loglevel DEBUG --outputdir debug_output/ tests/suites/

# Chạy 1 test duy nhất với debug
robot --loglevel TRACE --test "Successful Login" tests/suites/LoginTests.robot
```

### Debugging Tips

```robot
*** Keywords ***
Debug Helper
    # Print variables
    Log    Current URL: ${url}
    Log    Test User: ${TEST_USER_EMAIL}
    
    # Take screenshot
    Capture Page Screenshot
    
    # Print element info
    ${element}=    Get WebElement    id:booking_button
    Log Element    ${element}
```

---

## Git Workflow

### Standard Git Commands

#### 1. Check Status
```bash
git status
# Output:
# On branch develop
# Your branch is up to date with 'origin/develop'.
# 
# Changes not staged for commit:
#   modified:   tests/suites/LoginTests.robot
#   new file:   tests/resources/NewPageObject.resource
```

#### 2. Stage Changes
```bash
# Stage specific file
git add tests/suites/LoginTests.robot

# Stage all changes
git add .

# Stage with interactive mode
git add -p
```

#### 3. Commit Changes
```bash
# Commit with message
git commit -m "Add login validation test cases"

# Commit with detailed message
git commit -m "Add login validation tests

- Add test for empty email field
- Add test for invalid email format
- Add test for empty password field
- Refactor login page object"

# Amend last commit
git commit --amend --no-edit
```

#### 4. Push Changes
```bash
# Push to origin
git push origin develop

# Push with upstream tracking
git push -u origin feature/login-tests

# Force push (use with caution)
git push --force-with-lease
```

#### 5. Branch Management
```bash
# Create feature branch
git checkout -b feature/booking-tests

# List branches
git branch -a

# Switch branch
git checkout develop

# Delete branch
git branch -d feature/booking-tests

# Delete remote branch
git push origin --delete feature/booking-tests
```

#### 6. Pull & Merge
```bash
# Pull latest changes
git pull origin develop

# Fetch without merge
git fetch origin

# Merge branch
git merge feature/booking-tests

# Interactive rebase
git rebase -i HEAD~3
```

### Git Workflow Best Practices

```bash
# 1. Tạo feature branch
git checkout -b feature/add-profile-tests

# 2. Tạo test cases
# (Viết test code...)

# 3. Chạy tests để verify
robot tests/suites/ProfileTests.robot

# 4. Commit changes
git commit -m "feat: add profile page test cases"

# 5. Push to remote
git push -u origin feature/add-profile-tests

# 6. Tạo Pull Request
# (Trên GitHub: Create Pull Request)

# 7. Sau merge, pull develop
git checkout develop
git pull origin develop

# 8. Xóa feature branch
git branch -d feature/add-profile-tests
```

### Commit Message Convention

```
<type>(<scope>): <subject>

<body>

<footer>

Types:
- feat: Test feature mới
- fix: Bug fix trong test
- refactor: Refactor test code
- docs: Documentation
- test: Thêm/update tests
- chore: Build/dependencies

Example:
feat(login): add login validation tests

- Add test for empty email validation
- Add test for password minimum length
- Add test for successful login flow

Closes #123
```

---

## Future Improvements

### Roadmap

#### 🔄 Phase 1: Framework Enhancement (Q3 2026)
- [ ] Implement advanced wait strategies (Fluent Wait)
- [ ] Add API testing layer (REST API validation)
- [ ] Implement test data management (Test data factory)
- [ ] Add logging framework (Custom logging)
- [ ] Create utility libraries for common operations

#### 📱 Phase 2: Coverage Expansion (Q4 2026)
- [ ] Add mobile/responsive testing
- [ ] Performance testing integration
- [ ] Accessibility testing (WCAG compliance)
- [ ] Cross-browser testing (Firefox, Safari, Edge)
- [ ] E2E user journey tests

#### ⚙️ Phase 3: CI/CD Integration (Q1 2027)
- [ ] GitHub Actions workflow
- [ ] Azure DevOps pipeline
- [ ] Slack notifications for test results
- [ ] Email reports distribution
- [ ] Test execution scheduling (cron jobs)

#### 📊 Phase 4: Monitoring & Analytics (Q2 2027)
- [ ] Test execution dashboard
- [ ] Trend analysis and reporting
- [ ] Flakiness detection
- [ ] Test coverage metrics
- [ ] Performance benchmarking

#### 🤖 Phase 5: AI & Advanced Features (Q3 2027)
- [ ] AI-based test generation
- [ ] Self-healing locators
- [ ] Visual regression testing
- [ ] Smart test failure analysis
- [ ] Predictive test prioritization

### Contribution Guidelines

```markdown
# Để contribute vào dự án:

1. Fork repository
2. Tạo feature branch: `git checkout -b feature/xyz`
3. Commit changes: `git commit -am 'Add feature xyz'`
4. Push: `git push origin feature/xyz`
5. Tạo Pull Request

# Code Review Checklist:
- [ ] Tests chạy pass
- [ ] No hardcoded values
- [ ] Proper error handling
- [ ] Code follows conventions
- [ ] Documentation updated
```

---

## Author

**QA Automation Team**

- **Senior QA Engineer**: [Your Name]
- **QA Engineers**: [Team Members]
- **Project Lead**: [Lead Name]

### Contact

- 📧 Email: qa-team@nature-travel.com
- 💬 Slack: #qa-automation
- 📍 Location: [Your Location]

### Acknowledgments

- Robot Framework community
- SeleniumLibrary documentation
- Contributing team members

---

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## Change Log

### v2.0.0 (2026-06-23)
- ✨ Complete test suite with 35+ test cases
- 🎨 Page Object Model implementation
- 📊 Automated reporting with HTML/XML outputs
- 🔧 Environment variable management

### v1.5.0 (2026-05-15)
- 🚀 Initial framework setup
- ✅ Core modules: Auth, Tours, Booking
- 📝 Basic test cases implementation

---

**Last Updated**: 2026-06-23  
**Framework Version**: Robot Framework 6.0+  
**Status**: 🟢 Active & Maintained
