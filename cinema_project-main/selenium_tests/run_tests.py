"""Main test runner - executes all test modules and generates report."""
import sys, os, time, datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config import BASE_URL, ADMIN_EMAIL, ADMIN_PASSWORD, TESTER_NAME
from helpers import api_login, selenium_login
from test_movies import run_movie_tests
from test_rooms import run_room_tests
from test_seats import run_seat_tests
from test_showtimes import run_showtime_tests


def setup_driver():
    opts = Options()
    opts.add_argument("--start-maximized")
    opts.add_argument("--disable-notifications")
    opts.add_experimental_option("excludeSwitches", ["enable-logging"])
    svc = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=svc, options=opts)


def generate_report(results):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total = len(results)
    passed = sum(1 for r in results if r["result"] == "Pass")
    failed = total - passed

    lines = [
        f"# System Test Report - Cinema Management",
        f"",
        f"| **Project** | Cinema Booking System |",
        f"|---|---|",
        f"| **Function** | Admin manages Movies, Rooms, Seats, Showtimes |",
        f"| **Tool** | Selenium WebDriver (Python) |",
        f"| **Date** | {now} |",
        f"",
        f"| Number of test cases | Pass | Fail | NA |",
        f"|---|---|---|---|",
        f"| {total} | {passed} | {failed} | 0 |",
        f"",
        f"| Group | ID Test Case | Input data | Expected result (UI) | Expected result (Database) | Actual result (UI) | Actual result (Database) | Rollback | Result | Note | Tester |",
        f"|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in results:
        color = "Pass" if r["result"] == "Pass" else "Fail"
        lines.append(
            f"| {r['group']} | {r['id']} | {r['input']} | {r['expected_ui']} | {r['expected_db']} | {r['actual_ui']} | {r['actual_db']} | {r['rollback']} | {color} | {r['note']} | {r['tester']} |"
        )
    return "\n".join(lines)


def main():
    print("=" * 60)
    print("  CINEMA SYSTEM TEST - SELENIUM AUTOMATION")
    print("=" * 60)

    # Get API token
    print("\n[1/6] Logging in via API...")
    token = api_login(ADMIN_EMAIL, ADMIN_PASSWORD)
    if not token:
        print("FATAL: Cannot login via API. Is the system running?")
        sys.exit(1)
    print("  -> API login OK")

    # Setup browser
    print("[2/6] Setting up Chrome browser...")
    driver = setup_driver()
    driver.implicitly_wait(5)

    # Selenium login
    print("[3/6] Logging in via browser...")
    if not selenium_login(driver, ADMIN_EMAIL, ADMIN_PASSWORD, BASE_URL):
        print("FATAL: Browser login failed")
        driver.quit()
        sys.exit(1)
    print("  -> Browser login OK")

    all_results = []

    # Run tests
    print("[4/6] Running Movie tests...")
    all_results.extend(run_movie_tests(driver, token))

    print("[5/6] Running Room tests...")
    all_results.extend(run_room_tests(driver, token))

    print("[5/6] Running Seat tests...")
    all_results.extend(run_seat_tests(driver, token))

    print("[6/6] Running Showtime tests...")
    all_results.extend(run_showtime_tests(driver, token))

    driver.quit()

    # Generate report
    report = generate_report(all_results)
    report_path = os.path.join(os.path.dirname(__file__), "..", "System_Test_Report.md")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)

    passed = sum(1 for r in all_results if r["result"] == "Pass")
    failed = len(all_results) - passed
    print(f"\n{'=' * 60}")
    print(f"  RESULTS: {passed} Pass / {failed} Fail / {len(all_results)} Total")
    print(f"  Report saved to: {os.path.abspath(report_path)}")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
