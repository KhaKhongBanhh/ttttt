"""Configuration for Selenium tests."""

BASE_URL = "http://localhost"
API_URL = "http://localhost/api/v1"
ADMIN_EMAIL = "admin@cinema.com"
ADMIN_PASSWORD = "password"
TESTER_NAME = "Duc"
WAIT_TIMEOUT = 10
IMPLICIT_WAIT = 5

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "cinema_app",
    "user": "postgres",
    "password": "postgres",
}
