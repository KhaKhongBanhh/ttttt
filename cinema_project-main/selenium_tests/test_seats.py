"""Seat Management test cases."""
import time
from selenium.webdriver.common.by import By
from config import BASE_URL, TESTER_NAME
from helpers import api_get, api_post, api_delete, api_patch, api_put, wait_for_page

GROUP = "3. Seat Management"


def tc(id, inp, exp_ui, exp_db, act_ui, act_db, rollback, result, note):
    return {"group": GROUP, "id": id, "input": inp, "expected_ui": exp_ui, "expected_db": exp_db,
            "actual_ui": act_ui, "actual_db": act_db, "rollback": rollback, "result": result,
            "note": note, "tester": TESTER_NAME}


def run_seat_tests(driver, token):
    results = []

    # Get a valid room_id first
    code, data = api_get("/rooms", token)
    rooms = []
    if code == 200:
        rooms = data.get("data", {}).get("data", []) or data.get("data", [])
        if isinstance(rooms, dict):
            rooms = rooms.get("data", [])
    room_id = rooms[0]["id"] if rooms else None

    # TC-SEAT-01: View seat list page
    try:
        driver.get(f"{BASE_URL}/admin/seats")
        time.sleep(3)
        found = wait_for_page(driver, "Quản lý Ghế ngồi", 8)
        results.append(tc("TC-SEAT-01", "Navigate to /admin/seats", "Seat page loads",
                          "GET /seats returns 200",
                          "Page loaded" if found else "Page failed",
                          f"API {code}", "N/A",
                          "Pass" if found else "Fail",
                          "FE: SeatsPage.jsx L183 | BE: seat/transport/rest/api.go"))
    except Exception as e:
        results.append(tc("TC-SEAT-01", "/admin/seats", "Loads", "200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-02: Create seat via API
    created_id = None
    try:
        if room_id:
            seat_data = {"room_id": room_id, "seat_number": "99", "row_number": "Z", "seat_type": "REGULAR"}
            code, resp = api_post("/seats", token, seat_data)
            created_id = resp.get("data", {}).get("id") if code in (200, 201) else None
            results.append(tc("TC-SEAT-02", f"Create seat: Z99 in room, type=REGULAR",
                              "Seat created", "POST /seats returns 200",
                              "Created" if created_id else "Failed",
                              f"API {code}, id={created_id}", f"Delete seat" if created_id else "N/A",
                              "Pass" if code in (200, 201) else "Fail",
                              "FE: SeatFormPage.jsx L70-L107 | BE: seat/business/business.go CreateSeat"))
        else:
            results.append(tc("TC-SEAT-02", "Create seat", "Created", "200", "No room available", "N/A", "N/A", "Fail", "No room"))
    except Exception as e:
        results.append(tc("TC-SEAT-02", "Create seat", "Created", "200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-03: Create duplicate seat position (should fail)
    try:
        if room_id:
            dup_data = {"room_id": room_id, "seat_number": "01", "row_number": "A", "seat_type": "REGULAR"}
            code, resp = api_post("/seats", token, dup_data)
            results.append(tc("TC-SEAT-03", "Create seat: A01 (duplicate position)",
                              "Error: seat exists", "POST returns 400/409",
                              "Rejected" if code >= 400 else "Accepted duplicate (BUG)",
                              f"API {code}: {str(resp.get('message',''))[:40]}", "N/A",
                              "Pass" if code >= 400 else "Fail",
                              "BE: seat/business/business.go CreateSeat - ExistsBySeatPosition"))
        else:
            results.append(tc("TC-SEAT-03", "Dup seat", "Error", "400", "No room", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-SEAT-03", "Dup seat", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-04: Create seat with empty row_number (validation)
    try:
        if room_id:
            bad_data = {"room_id": room_id, "seat_number": "01", "row_number": "", "seat_type": "REGULAR"}
            code, resp = api_post("/seats", token, bad_data)
            results.append(tc("TC-SEAT-04", "Create seat: row_number='' (empty)",
                              "Error: row required", "POST returns 400",
                              "Rejected" if code >= 400 else "Accepted empty row (BUG)",
                              f"API {code}", "N/A",
                              "Pass" if code >= 400 else "Fail",
                              "BE: seat/entity/seat.go IsValid() rowNumber != ''"))
        else:
            results.append(tc("TC-SEAT-04", "Empty row", "Error", "400", "No room", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-SEAT-04", "Empty row", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-05: Filter seats by room in UI
    try:
        if room_id:
            code, data = api_get(f"/seats?room_id={room_id}&size=10", token)
            has_seats = code == 200
            results.append(tc("TC-SEAT-05", f"Filter seats by room_id",
                              "Seats for room shown", "GET /seats?room_id=X returns 200",
                              "Filtered results available" if has_seats else "No results",
                              f"API {code}", "N/A",
                              "Pass" if has_seats else "Fail",
                              "FE: SeatsPage.jsx L28-L53 | BE: seat/transport/rest/api.go"))
        else:
            results.append(tc("TC-SEAT-05", "Filter seats", "Filtered", "200", "No room", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-SEAT-05", "Filter", "Filtered", "200",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-06: View seat detail
    try:
        if created_id:
            code, data = api_get(f"/seats/{created_id}", token)
            seat = data.get("data", {})
            results.append(tc("TC-SEAT-06", f"GET /seats/{created_id[:8]}...",
                              "Seat detail returned", "API returns seat data",
                              f"row={seat.get('row_number')}, num={seat.get('seat_number')}",
                              f"API {code}", "N/A",
                              "Pass" if code == 200 else "Fail",
                              "BE: seat/business/business.go GetSeatById"))
        else:
            results.append(tc("TC-SEAT-06", "Seat detail", "Detail", "200", "No seat", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-SEAT-06", "Detail", "Detail", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-07: Update seat status
    try:
        if created_id:
            code, resp = api_patch(f"/seats/{created_id}/status", token, {"status": "MAINTENANCE"})
            code2, check = api_get(f"/seats/{created_id}", token)
            status = check.get("data", {}).get("status", "")
            results.append(tc("TC-SEAT-07", "Change status AVAILABLE->MAINTENANCE",
                              "Status updated", "PATCH returns 200",
                              "Updated", f"API {code}, status={status}",
                              "Revert to AVAILABLE",
                              "Pass" if code == 200 and status == "MAINTENANCE" else "Fail",
                              "BE: seat/business/business.go UpdateSeatStatus"))
        else:
            results.append(tc("TC-SEAT-07", "Status", "Updated", "200", "No seat", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-SEAT-07", "Status", "Updated", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-08: Navigate create seat form
    try:
        driver.get(f"{BASE_URL}/admin/seats/new")
        time.sleep(2)
        found = wait_for_page(driver, "Thêm ghế ngồi mới", 5)
        has_field = len(driver.find_elements(By.ID, "seat_number")) > 0
        results.append(tc("TC-SEAT-08", "Navigate to /admin/seats/new", "Form loads",
                          "N/A (UI only)",
                          f"Form loaded={found}, field={has_field}", "N/A", "N/A",
                          "Pass" if found and has_field else "Fail",
                          "FE: SeatFormPage.jsx L127-L307"))
    except Exception as e:
        results.append(tc("TC-SEAT-08", "Seat form", "Form loads", "N/A",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-09: Create seat with missing room_id (validation)
    try:
        bad_data = {"room_id": "", "seat_number": "01", "row_number": "A", "seat_type": "VIP"}
        code, resp = api_post("/seats", token, bad_data)
        results.append(tc("TC-SEAT-09", "Create seat: room_id='' (empty)",
                          "Error: room required", "POST returns 400",
                          "Rejected" if code >= 400 else "Accepted empty room_id (BUG)",
                          f"API {code}", "N/A",
                          "Pass" if code >= 400 else "Fail",
                          "BE: seat/entity/seat.go IsValid() roomId check"))
    except Exception as e:
        results.append(tc("TC-SEAT-09", "No room_id", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-SEAT-10: Delete seat
    try:
        if created_id:
            code, _ = api_delete(f"/seats/{created_id}", token)
            results.append(tc("TC-SEAT-10", f"Delete seat Z99",
                              "Seat removed", "DELETE returns 200",
                              "Deleted", f"DELETE {code}", "N/A",
                              "Pass" if code == 200 else "Fail",
                              "BE: seat/business/business.go DeleteSeat"))
            created_id = None
        else:
            results.append(tc("TC-SEAT-10", "Delete seat", "Removed", "200", "No seat", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-SEAT-10", "Delete", "Removed", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    if created_id:
        api_delete(f"/seats/{created_id}", token)

    print(f"  -> Seat tests done: {sum(1 for r in results if r['result']=='Pass')}/{len(results)} passed")
    return results
