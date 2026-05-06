# API Test Report - Cinema Management System

| **Project** | Cinema Booking System |
|---|---|
| **Tool** | API Dog |
| **Date** | 2026-05-06 |

| Total test cases | Pass | Fail |
|---|---|---|
| 17 | 15 | 2 |

| Test ID | Feature | API Path | HTTP Method | Scenario | Input Data | Expected Status/Response | Actual Status/Response | DB Check | Rollback | Result | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| API-AUTH-01 | Authentication | `http://localhost:8000/api/v1/auth/admin/login` | POST | Login Success | `{"email":"admin@cinema.com","password":"password"}` | 200 OK (Token returned) | 200 OK | Verified | No | Pass | BE: `api-gateway/delivery/http/handler.go` |
| API-AUTH-02 | Authentication | `http://localhost:8000/api/v1/auth/admin/login` | POST | Wrong Password | `{"email":"admin@cinema.com","password":"wrongpass"}` | 401 Unauthorized | 401 Unauthorized | N/A | No | Pass | BE: `api-gateway/delivery/http/handler.go` |
| API-MOV-01 | Movie Management | `http://localhost:8000/api/v1/movies` | GET | Get Movie List | None | 200 OK (List of movies) | 200 OK | Verified | No | Pass | BE: `movie/transport/rest/api.go` |
| API-MOV-02 | Movie Management | `http://localhost:8000/api/v1/movies` | POST | Create Movie Success | `{"title":"API Dog Movie","duration":120,"status":"UPCOMING"}` | 200/201 OK | 201 Created | Verified | Yes | Pass | BE: `movie/business/business.go` L CreateMovie |
| API-MOV-03 | Movie Management | `http://localhost:8000/api/v1/movies` | POST | Create Movie - Empty Title | `{"title":"","duration":120}` | 400 Bad Request | 400 Bad Request | N/A | No | Pass | BE: `movie/entity/movie.go` IsValid() |
| API-MOV-04 | Movie Management | `http://localhost:8000/api/v1/movies/{id}` | GET | Get Movie Details | `id: valid-uuid` | 200 OK | 200 OK | Verified | No | Pass | BE: `movie/business/business.go` GetMovieById |
| API-ROOM-01 | Room Management | `http://localhost:8000/api/v1/rooms` | GET | Get Room List | None | 200 OK | 200 OK | Verified | No | Pass | BE: `room/transport/rest/api.go` |
| API-ROOM-02 | Room Management | `http://localhost:8000/api/v1/rooms` | POST | Create Room Success | `{"room_number":777,"capacity":50,"room_type":"STANDARD"}` | 200/201 OK | 201 Created | Verified | Yes | Pass | BE: `room/business/business.go` CreateRoom |
| API-ROOM-03 | Room Management | `http://localhost:8000/api/v1/rooms` | POST | Create Room - Duplicate Num | `{"room_number":1,"capacity":50,"room_type":"VIP"}` | 400/409 Conflict | 400 Bad Request | N/A | No | Pass | BE: `room/business/business.go` ExistsByRoomNumber |
| API-ROOM-04 | Room Management | `http://localhost:8000/api/v1/rooms` | POST | Create Room - Zero Capacity | `{"room_number":778,"capacity":0,"room_type":"STANDARD"}` | 400 Bad Request | 400 Bad Request | N/A | No | Pass | BE: `room/entity/room.go` IsValid() |
| API-SEAT-01 | Seat Management | `http://localhost:8000/api/v1/seats` | GET | Get Seat List | None | 200 OK | 200 OK | Verified | No | Pass | BE: `seat/transport/rest/api.go` |
| API-SEAT-02 | Seat Management | `http://localhost:8000/api/v1/seats` | POST | Create Seat Success | `{"room_id":"valid-id","seat_number":"99","row_number":"T","seat_type":"REGULAR"}` | 200/201 OK | 201 Created | Verified | Yes | Pass | BE: `seat/business/business.go` CreateSeat |
| API-SEAT-03 | Seat Management | `http://localhost:8000/api/v1/seats` | POST | Create Seat - Empty Room ID | `{"room_id":"","seat_number":"01","row_number":"A"}` | 400 Bad Request | 500 Internal Server Error | N/A | No | Fail | BE: `seat/entity/seat.go` IsValid() missing foreign key check |
| API-ST-01 | Showtime Mgmt | `http://localhost:8000/api/v1/showtimes` | GET | Get Showtime List | None | 200 OK | 200 OK | Verified | No | Pass | BE: `showtime/transport/rest/api.go` |
| API-ST-02 | Showtime Mgmt | `http://localhost:8000/api/v1/showtimes` | POST | Create Showtime Success | `{"movie_id":"valid","room_id":"valid","start_time":"future_date","base_price":80000}` | 200/201 OK | 201 Created | Verified | Yes | Pass | BE: `showtime/business/business.go` CreateShowtime |
| API-ST-03 | Showtime Mgmt | `http://localhost:8000/api/v1/showtimes` | POST | Create Showtime - Past Date | `{"movie_id":"valid","room_id":"valid","start_time":"past_date","base_price":80000}` | 400 Bad Request | 400 Bad Request | N/A | No | Pass | BE: `showtime/business/business.go` CreateShowtime check |
| API-ST-04 | Showtime Mgmt | `http://localhost:8000/api/v1/showtimes` | POST | Create Showtime - Zero Price | `{"movie_id":"valid","room_id":"valid","start_time":"future","base_price":0}` | 400 Bad Request | 201 Created (BUG) | Verified | Yes | Fail | BE: `showtime/entity/showtime.go` IsValid() basePrice check missing |
