"""Movie Management test cases."""
import time
from selenium.webdriver.common.by import By
from config import BASE_URL, TESTER_NAME
from helpers import api_get, api_post, api_delete, api_patch, wait_for_page, check_element_exists

GROUP = "1. Movie Management"


def tc(id, inp, exp_ui, exp_db, act_ui, act_db, rollback, result, note):
    return {"group": GROUP, "id": id, "input": inp, "expected_ui": exp_ui, "expected_db": exp_db,
            "actual_ui": act_ui, "actual_db": act_db, "rollback": rollback, "result": result,
            "note": note, "tester": TESTER_NAME}


def run_movie_tests(driver, token):
    results = []

    # TC-MOV-01: View movie list page
    try:
        driver.get(f"{BASE_URL}/admin/movies")
        time.sleep(3)
        found = wait_for_page(driver, "Quản lý phim", 8)
        code, data = api_get("/movies", token)
        db_ok = code == 200 and "data" in data
        results.append(tc("TC-MOV-01", "Navigate to /admin/movies", "Movie list page loads with title",
                          "GET /movies returns 200", 
                          "Page loaded, title visible" if found else "Page failed to load",
                          f"API {code}, data present={db_ok}", "N/A",
                          "Pass" if found and db_ok else "Fail",
                          "FE: MoviesPage.jsx L80 | BE: movie/transport/rest/api.go"))
    except Exception as e:
        results.append(tc("TC-MOV-01", "Navigate to /admin/movies", "Movie list loads", "API 200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception during test"))

    # TC-MOV-02: Search movies
    try:
        driver.get(f"{BASE_URL}/admin/movies")
        time.sleep(2)
        search_input = driver.find_element(By.CSS_SELECTOR, "input[placeholder*='Tìm kiếm']")
        search_input.clear()
        search_input.send_keys("Avengers")
        submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit_btn.click()
        time.sleep(2)
        found = "Avengers" in driver.page_source
        code, data = api_get("/movies?search=Avengers", token)
        db_ok = code == 200
        results.append(tc("TC-MOV-02", "Search: 'Avengers'", "Shows matching movies",
                          "GET /movies?search=Avengers returns results",
                          "Search results displayed" if found else "No results shown",
                          f"API {code}", "N/A",
                          "Pass" if found and db_ok else "Fail",
                          "FE: MoviesPage.jsx L92-L122 | BE: movie/business/business.go"))
    except Exception as e:
        results.append(tc("TC-MOV-02", "Search: 'Avengers'", "Shows results", "API 200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-03: Create movie via API + verify UI
    created_id = None
    try:
        movie_data = {"title": "Selenium Test Movie", "duration": 120, "director": "Test Director",
                      "cast": "Actor A, Actor B", "status": "UPCOMING",
                      "description": "Auto test movie", "poster_url": "", "trailer_url": ""}
        code, resp = api_post("/movies", token, movie_data)
        created_id = resp.get("data", {}).get("id") if code in (200, 201) else None
        driver.get(f"{BASE_URL}/admin/movies")
        time.sleep(3)
        ui_found = "Selenium Test Movie" in driver.page_source
        results.append(tc("TC-MOV-03", "Create movie: title='Selenium Test Movie', duration=120",
                          "Movie appears in list", "POST /movies returns 200/201",
                          "Movie visible in list" if ui_found else "Movie not found in UI",
                          f"API {code}, id={created_id}", f"Delete movie {created_id}" if created_id else "N/A",
                          "Pass" if code in (200, 201) and ui_found else "Fail",
                          "FE: MovieFormPage.jsx L98-L134 | BE: movie/business/business.go L CreateMovie"))
    except Exception as e:
        results.append(tc("TC-MOV-03", "Create movie", "Movie in list", "API 200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-04: Create movie with empty title (validation fail - expected Fail)
    try:
        bad_data = {"title": "", "duration": 120}
        code, resp = api_post("/movies", token, bad_data)
        ui_msg = "API rejected empty title" if code >= 400 else "API accepted empty title (unexpected)"
        results.append(tc("TC-MOV-04", "Create movie: title='' (empty)", "Error message shown",
                          "POST /movies returns 400", ui_msg,
                          f"API {code}: {str(resp.get('message',''))[:40]}", "N/A",
                          "Pass" if code >= 400 else "Fail",
                          "FE: MovieFormPage.jsx L102 | BE: movie/entity/movie.go IsValid()"))
    except Exception as e:
        results.append(tc("TC-MOV-04", "Empty title", "Error", "400",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-05: Create movie with duration=0 (validation fail)
    try:
        bad_data = {"title": "Zero Duration Movie", "duration": 0}
        code, resp = api_post("/movies", token, bad_data)
        results.append(tc("TC-MOV-05", "Create movie: duration=0", "Error: duration must be > 0",
                          "POST returns 400", 
                          "Rejected" if code >= 400 else "Accepted (BUG)",
                          f"API {code}", "N/A",
                          "Pass" if code >= 400 else "Fail",
                          "BE: movie/entity/movie.go L IsValid() duration > 0"))
    except Exception as e:
        results.append(tc("TC-MOV-05", "duration=0", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-06: Create movie with negative duration (expected Fail to demonstrate bug)
    try:
        bad_data = {"title": "Negative Duration", "duration": -10}
        code, resp = api_post("/movies", token, bad_data)
        results.append(tc("TC-MOV-06", "Create movie: duration=-10", "Error: invalid duration",
                          "POST returns 400",
                          "Rejected" if code >= 400 else "Accepted negative duration (BUG)",
                          f"API {code}: {str(resp.get('message',''))[:40]}", 
                          "Delete if created" if code < 400 else "N/A",
                          "Pass" if code >= 400 else "Fail",
                          "BE: movie/entity/movie.go IsValid() - may not check negative"))
    except Exception as e:
        results.append(tc("TC-MOV-06", "duration=-10", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-07: View movie detail
    try:
        if created_id:
            code, data = api_get(f"/movies/{created_id}", token)
            driver.get(f"{BASE_URL}/admin/movies/{created_id}")
            time.sleep(2)
            ui_ok = "Selenium Test Movie" in driver.page_source
            results.append(tc("TC-MOV-07", f"View movie ID={created_id[:8]}...",
                              "Movie detail page shown", "GET /movies/:id returns 200",
                              "Detail page loaded" if ui_ok else "Detail not shown",
                              f"API {code}", "N/A",
                              "Pass" if ui_ok and code == 200 else "Fail",
                              "FE: MovieDetailPage.jsx | BE: movie/business/business.go GetMovieById"))
        else:
            code, data = api_get("/movies", token)
            movies = data.get("data", {}).get("movies", [])
            if movies:
                mid = movies[0]["id"]
                driver.get(f"{BASE_URL}/admin/movies/{mid}")
                time.sleep(2)
                ui_ok = movies[0]["title"] in driver.page_source
                results.append(tc("TC-MOV-07", f"View first movie", "Detail shown", "API 200",
                                  "OK" if ui_ok else "Failed", f"API {code}", "N/A",
                                  "Pass" if ui_ok else "Fail", "FE: MovieDetailPage.jsx"))
            else:
                results.append(tc("TC-MOV-07", "View movie", "Detail", "200", "No movies", "N/A", "N/A", "Fail", "No data"))
    except Exception as e:
        results.append(tc("TC-MOV-07", "View detail", "Detail shown", "200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-08: Update movie status (UPCOMING -> SHOWING)
    try:
        if created_id:
            code, resp = api_patch(f"/movies/{created_id}/status", token, {"status": "SHOWING"})
            code2, check = api_get(f"/movies/{created_id}", token)
            actual_status = check.get("data", {}).get("status", "unknown")
            results.append(tc("TC-MOV-08", f"Change status UPCOMING->SHOWING",
                              "Status updated in UI", "PATCH returns 200, status=SHOWING",
                              "Status changed via API", f"API {code}, status={actual_status}",
                              "Revert to UPCOMING", 
                              "Pass" if code == 200 and actual_status == "SHOWING" else "Fail",
                              "BE: movie/business/business.go UpdateMovieStatus"))
        else:
            results.append(tc("TC-MOV-08", "Status change", "Updated", "200", "No movie to test", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-MOV-08", "Status", "Updated", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-09: Invalid status transition UPCOMING->ENDED (should fail)
    try:
        test_data = {"title": "Transition Test Movie", "duration": 90, "status": "UPCOMING"}
        code_c, resp_c = api_post("/movies", token, test_data)
        tid = resp_c.get("data", {}).get("id")
        if tid:
            code, resp = api_patch(f"/movies/{tid}/status", token, {"status": "ENDED"})
            results.append(tc("TC-MOV-09", "Status UPCOMING->ENDED (invalid)",
                              "Error: invalid transition", "PATCH returns 400",
                              "Rejected" if code >= 400 else "Accepted (BUG: should block UPCOMING->ENDED)",
                              f"API {code}", f"Delete {tid[:8]}",
                              "Pass" if code >= 400 else "Fail",
                              "BE: movie/entity/movie.go CanTransitionTo()"))
            api_delete(f"/movies/{tid}", token)
        else:
            results.append(tc("TC-MOV-09", "Invalid transition", "Error", "400", "Cannot create test movie", "N/A", "N/A", "Fail", "Setup failed"))
    except Exception as e:
        results.append(tc("TC-MOV-09", "Transition", "Error", "400", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-10: Delete movie + cleanup
    try:
        if created_id:
            code, resp = api_delete(f"/movies/{created_id}", token)
            code2, check = api_get(f"/movies/{created_id}", token)
            results.append(tc("TC-MOV-10", f"Delete movie {created_id[:8]}...",
                              "Movie removed from list", "DELETE returns 200, GET returns 404",
                              "Deleted via API", f"DELETE {code}, GET after={code2}",
                              "N/A (already deleted)",
                              "Pass" if code == 200 else "Fail",
                              "BE: movie/business/business.go DeleteMovie"))
            created_id = None
        else:
            results.append(tc("TC-MOV-10", "Delete movie", "Removed", "200", "No movie", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-MOV-10", "Delete", "Removed", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-MOV-11: Get genres list
    try:
        code, data = api_get("/movies/genres", token)
        has_genres = code == 200 and isinstance(data.get("data"), list)
        results.append(tc("TC-MOV-11", "GET /movies/genres", "Genres loaded",
                          "API returns list of genres",
                          "Genres available" if has_genres else "No genres",
                          f"API {code}, count={len(data.get('data', []))}", "N/A",
                          "Pass" if has_genres else "Fail",
                          "BE: movie/business/business.go GetGenres"))
    except Exception as e:
        results.append(tc("TC-MOV-11", "Genres", "List", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    print(f"  -> Movie tests done: {sum(1 for r in results if r['result']=='Pass')}/{len(results)} passed")
    return results
