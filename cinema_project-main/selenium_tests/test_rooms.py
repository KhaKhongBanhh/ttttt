"""Room Management test cases."""
import time
from selenium.webdriver.common.by import By
from config import BASE_URL, TESTER_NAME
from helpers import api_get, api_post, api_delete, api_patch, api_put, wait_for_page

GROUP = "2. Room Management"


def tc(id, inp, exp_ui, exp_db, act_ui, act_db, rollback, result, note):
    return {"group": GROUP, "id": id, "input": inp, "expected_ui": exp_ui, "expected_db": exp_db,
            "actual_ui": act_ui, "actual_db": act_db, "rollback": rollback, "result": result,
            "note": note, "tester": TESTER_NAME}


def run_room_tests(driver, token):
    results = []

    # TC-ROOM-01: View room list
    try:
        driver.get(f"{BASE_URL}/admin/rooms")
        time.sleep(3)
        found = wait_for_page(driver, "Quản lý Phòng chiếu", 8)
        code, data = api_get("/rooms", token)
        results.append(tc("TC-ROOM-01", "Navigate to /admin/rooms", "Room list page loads",
                          "GET /rooms returns 200",
                          "Page loaded" if found else "Page failed",
                          f"API {code}", "N/A",
                          "Pass" if found and code == 200 else "Fail",
                          "FE: RoomsPage.jsx L146 | BE: room/transport/rest/api.go"))
    except Exception as e:
        results.append(tc("TC-ROOM-01", "/admin/rooms", "List loads", "200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-ROOM-02: Create room via API
    created_id = None
    try:
        room_data = {"room_number": 999, "capacity": 50, "room_type": "STANDARD"}
        code, resp = api_post("/rooms", token, room_data)
        created_id = resp.get("data", {}).get("id") if code in (200, 201) else None
        driver.get(f"{BASE_URL}/admin/rooms")
        time.sleep(2)
        ui_found = "999" in driver.page_source
        results.append(tc("TC-ROOM-02", "Create room: number=999, capacity=50, type=STANDARD",
                          "Room 999 appears in list", "POST /rooms returns 200",
                          "Room visible" if ui_found else "Room not in UI",
                          f"API {code}, id={created_id}", f"Delete room {created_id}" if created_id else "N/A",
                          "Pass" if code in (200, 201) else "Fail",
                          "FE: RoomFormPage.jsx L54-L103 | BE: room/business/business.go CreateRoom"))
    except Exception as e:
        results.append(tc("TC-ROOM-02", "Create room 999", "In list", "200",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-ROOM-03: Create duplicate room number (should fail)
    try:
        dup_data = {"room_number": 1, "capacity": 100, "room_type": "VIP"}
        code, resp = api_post("/rooms", token, dup_data)
        results.append(tc("TC-ROOM-03", "Create room: number=1 (duplicate)", "Error: room exists",
                          "POST returns 400/409",
                          "Rejected" if code >= 400 else "Accepted duplicate (BUG)",
                          f"API {code}: {str(resp.get('message',''))[:40]}", "N/A",
                          "Pass" if code >= 400 else "Fail",
                          "BE: room/business/business.go CreateRoom - ExistsByRoomNumber"))
    except Exception as e:
        results.append(tc("TC-ROOM-03", "Duplicate room", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ROOM-04: Create room with capacity=0 (validation)
    try:
        bad_data = {"room_number": 998, "capacity": 0, "room_type": "STANDARD"}
        code, resp = api_post("/rooms", token, bad_data)
        results.append(tc("TC-ROOM-04", "Create room: capacity=0", "Error: capacity > 0",
                          "POST returns 400",
                          "Rejected" if code >= 400 else "Accepted zero capacity (BUG)",
                          f"API {code}", "Delete if created" if code < 400 else "N/A",
                          "Pass" if code >= 400 else "Fail",
                          "BE: room/entity/room.go IsValid() capacity > 0"))
    except Exception as e:
        results.append(tc("TC-ROOM-04", "capacity=0", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ROOM-05: Create room with room_number=0 (validation)
    try:
        bad_data = {"room_number": 0, "capacity": 100, "room_type": "STANDARD"}
        code, resp = api_post("/rooms", token, bad_data)
        results.append(tc("TC-ROOM-05", "Create room: room_number=0", "Error: room_number > 0",
                          "POST returns 400",
                          "Rejected" if code >= 400 else "Accepted room 0 (BUG)",
                          f"API {code}", "Delete if created" if code < 400 else "N/A",
                          "Pass" if code >= 400 else "Fail",
                          "BE: room/entity/room.go IsValid() roomNumber > 0"))
    except Exception as e:
        results.append(tc("TC-ROOM-05", "room_number=0", "Error", "400",
                          f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ROOM-06: Update room
    try:
        if created_id:
            upd = {"room_number": 999, "capacity": 75, "room_type": "VIP", "status": "ACTIVE"}
            code, resp = api_put(f"/rooms/{created_id}", token, upd)
            code2, check = api_get(f"/rooms/{created_id}", token)
            cap = check.get("data", {}).get("capacity", 0)
            results.append(tc("TC-ROOM-06", "Update room 999: capacity=75, type=VIP",
                              "Room updated", "PUT returns 200, capacity=75",
                              "Updated via API", f"API {code}, capacity={cap}",
                              "Revert", "Pass" if code == 200 and cap == 75 else "Fail",
                              "BE: room/business/business.go UpdateRoom"))
        else:
            results.append(tc("TC-ROOM-06", "Update room", "Updated", "200", "No room", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-ROOM-06", "Update room", "Updated", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ROOM-07: Update room status
    try:
        if created_id:
            code, resp = api_patch(f"/rooms/{created_id}/status", token, {"status": "MAINTENANCE"})
            code2, check = api_get(f"/rooms/{created_id}", token)
            status = check.get("data", {}).get("status", "")
            results.append(tc("TC-ROOM-07", "Change status ACTIVE->MAINTENANCE",
                              "Status badge changes", "PATCH returns 200",
                              "Status changed", f"API {code}, status={status}",
                              "Revert to ACTIVE", "Pass" if code == 200 and status == "MAINTENANCE" else "Fail",
                              "BE: room/business/business.go UpdateRoomStatus"))
            api_patch(f"/rooms/{created_id}/status", token, {"status": "ACTIVE"})
        else:
            results.append(tc("TC-ROOM-07", "Status change", "Updated", "200", "No room", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-ROOM-07", "Status", "Updated", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # TC-ROOM-08: Navigate create room form via UI
    try:
        driver.get(f"{BASE_URL}/admin/rooms/new")
        time.sleep(2)
        found = wait_for_page(driver, "Thêm phòng chiếu mới", 5)
        has_form = len(driver.find_elements(By.ID, "room_number")) > 0
        results.append(tc("TC-ROOM-08", "Navigate to /admin/rooms/new", "Create form loads with fields",
                          "N/A (UI only)",
                          f"Form loaded={found}, room_number field={has_form}", "N/A", "N/A",
                          "Pass" if found and has_form else "Fail",
                          "FE: RoomFormPage.jsx L123-L265"))
    except Exception as e:
        results.append(tc("TC-ROOM-08", "Room form", "Form loads", "N/A",
                          f"Error: {str(e)[:50]}", "N/A", "N/A", "Fail", "Exception"))

    # TC-ROOM-09: Delete room
    try:
        if created_id:
            code, _ = api_delete(f"/rooms/{created_id}", token)
            code2, _ = api_get(f"/rooms/{created_id}", token)
            results.append(tc("TC-ROOM-09", f"Delete room 999",
                              "Room removed", "DELETE returns 200",
                              "Deleted", f"DELETE {code}, GET after={code2}", "N/A",
                              "Pass" if code == 200 else "Fail",
                              "BE: room/business/business.go DeleteRoom"))
            created_id = None
        else:
            results.append(tc("TC-ROOM-09", "Delete room", "Removed", "200", "No room", "N/A", "N/A", "Fail", "Skipped"))
    except Exception as e:
        results.append(tc("TC-ROOM-09", "Delete", "Removed", "200", f"Error", "N/A", "N/A", "Fail", "Exception"))

    # Cleanup
    if created_id:
        api_delete(f"/rooms/{created_id}", token)

    print(f"  -> Room tests done: {sum(1 for r in results if r['result']=='Pass')}/{len(results)} passed")
    return results
