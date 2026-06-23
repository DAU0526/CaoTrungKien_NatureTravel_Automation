# Bug Reports — NatureTravel

Reporter: QA Team
Date: 2026-06-19

---

## BUG-001: Booking flow missing tourId parameter
- Severity: P1 (High)
- Assignee: frontend team
- Description: The "Đặt Ngay Tour Này" button on the tour detail page links to `/booking` without passing the current `tour.id` as a query parameter. The booking page therefore cannot load the selected tour context.
- Steps to reproduce:
  1. Open `/tour-detail?id=1`
  2. Observe tour title and details load
  3. Click the button with `id=btn-book-tour`
  4. Observe the browser navigates to `/booking` (no `tourId` present)
- Expected result: Navigates to `/booking?tourId=1` or `/pages/booking/booking.html?tourId=1` so booking form is pre-filled for the selected tour.
- Actual result: Navigates to `/booking` (no tour id). Booking page lacks context and cannot show the selected tour.
- Screenshot: tests/screenshot/tour_detail/book_button.png  (add screenshot here)
- Suggested fix: Update the link generation in `frontend/pages/tours/tour_detail/tour_detail.js` or template to include `?tourId=${tour.id}` (or use the same path as `tests/resources/page_objects/BookingPage.resource`). Add unit/UI test verifying the param is present.

---

## BUG-002: "Quên mật khẩu" shows maintenance alert (not implemented)
- Severity: P3 (Low)
- Assignee: frontend team
- Description: The "Quên mật khẩu?" link triggers an alert that the feature is under maintenance instead of navigating to a password-recovery flow.
- Steps to reproduce:
  1. Open `/pages/auth/login/login.html`
  2. Click the anchor element with class `forgot-link` (text: "Quên mật khẩu?")
  3. An alert with message "Tính năng khôi phục mật khẩu đang được bảo trì." appears
- Expected result: Open password recovery page or show a recovery modal, or the control should be hidden if not ready.
- Actual result: A JavaScript alert placeholder appears.
- Screenshot: tests/screenshot/auth/forgot_password.png
- Suggested fix: Implement password recovery flow or hide/disable the link in production and replace alert with a proper UX fallback.

---

## BUG-003: Google login button is a demo placeholder
- Severity: P3 (Low)
- Assignee: frontend / product
- Description: The Google OAuth button (`id=btn-login-google` on login page) triggers a demo alert rather than initiating an OAuth flow. This can confuse users.
- Steps to reproduce:
  1. Open `/pages/auth/login/login.html`
  2. Click the button with `id=btn-login-google`
  3. Alert: "Đang kết nối tới Google OAuth... Chức năng demo." appears
- Expected result: Start OAuth flow or hide the button if OAuth is not configured.
- Actual result: Demo alert shown.
- Screenshot: tests/screenshot/auth/google_login.png
- Suggested fix: Either wire up real OAuth flow or remove/disable the button and show a clear message (e.g., "OAuth coming soon").

---

## BUG-004: "Điều khoản" link in register triggers alert instead of showing terms
- Severity: P3 (Low)
- Assignee: frontend / content
- Description: In the register page, the terms link invokes an alert placeholder rather than opening terms content.
- Steps to reproduce:
  1. Open `/pages/auth/register/register.html`
  2. Click the link with class `terms-link` inside the label for `id=terms-checkbox`
  3. Alert shown: "Đang tải điều khoản sử dụng sinh thái..."
- Expected result: Open terms in a new tab or modal with the terms content.
- Actual result: Placeholder alert.
- Screenshot: tests/screenshot/auth/terms_link.png
- Suggested fix: Provide actual terms URL or modal content and update `href`/click handler accordingly.

---

## BUG-005: Click interception / intermittent ElementClickInterceptedException on filters and buttons
- Severity: P2 (Medium)
- Assignee: frontend / QA
- Description: During automated runs, clicks on `id=btn-apply-filters`, `id=btn-reset-filters`, or other buttons can be intercepted by overlays/spinners or invisible elements, causing flaky failures (ElementClickInterceptedException). Observed while applying filters on the tour list.
- Steps to reproduce (example):
  1. Open `/tour-list`
  2. Select filter values
  3. Click `id=btn-apply-filters`
  4. Observe the click is sometimes intercepted by an overlay or transient spinner and the filter action does not run
- Expected result: Click triggers filter immediately and grid updates reliably.
- Actual result: Click occasionally blocked; automation needs to use `Execute JavaScript` click or extra waits.
- Screenshot: tests/screenshot/tour_list/click_intercept.png
- Suggested fix: Ensure overlays/spinners are removed before enabling pointer events, add explicit transitions/ARIA busy flags, or ensure UI disables clicks until ready. Add a short visible loading indicator that does not block pointer events, or change CSS to `pointer-events: none` on overlays once ready.

---

## BUG-006: Dev environment missing Python / Node CLI tools (automation infra)
- Severity: P2 (Medium)
- Assignee: DevOps / infra
- Description: On the current workstation, `python`, `node`, and the `where` command are not available in PATH, preventing running export scripts (`create_testcases_xlsx.py`) and local automation commands observed in the repo.
- Steps to reproduce:
  1. Open terminal in repo root
  2. Run `python --version` or `node --version`
  3. Terminal responds: `'python' is not recognized as an internal or external command` or `'node' is not recognized...`
- Expected result: Standard dev workstation should have `python` (3.x) and `node` installed and available in PATH.
- Actual result: Commands not found; scripts cannot execute locally.
- Suggested fix: Install Python 3.x and Node.js on the machine, add to PATH. Alternatively, document required tool versions and provide a dev container or CI job that runs exports.
- Evidence: Terminal logs saved in session; attempt to run `python --version` returned not recognized.

---

# Next steps
- Add screenshots to the paths noted above and re-run failing automated tests to collect console logs and stack traces.
- Create GitHub issues from these reports and assign to the owners (I can file them if you authorize).
- Prioritize BUG-001 (booking param) and BUG-005 (click interception) for the next sprint; both block automation and major user flows.

If bạn đồng ý, tôi sẽ tạo GitHub issues for the P1/P2 bugs and attach these reports and placeholders for screenshots. Tôi cũng có thể open a PR to fix BUG-001 (small change in `tour_detail` link generation) — muốn tôi làm luôn không?