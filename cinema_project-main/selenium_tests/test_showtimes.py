"""Showtime Management test cases."""
import time
from datetime import datetime, timedelta
from selenium.webdriver.common.by import By
from config import BASE_URL, TESTER_NAME
from helpers import api_get, api_post, api_delete, api_patch, wait_for_page

GROUP = "4. Showtime Management"


def tc(id, inp, exp_ui, exp_db, act_ui, act_db, rollback, result, note):
    return {"group": GROUP, "id": id, "input": inp, "expected_ui": exp_ui, "expected_db": exp_db,
            "actual_ui": act_ui, "actual_db": act_db, "rollback": rollback, "result": result,
            "note": note, "tester": TESTER_NAME}


def run_showtime_tests(driver, token):
    results = []

    # Get valid movie_id and room_id
    _, mdata = api_get("/movies?status=SHOWING", token)
    movies = mdata.get("data", {}).get("movies", [])
    movie_id = movies[0]["id"] if movies else None
    movie_dur = movies[0].get("duration", 120) if movies else 120

    _, rdata = api_get("/rooms", token)
    rooms_raw = rdata.get("data", {})
    rooms = rooms_raw.get("data", []) if isinstance(rooms_raw, dict) else []
    active_rooms = [r for r in rooms if r.get("status") == "ACTIVE"]
    room_id = active_rooms[0]["id"] if active_rooms else None

    # TC-ST-01: View showtime list
    try:
        driver.get(f"{BASE_URL}/admin/showtimes")
        time.sleep(3)
        found = wait_for_page(driver, "Quản lý Lịch chiếu", 8)
        code, _ = api_get("/showtimes", token)
        results.append(tc("TC-ST-01", "Navigate to /admin/showtimes", "Showtime list loads",
                          "GET /showtimes returns 200",
                          "Page loaded" if found else "Failed",
                          f"API {code}", "N/A",
                          "Pass" if found and code == 200 else "Fail",
                          "FE: ShowtimesPage.jsx L211 | BE: showtime/transport/rest/api.go"))
    except Exception as e:
        results.append(tc("TC-ST-01", "/admin/showtimes", "Loads", "200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-02: Create showtime via API (future time)
    created_id = None
    try:
        if movie_id and room_id:
            future = datetime.now() + timedelta(days=30)
            start = future.replace(hour=14, minute=0, second=0, microsecond=0)
            end = start + timedelta(minutes=movie_dur + 15)
            st_data = {
                "movie_id": movie_id, "room_id": room_id,
                "start_time": start.isoformat() + "Z",
                "end_time": end.isoformat() + "Z",
                "format": "2D", "base_price": 80000
            }
            code, resp = api_post("/showtimes", token, st_data)
            created_id = resp.get("data", {}).get("id") if code in (200, 201) else None
            results.append(tc("TC-ST-02",
                              f"Create showtime: movie+room, {start.strftime('%Y-%m-%d %H:%M')}",
                              "Showtime created", "POST returns 200",
                              "Created" if created_id else f"Failed: {str(resp.get('message',''))[:40]}",
                              f"API {code}, id={created_id}",
                              f"Delete showtime" if created_id else "N/A",
                              "Pass" if code in (200, 201) else "Fail",
                              "FE: ShowtimeFormPage.jsx L182-L267 | BE: showtime/business/business.go CreateShowtime"))
        else:
            results.append(tc("TC-ST-02", "Create showtime", "Created", "200",
                              f"No movie({bool(movie_id)}) or room({bool(room_id)})", "N/A", "N/A", "Fail", "No data"))
    except Exception as e:
        results.append(tc("TC-ST-02", "Create showtime", "Created", "200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-03: Create showtime in the past (should fail)
    try:
        if movie_id and room_id:
            past = datetime.now() - timedelta(days=1)
            past_start = past.replace(hour=10, minute=0)
            past_end = past_start + timedelta(minutes=150)
            st_data = {
                "movie_id": movie_id, "room_id": room_id,
                "start_time": past_start.isoformat() + "Z",
                "end_time": past_end.isoformat() + "Z",
                "format": "2D", "base_price": 80000
            }
            code, resp = api_post("/showtimes", token, st_data)
            results.append(tc("TC-ST-03", "Create showtime in the past",
                              "Error: cannot create past showtime", "POST returns 400",
                              "Rejected" if code >= 400 else "Accepted past showtime (BUG)",
                              f"API {code}: {str(resp.get('message',''))[:40]}", "N/A",
                              "Pass" if code >= 400 else "Fail",
                              "BE: showtime/business/business.go CreateShowtime - past check"))
        else:
            results.append(tc("TC-ST-03", "Past showtime", "Error", "400", "No data", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-ST-03", "Past showtime", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-04: Create showtime with base_price=0 (validation)
    try:
        if movie_id and room_id:
            future = datetime.now() + timedelta(days=31)
            start = future.replace(hour=20, minute=0, second=0, microsecond=0)
            end = start + timedelta(minutes=150)
            st_data = {
                "movie_id": movie_id, "room_id": room_id,
                "start_time": start.isoformat() + "Z",
                "end_time": end.isoformat() + "Z",
                "format": "2D", "base_price": 0
            }
            code, resp = api_post("/showtimes", token, st_data)
            if code in (200, 201):
                tid = resp.get("data", {}).get("id")
                if tid:
                    api_delete(f"/showtimes/{tid}", token)
            results.append(tc("TC-ST-04", "Create showtime: base_price=0",
                              "Error: price must be > 0", "POST returns 400",
                              "Rejected" if code >= 400 else "Accepted zero price (BUG)",
                              f"API {code}", "Cleaned up" if code < 400 else "N/A",
                              "Pass" if code >= 400 else "Fail",
                              "BE: showtime/entity/showtime.go IsValid() basePrice > 0"))
        else:
            results.append(tc("TC-ST-04", "price=0", "Error", "400", "No data", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-ST-04", "price=0", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-05: Create showtime with end_time before start_time
    try:
        if movie_id and room_id:
            future = datetime.now() + timedelta(days=32)
            start = future.replace(hour=18, minute=0, second=0, microsecond=0)
            end = start - timedelta(minutes=60)
            st_data = {
                "movie_id": movie_id, "room_id": room_id,
                "start_time": start.isoformat() + "Z",
                "end_time": end.isoformat() + "Z",
                "format": "3D", "base_price": 90000
            }
            code, resp = api_post("/showtimes", token, st_data)
            results.append(tc("TC-ST-05", "Create showtime: end_time < start_time",
                              "Error: invalid time range", "POST returns 400",
                              "Rejected" if code >= 400 else "Accepted invalid time (BUG)",
                              f"API {code}", "N/A",
                              "Pass" if code >= 400 else "Fail",
                              "BE: showtime/entity/showtime.go IsValid() time range"))
        else:
            results.append(tc("TC-ST-05", "Bad time", "Error", "400", "No data", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-ST-05", "Bad time", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-06: View showtime detail
    try:
        if created_id:
            code, data = api_get(f"/showtimes/{created_id}", token)
            st = data.get("data", {})
            results.append(tc("TC-ST-06", f"GET /showtimes/{created_id[:8]}...",
                              "Showtime detail returned", "API returns 200",
                              f"format={st.get('format')}, price={st.get('base_price')}",
                              f"API {code}", "N/A",
                              "Pass" if code == 200 else "Fail",
                              "BE: showtime/business/business.go GetShowtimeById"))
        else:
            code, data = api_get("/showtimes?page=1&size=1", token)
            sts = data.get("data", {}).get("data", [])
            if sts:
                sid = sts[0]["id"]
                code2, _ = api_get(f"/showtimes/{sid}", token)
                results.append(tc("TC-ST-06", "View first showtime", "Detail", "200",
                                  "OK" if code2 == 200 else "Failed", f"API {code2}", "N/A",
                                  "Pass" if code2 == 200 else "Fail", "BE: showtime/business/business.go"))
            else:
                results.append(tc("TC-ST-06", "View detail", "Detail", "200", "No showtimes", "N/A", "N/A", "Fail", "No data"))
    except Exception as e:
        results.append(tc("TC-ST-06", "Detail", "Detail", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-07: Navigate create showtime form
    try:
        driver.get(f"{BASE_URL}/admin/showtimes/new")
        time.sleep(2)
        found = wait_for_page(driver, "Tạo lịch chiếu mới", 5)
        has_movie = len(driver.find_elements(By.ID, "movie_id")) > 0
        has_room = len(driver.find_elements(By.ID, "room_id")) > 0
        results.append(tc("TC-ST-07", "Navigate to /admin/showtimes/new",
                          "Form loads with movie/room selectors", "N/A (UI only)",
                          f"Form={found}, movie_select={has_movie}, room_select={has_room}",
                          "N/A", "N/A",
                          "Pass" if found and has_movie and has_room else "Fail",
                          "FE: ShowtimeFormPage.jsx L326-L618"))
    except Exception as e:
        results.append(tc("TC-ST-07", "Showtime form", "Form loads", "N/A",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-08: Create time-conflicting showtime (should fail)
    try:
        if created_id and movie_id and room_id:
            code_get, st_data = api_get(f"/showtimes/{created_id}", token)
            if code_get == 200:
                orig = st_data.get("data", {})
                conflict_data = {
                    "movie_id": movie_id, "room_id": room_id,
                    "start_time": orig.get("start_time"),
                    "end_time": orig.get("end_time"),
                    "format": "2D", "base_price": 90000
                }
                code, resp = api_post("/showtimes", token, conflict_data)
                if code in (200, 201):
                    cid = resp.get("data", {}).get("id")
                    if cid:
                        api_delete(f"/showtimes/{cid}", token)
                results.append(tc("TC-ST-08", "Create conflicting showtime (same room+time)",
                                  "Error: time conflict", "POST returns 400/409",
                                  "Rejected" if code >= 400 else "Accepted conflict (BUG)",
                                  f"API {code}", "Cleaned up" if code < 400 else "N/A",
                                  "Pass" if code >= 400 else "Fail",
                                  "BE: showtime/business/business.go CheckTimeConflict"))
            else:
                results.append(tc("TC-ST-08", "Conflict", "Error", "400", "Cannot get original", "N/A", "N/A", "Fail", "Setup"))
        else:
            results.append(tc("TC-ST-08", "Conflict", "Error", "400", "No showtime to conflict", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-ST-08", "Conflict", "Error", "400", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-09: Filter showtimes by status
    try:
        code, data = api_get("/showtimes?status=SCHEDULED", token)
        results.append(tc("TC-ST-09", "Filter: status=SCHEDULED",
                          "Only SCHEDULED showtimes shown", "GET returns filtered data",
                          "Filtered results received",
                          f"API {code}", "N/A",
                          "Pass" if code == 200 else "Fail",
                          "FE: ShowtimesPage.jsx L334-L348 | BE: showtime/transport/rest/api.go"))
    except Exception as e:
        results.append(tc("TC-ST-09", "Filter status", "Filtered", "200",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ST-10: Delete showtime + cleanup
    try:
        if created_id:
            code, _ = api_delete(f"/showtimes/{created_id}", token)
            results.append(tc("TC-ST-10", f"Delete showtime",
                              "Showtime removed", "DELETE returns 200",
                              "Deleted", f"DELETE {code}", "N/A",
                              "Pass" if code == 200 else "Fail",
                              "BE: showtime/business/business.go DeleteShowtime"))
            created_id = None
        else:
            results.append(tc("TC-ST-10", "Delete showtime", "Removed", "200", "No showtime", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-ST-10", "Delete", "Removed", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    if created_id:
        api_delete(f"/showtimes/{created_id}", token)

    print(f"  -> Showtime tests done: {sum(1 for r in results if r['result']=='Pass')}/{len(results)} passed")
    return results
