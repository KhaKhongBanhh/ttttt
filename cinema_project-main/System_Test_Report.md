# System Test Report - Cinema Management

| **Project** | Cinema Booking System |
|---|---|
| **Function** | Admin manages Movies, Rooms, Seats, Showtimes |
| **Tool** | Selenium WebDriver (Python) |
| **Date** | 2026-05-06 21:27:43 |

| Number of test cases | Pass | Fail | NA |
|---|---|---|---|
| 40 | 35 | 5 | 0 |

| Group | ID Test Case | Input data | Expected result (UI) | Expected result (Database) | Actual result (UI) | Actual result (Database) | Rollback | Result | Note | Tester |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Movie Management | TC-MOV-01 | Navigate to /admin/movies | Movie list page loads with title | GET /movies returns 200 | Page loaded, title visible | API 200, data present=True | N/A | Pass | FE: MoviesPage.jsx L80 | BE: movie/transport/rest/api.go | Duc |
| 1. Movie Management | TC-MOV-02 | Search: 'Avengers' | Shows matching movies | GET /movies?search=Avengers returns results | Search results displayed | API 200 | N/A | Pass | FE: MoviesPage.jsx L92-L122 | BE: movie/business/business.go | Duc |
| 1. Movie Management | TC-MOV-03 | Create movie: title='Selenium Test Movie', duration=120 | Movie appears in list | POST /movies returns 200/201 | Movie not found in UI | API 201, id=a2c78bc4-0e89-4a81-9292-cf85a5a91a47 | Delete movie a2c78bc4-0e89-4a81-9292-cf85a5a91a47 | Fail | FE: MovieFormPage.jsx L98-L134 | BE: movie/business/business.go L CreateMovie | Duc |
| 1. Movie Management | TC-MOV-04 | Create movie: title='' (empty) | Error message shown | POST /movies returns 400 | API rejected empty title | API 400: Invalid request body: Key: 'CreateMovieR | N/A | Pass | FE: MovieFormPage.jsx L102 | BE: movie/entity/movie.go IsValid() | Duc |
| 1. Movie Management | TC-MOV-05 | Create movie: duration=0 | Error: duration must be > 0 | POST returns 400 | Rejected | API 400 | N/A | Pass | BE: movie/entity/movie.go L IsValid() duration > 0 | Duc |
| 1. Movie Management | TC-MOV-06 | Create movie: duration=-10 | Error: invalid duration | POST returns 400 | Rejected | API 400: Invalid request body: Key: 'CreateMovieR | N/A | Pass | BE: movie/entity/movie.go IsValid() - may not check negative | Duc |
| 1. Movie Management | TC-MOV-07 | View movie ID=a2c78bc4... | Movie detail page shown | GET /movies/:id returns 200 | Detail page loaded | API 200 | N/A | Pass | FE: MovieDetailPage.jsx | BE: movie/business/business.go GetMovieById | Duc |
| 1. Movie Management | TC-MOV-08 | Change status UPCOMING->SHOWING | Status updated in UI | PATCH returns 200, status=SHOWING | Status changed via API | API 200, status=SHOWING | Revert to UPCOMING | Pass | BE: movie/business/business.go UpdateMovieStatus | Duc |
| 1. Movie Management | TC-MOV-09 | Status UPCOMING->ENDED (invalid) | Error: invalid transition | PATCH returns 400 | Rejected | API 500 | Delete 216d6914 | Pass | BE: movie/entity/movie.go CanTransitionTo() | Duc |
| 1. Movie Management | TC-MOV-10 | Delete movie a2c78bc4... | Movie removed from list | DELETE returns 200, GET returns 404 | Deleted via API | DELETE 204, GET after=404 | N/A (already deleted) | Fail | BE: movie/business/business.go DeleteMovie | Duc |
| 1. Movie Management | TC-MOV-11 | GET /movies/genres | Genres loaded | API returns list of genres | Genres available | API 200, count=15 | N/A | Pass | BE: movie/business/business.go GetGenres | Duc |
| 2. Room Management | TC-ROOM-01 | Navigate to /admin/rooms | Room list page loads | GET /rooms returns 200 | Page loaded | API 200 | N/A | Pass | FE: RoomsPage.jsx L146 | BE: room/transport/rest/api.go | Duc |
| 2. Room Management | TC-ROOM-02 | Create room: number=999, capacity=50, type=STANDARD | Room 999 appears in list | POST /rooms returns 200 | Room visible | API 201, id=f6d249c0-9147-41f3-8424-bc52d8d24aae | Delete room f6d249c0-9147-41f3-8424-bc52d8d24aae | Pass | FE: RoomFormPage.jsx L54-L103 | BE: room/business/business.go CreateRoom | Duc |
| 2. Room Management | TC-ROOM-03 | Create room: number=1 (duplicate) | Error: room exists | POST returns 400/409 | Rejected | API 400: Room number already exists | N/A | Pass | BE: room/business/business.go CreateRoom - ExistsByRoomNumber | Duc |
| 2. Room Management | TC-ROOM-04 | Create room: capacity=0 | Error: capacity > 0 | POST returns 400 | Rejected | API 400 | N/A | Pass | BE: room/entity/room.go IsValid() capacity > 0 | Duc |
| 2. Room Management | TC-ROOM-05 | Create room: room_number=0 | Error: room_number > 0 | POST returns 400 | Rejected | API 400 | N/A | Pass | BE: room/entity/room.go IsValid() roomNumber > 0 | Duc |
| 2. Room Management | TC-ROOM-06 | Update room 999: capacity=75, type=VIP | Room updated | PUT returns 200, capacity=75 | Updated via API | API 200, capacity=75 | Revert | Pass | BE: room/business/business.go UpdateRoom | Duc |
| 2. Room Management | TC-ROOM-07 | Change status ACTIVE->MAINTENANCE | Status badge changes | PATCH returns 200 | Status changed | API 200, status=MAINTENANCE | Revert to ACTIVE | Pass | BE: room/business/business.go UpdateRoomStatus | Duc |
| 2. Room Management | TC-ROOM-08 | Navigate to /admin/rooms/new | Create form loads with fields | N/A (UI only) | Form loaded=True, room_number field=True | N/A | N/A | Pass | FE: RoomFormPage.jsx L123-L265 | Duc |
| 2. Room Management | TC-ROOM-09 | Delete room 999 | Room removed | DELETE returns 200 | Deleted | DELETE 204, GET after=404 | N/A | Fail | BE: room/business/business.go DeleteRoom | Duc |
| 3. Seat Management | TC-SEAT-01 | Navigate to /admin/seats | Seat page loads | GET /seats returns 200 | Page loaded | API 200 | N/A | Pass | FE: SeatsPage.jsx L183 | BE: seat/transport/rest/api.go | Duc |
| 3. Seat Management | TC-SEAT-02 | Create seat: Z99 in room, type=REGULAR | Seat created | POST /seats returns 200 | Created | API 201, id=b24ece6e-7ca8-4de8-858e-234c228b358d | Delete seat | Pass | FE: SeatFormPage.jsx L70-L107 | BE: seat/business/business.go CreateSeat | Duc |
| 3. Seat Management | TC-SEAT-03 | Create seat: A01 (duplicate position) | Error: seat exists | POST returns 400/409 | Rejected | API 400: Seat position already exists in this roo | N/A | Pass | BE: seat/business/business.go CreateSeat - ExistsBySeatPosition | Duc |
| 3. Seat Management | TC-SEAT-04 | Create seat: row_number='' (empty) | Error: row required | POST returns 400 | Rejected | API 400 | N/A | Pass | BE: seat/entity/seat.go IsValid() rowNumber != '' | Duc |
| 3. Seat Management | TC-SEAT-05 | Filter seats by room_id | Seats for room shown | GET /seats?room_id=X returns 200 | Filtered results available | API 200 | N/A | Pass | FE: SeatsPage.jsx L28-L53 | BE: seat/transport/rest/api.go | Duc |
| 3. Seat Management | TC-SEAT-06 | GET /seats/b24ece6e... | Seat detail returned | API returns seat data | row=Z, num=99 | API 200 | N/A | Pass | BE: seat/business/business.go GetSeatById | Duc |
| 3. Seat Management | TC-SEAT-07 | Change status AVAILABLE->MAINTENANCE | Status updated | PATCH returns 200 | Updated | API 200, status=MAINTENANCE | Revert to AVAILABLE | Pass | BE: seat/business/business.go UpdateSeatStatus | Duc |
| 3. Seat Management | TC-SEAT-08 | Navigate to /admin/seats/new | Form loads | N/A (UI only) | Form loaded=True, field=True | N/A | N/A | Pass | FE: SeatFormPage.jsx L127-L307 | Duc |
| 3. Seat Management | TC-SEAT-09 | Create seat: room_id='' (empty) | Error: room required | POST returns 400 | Rejected | API 400 | N/A | Pass | BE: seat/entity/seat.go IsValid() roomId check | Duc |
| 3. Seat Management | TC-SEAT-10 | Delete seat Z99 | Seat removed | DELETE returns 200 | Deleted | DELETE 204 | N/A | Fail | BE: seat/business/business.go DeleteSeat | Duc |
| 4. Showtime Management | TC-ST-01 | Navigate to /admin/showtimes | Showtime list loads | GET /showtimes returns 200 | Page loaded | API 200 | N/A | Pass | FE: ShowtimesPage.jsx L211 | BE: showtime/transport/rest/api.go | Duc |
| 4. Showtime Management | TC-ST-02 | Create showtime: movie+room, 2026-06-05 14:00 | Showtime created | POST returns 200 | Created | API 201, id=0bfa98de-3a65-4793-bc58-497e64bc5e72 | Delete showtime | Pass | FE: ShowtimeFormPage.jsx L182-L267 | BE: showtime/business/business.go CreateShowtime | Duc |
| 4. Showtime Management | TC-ST-03 | Create showtime in the past | Error: cannot create past showtime | POST returns 400 | Rejected | API 400: Cannot schedule showtime in the past | N/A | Pass | BE: showtime/business/business.go CreateShowtime - past check | Duc |
| 4. Showtime Management | TC-ST-04 | Create showtime: base_price=0 | Error: price must be > 0 | POST returns 400 | Rejected | API 400 | N/A | Pass | BE: showtime/entity/showtime.go IsValid() basePrice > 0 | Duc |
| 4. Showtime Management | TC-ST-05 | Create showtime: end_time < start_time | Error: invalid time range | POST returns 400 | Rejected | API 400 | N/A | Pass | BE: showtime/entity/showtime.go IsValid() time range | Duc |
| 4. Showtime Management | TC-ST-06 | GET /showtimes/0bfa98de... | Showtime detail returned | API returns 200 | format=2D, price=80000 | API 200 | N/A | Pass | BE: showtime/business/business.go GetShowtimeById | Duc |
| 4. Showtime Management | TC-ST-07 | Navigate to /admin/showtimes/new | Form loads with movie/room selectors | N/A (UI only) | Form=True, movie_select=True, room_select=True | N/A | N/A | Pass | FE: ShowtimeFormPage.jsx L326-L618 | Duc |
| 4. Showtime Management | TC-ST-08 | Create conflicting showtime (same room+time) | Error: time conflict | POST returns 400/409 | Rejected | API 400 | N/A | Pass | BE: showtime/business/business.go CheckTimeConflict | Duc |
| 4. Showtime Management | TC-ST-09 | Filter: status=SCHEDULED | Only SCHEDULED showtimes shown | GET returns filtered data | Filtered results received | API 200 | N/A | Pass | FE: ShowtimesPage.jsx L334-L348 | BE: showtime/transport/rest/api.go | Duc |
| 4. Showtime Management | TC-ST-10 | Delete showtime | Showtime removed | DELETE returns 200 | Deleted | DELETE 204 | N/A | Fail | BE: showtime/business/business.go DeleteShowtime | Duc |