# AutomationExercise_Selenium

UI automation framework for https://automationexercise.com/ using **Python + Selenium 4 + unittest + Page Object Model**.

## ⚠️ Honest status (read first)
- Code was **compile-checked** and all **34 tests were discovered** successfully.
- Tests were **NOT executed against the live site** (build sandbox had no Chrome and no access to the site). No pass/fail result is claimed.
- The bot-check step (open the login page in Selenium Chrome and confirm it loads) was **not done**. Do it first on your PC (see "First check" below). If a bot-verification page appears, stop and don't use bypass tricks.
- **All locators are written from knowledge of the site's HTML (data-qa / id attributes), not verified live.** Re-verify in DevTools. Most likely to need a fix:
  `#susbscribe_email` / `#subscribe` / `#success-subscribe` (footer), `.status.alert-success` (contact success), `#cartModal` buttons, `a[href='/category_products/1']`, `a[href='/brand_products/Polo']`, `.product-information span span` (price), `#empty_cart`, `[data-qa='order-placed']`, `.signup-form p` / `.login-form p` (error text), `.contact-form h2`.
- Exact message texts (`Your email or password is incorrect!`, `Email Address already exist!`, `Cart is empty!`) are from memory: verify on the live site.
- PROD_004 (empty search) expectation is deliberately loose (stays on /products) because exact behaviour is unverified.

## 1. Setup (PowerShell)
```powershell
cd AutomationExercise_Selenium
python -m venv venv
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned   # only if activation is blocked
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
- **selenium**: controls the browser (Selenium Manager auto-downloads ChromeDriver).
- **openpyxl**: reads/writes Excel.
- Built into Python (no install): `unittest`, `logging`, `html`, `time`, `os`, `datetime`.

## 2. First check (bot-verification)
```powershell
python -c "from selenium import webdriver; d=webdriver.Chrome(); d.get('https://automationexercise.com/login'); input('Login page normal? Press Enter'); d.quit()"
```

## 3. Run
```powershell
python run_tests.py                       # all tests + HTML report
python run_tests.py test_login.py         # one module
python -m unittest tests.test_login -v    # plain unittest
$env:HEADLESS="true"; python run_tests.py # headless
$env:BROWSER="edge"; python run_tests.py  # Edge
```
Outputs: `reports/report.html`, `reports/screenshots/*.png` (failures), `reports/execution.log`.
Exit code 0 = all passed, 1 = something failed.

## 4. Folder guide
| Path | Why |
|---|---|
| config/config.py | URL, timeout, browser, headless; env-var settings |
| pages/ | Page Objects: locators + actions only (no assertions). base_page.py has waits, ad removal, JS-click fallback |
| tests/ | Test cases (assertions only). base_test.py = setup, screenshot on failure, delete created accounts |
| utils/ | driver_factory, screenshots, logger, data_reader (Excel) |
| test_data/ | AutomationExercise_Test_Cases.xlsx (51 manual cases, 34 marked Automated), test_data.xlsx (data-driven inputs) |
| run_tests.py | Custom runner (unittest.TextTestResult) + self-contained HTML report |
| .github/workflows/tests.yml | Optional headless CI run (manual trigger) |

## 5. Design decisions
- **Explicit waits only**, no `time.sleep()`.
- **Ads**: `remove_ads()` deletes ad iframes/vignette overlays; `click()` falls back to JS click if intercepted.
- **Independent tests**: each test registers its own user (timestamp email) and deletes it afterwards.
- **Screenshot hook** overrides `run()` and compares failure counts, which works on Python 3.10-3.13 (no private unittest internals).
- Data-driven: LOG_003 (InvalidLogin sheet) and PROD_005 (Search sheet) read Excel via `subTest`.

## 6. Push to GitHub
```powershell
git init
git add .
git commit -m "Initial commit: AutomationExercise Selenium framework"
git branch -M main
git remote add origin https://github.com/<your-username>/AutomationExercise_Selenium.git
git push -u origin main
```
(Create the empty repo on github.com first.)

## 7. Resume / interview wording (only after you run it and it works)
"Built a Selenium 4 + Python UI automation framework (unittest, Page Object Model) for an e-commerce site with 34 automated scenarios (signup, login, search, cart, checkout, contact, navigation), Excel-driven test data, custom HTML report generator, failure screenshots, logging and 51 documented manual test cases."
Don't claim CI, cross-browser results or pass rates unless you actually ran them. Edge support exists in the code; the GitHub Action is only a manual headless Chrome job.

## 8. Likely interview questions
1. **Why POM?** Locators in one place; tests stay readable; a UI change = one fix.
2. **Why unittest not pytest?** Built in, no dependency, fine for this scope; I know pytest differences (fixtures, parametrize).
3. **Explicit vs implicit wait?** Explicit waits for a specific condition on an element; implicit is global and mixing them causes unpredictable delays.
4. **Why no time.sleep?** Slow and flaky; waits end as soon as the condition is true.
5. **How did you handle ads/overlays?** JS removal of ad iframes + JS-click fallback on ClickInterceptedException.
6. **How are tests independent?** Each creates its own unique user and deletes it in cleanup.
7. **How does the screenshot on failure work?** `run()` is wrapped; if failure/error count increased, a screenshot is saved before `driver.quit()`.
8. **How is the HTML report built?** Subclass of `TextTestResult` records status/time/errors per test; run_tests.py renders HTML.
9. **Where are assertions and why?** Only in tests; page classes return data, so pages stay reusable.
10. **What would you improve?** Retry for flaky elements, parallel runs, CI schedule, API-based test setup to speed up registration.

## 9. Known limitations
Ads can still occasionally block clicks; locators unverified live (see top); the site is shared/public so data or layout can change; registration per test makes the suite slower; invoice download and review/recommended-item flows are manual-only.
