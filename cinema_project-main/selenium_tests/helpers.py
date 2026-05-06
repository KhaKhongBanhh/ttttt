"""Helper utilities for Selenium tests."""
import time
import requests
import psycopg2
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import API_URL, DB_CONFIG, WAIT_TIMEOUT


def api_login(email, password):
    """Login via API and return token."""
    try:
        r = requests.post(f"{API_URL}/auth/admin/login", json={"email": email, "password": password}, timeout=10)
        if r.status_code == 200:
            return r.json().get("token")
    except Exception:
        pass
    return None


def api_get(endpoint, token):
    """GET request to API."""
    try:
        r = requests.get(f"{API_URL}{endpoint}", headers={"Authorization": f"Bearer {token}"}, timeout=10)
        return r.status_code, r.json()
    except Exception as e:
        return 0, {"error": str(e)}


def api_post(endpoint, token, data):
    try:
        r = requests.post(f"{API_URL}{endpoint}", headers={"Authorization": f"Bearer {token}"}, json=data, timeout=10)
        return r.status_code, r.json()
    except Exception as e:
        return 0, {"error": str(e)}


def api_put(endpoint, token, data):
    try:
        r = requests.put(f"{API_URL}{endpoint}", headers={"Authorization": f"Bearer {token}"}, json=data, timeout=10)
        return r.status_code, r.json()
    except Exception as e:
        return 0, {"error": str(e)}


def api_delete(endpoint, token):
    try:
        r = requests.delete(f"{API_URL}{endpoint}", headers={"Authorization": f"Bearer {token}"}, timeout=10)
        return r.status_code, r.json() if r.text else {}
    except Exception as e:
        return 0, {"error": str(e)}


def api_patch(endpoint, token, data):
    try:
        r = requests.patch(f"{API_URL}{endpoint}", headers={"Authorization": f"Bearer {token}"}, json=data, timeout=10)
        return r.status_code, r.json()
    except Exception as e:
        return 0, {"error": str(e)}


def db_query(query, params=None):
    """Execute a DB query and return results."""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute(query, params)
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    except Exception as e:
        return f"DB Error: {e}"


def db_count(table, where="1=1"):
    """Count rows in a table."""
    rows = db_query(f"SELECT COUNT(*) FROM {table} WHERE {where}")
    if isinstance(rows, list) and rows:
        return rows[0][0]
    return -1


def selenium_login(driver, email, password, base_url):
    """Login via Selenium browser."""
    driver.get(f"{base_url}/admin/login")
    time.sleep(2)
    try:
        email_input = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_element_located((By.ID, "email"))
        )
        email_input.clear()
        email_input.send_keys(email)
        pwd_input = driver.find_element(By.ID, "password")
        pwd_input.clear()
        pwd_input.send_keys(password)
        submit = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit.click()
        time.sleep(3)
        return True
    except Exception:
        return False


def wait_for_page(driver, text, timeout=WAIT_TIMEOUT):
    """Wait until page contains text."""
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: text in d.page_source
        )
        return True
    except Exception:
        return False


def check_element_exists(driver, by, value, timeout=5):
    """Check if element exists."""
    try:
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )
        return True
    except Exception:
        return False
