# 📋 UNIT TEST REPORT — Cinema Management System

> **Service Under Test:** `movie-service` (Go / Clean Architecture)
> **Testing Framework:** Go built-in `testing` package
> **Date:** 05/05/2026

---

## 1. Overview

| Item | Details |
|------|---------|
| **Language** | Go (Golang) |
| **Test Framework** | `testing` (Go standard library) |
| **Approach** | Table-driven tests, pure function tests (no mocks needed) |
| **Scope** | Entity layer — validation, DTO conversion, price calculation |
| **Run Command** | `go test ./internal/module/.../entity/... -v` inside `movie-service/` |

---

## 2. Test Cases

### 🎬 Module 1: Movie Management

| No. | Test Case ID | Test Description | Input | Expected Output | Result | Notes | File | Line |
|-----|-------------|-----------------|-------|----------------|--------|-------|------|------|
| 1 | TC-MOVIE-ENTITY-01a | `IsValid()` — Valid movie (title & duration present) | `Title="Avengers"`, `Duration=120` | `true` | ✅ PASS | Pure function, no mock needed | `movie-service/internal/module/movie/entity/movie.go` | L.59-63 |
| 2 | TC-MOVIE-ENTITY-01b | `IsValid()` — Empty title | `Title=""`, `Duration=120` | `false` | ✅ PASS | Boundary condition check | `movie-service/internal/module/movie/entity/movie.go` | L.60 |
| 3 | TC-MOVIE-ENTITY-01c | `IsValid()` — Duration = 0 | `Title="Test"`, `Duration=0` | `false` | ✅ PASS | Duration must be > 0 | `movie-service/internal/module/movie/entity/movie.go` | L.60 |
| 4 | TC-MOVIE-ENTITY-01d | `IsValid()` — Negative duration | `Title="Test"`, `Duration=-1` | `false` | ✅ PASS | Invalid duration | `movie-service/internal/module/movie/entity/movie.go` | L.60 |
| 5 | TC-MOVIE-ENTITY-02a | `CanTransitionTo()` — UPCOMING → SHOWING | `current=UPCOMING`, `new=SHOWING` | `true` | ✅ PASS | Valid state transition | `movie-service/internal/module/movie/entity/movie.go` | L.66-75 |
| 6 | TC-MOVIE-ENTITY-02b | `CanTransitionTo()` — UPCOMING → ENDED | `current=UPCOMING`, `new=ENDED` | `false` | ✅ PASS | Cannot skip states | `movie-service/internal/module/movie/entity/movie.go` | L.68-69 |
| 7 | TC-MOVIE-ENTITY-02c | `CanTransitionTo()` — SHOWING → ENDED | `current=SHOWING`, `new=ENDED` | `true` | ✅ PASS | Valid state transition | `movie-service/internal/module/movie/entity/movie.go` | L.70-71 |
| 8 | TC-MOVIE-ENTITY-02d | `CanTransitionTo()` — SHOWING → UPCOMING | `current=SHOWING`, `new=UPCOMING` | `false` | ✅ PASS | Cannot go backwards | `movie-service/internal/module/movie/entity/movie.go` | L.70-71 |
| 9 | TC-MOVIE-ENTITY-02e | `CanTransitionTo()` — ENDED → any | `current=ENDED`, `new=UPCOMING` | `false` | ✅ PASS | Terminal state, no transitions | `movie-service/internal/module/movie/entity/movie.go` | L.72-73 |
| 10 | TC-MOVIE-ENTITY-03a | `ToEntity()` — No status provided → defaults to UPCOMING | `Status=""` | `movie.Status=UPCOMING` | ✅ PASS | Default value applied | `movie-service/internal/module/movie/entity/types.go` | L.73-91 |
| 11 | TC-MOVIE-ENTITY-03b | `ToEntity()` — Status provided → used as-is | `Status="SHOWING"` | `movie.Status=SHOWING` | ✅ PASS | Overrides default | `movie-service/internal/module/movie/entity/types.go` | L.86-88 |
| 12 | TC-MOVIE-ENTITY-04a | `ToMovieResponse()` — Converts entity to DTO | `Movie{Id:"m-1", Title:"Test"}` | `resp.Id="m-1"`, `resp.Title="Test"` | ✅ PASS | Field mapping is correct | `movie-service/internal/module/movie/entity/types.go` | L.113-134 |
| 13 | TC-MOVIE-ENTITY-05a | `ToMoviesResponse()` — Correct pagination (ceiling) | `total=25`, `size=10` | `TotalPages=3` | ✅ PASS | Ceiling division: (25+10-1)/10=3 | `movie-service/internal/module/movie/entity/types.go` | L.136-157 |
| 14 | TC-MOVIE-ENTITY-05b | `ToMoviesResponse()` — Total=0 → TotalPages=1 | `total=0`, `size=10` | `TotalPages=1` | ✅ PASS | Avoids division-by-zero result of 0 | `movie-service/internal/module/movie/entity/types.go` | L.143-145 |

---

### 🏠 Module 2: Room Management

| No. | Test Case ID | Test Description | Input | Expected Output | Result | Notes | File | Line |
|-----|-------------|-----------------|-------|----------------|--------|-------|------|------|
| 15 | TC-ROOM-ENTITY-01a | `IsValid()` — Valid room | `RoomNumber=1`, `Capacity=100` | `true` | ✅ PASS | Both fields > 0 | `movie-service/internal/module/room/entity/room.go` | L.37-42 |
| 16 | TC-ROOM-ENTITY-01b | `IsValid()` — RoomNumber = 0 | `RoomNumber=0`, `Capacity=100` | `false` | ✅ PASS | Invalid room number | `movie-service/internal/module/room/entity/room.go` | L.38 |
| 17 | TC-ROOM-ENTITY-01c | `IsValid()` — Negative RoomNumber | `RoomNumber=-1`, `Capacity=100` | `false` | ✅ PASS | Invalid room number | `movie-service/internal/module/room/entity/room.go` | L.38 |
| 18 | TC-ROOM-ENTITY-01d | `IsValid()` — Capacity = 0 | `RoomNumber=5`, `Capacity=0` | `false` | ✅ PASS | Capacity must be > 0 | `movie-service/internal/module/room/entity/room.go` | L.38 |
| 19 | TC-ROOM-ENTITY-01e | `IsValid()` — Negative Capacity | `RoomNumber=5`, `Capacity=-50` | `false` | ✅ PASS | Invalid capacity | `movie-service/internal/module/room/entity/room.go` | L.38 |
| 20 | TC-ROOM-ENTITY-02a | `ToRoom()` — Default status = ACTIVE | `RoomNumber=3`, `Capacity=80`, `RoomType=STANDARD` | `room.Status=ACTIVE` | ✅ PASS | Default status on creation | `movie-service/internal/module/room/entity/types.go` | L.75-82 |
| 21 | TC-ROOM-ENTITY-03a | `ToRoomResponse()` — Converts entity to DTO | `Room{Id:"r-1", RoomNumber:2}` | `resp.Id="r-1"`, `resp.RoomNumber=2` | ✅ PASS | Accurate field mapping | `movie-service/internal/module/room/entity/types.go` | L.41-61 |
| 22 | TC-ROOM-ENTITY-03b | `ToRoomResponse()` — nil input → nil output | `nil` | `nil` | ✅ PASS | Safe nil handling | `movie-service/internal/module/room/entity/types.go` | L.42-44 |
| 23 | TC-ROOM-ENTITY-04a | `ToRoomsResponse()` — List mapped correctly | 2 rooms, `page=1`, `size=10`, `total=2` | `len(resp.Data)=2`, `paging != nil` | ✅ PASS | List and paging metadata included | `movie-service/internal/module/room/entity/types.go` | L.63-73 |

---

### 💺 Module 3: Seat Management

| No. | Test Case ID | Test Description | Input | Expected Output | Result | Notes | File | Line |
|-----|-------------|-----------------|-------|----------------|--------|-------|------|------|
| 24 | TC-SEAT-ENTITY-01a | `IsValid()` — Valid seat | `RoomId`, `SeatNumber`, `RowNumber` all non-empty | `true` | ✅ PASS | All required fields present | `movie-service/internal/module/seat/entity/seat.go` | L.39-44 |
| 25 | TC-SEAT-ENTITY-01b | `IsValid()` — Empty RoomId | `RoomId=""` | `false` | ✅ PASS | Missing required field | `movie-service/internal/module/seat/entity/seat.go` | L.40 |
| 26 | TC-SEAT-ENTITY-01c | `IsValid()` — Empty SeatNumber | `SeatNumber=""` | `false` | ✅ PASS | Missing required field | `movie-service/internal/module/seat/entity/seat.go` | L.40 |
| 27 | TC-SEAT-ENTITY-01d | `IsValid()` — Empty RowNumber | `RowNumber=""` | `false` | ✅ PASS | Missing required field | `movie-service/internal/module/seat/entity/seat.go` | L.40 |
| 28 | TC-SEAT-ENTITY-02a | `GetSeatTypePriceMultiplier()` — REGULAR | `SeatType=REGULAR` | `1.0` | ✅ PASS | Standard multiplier | `movie-service/internal/module/seat/entity/seat.go` | L.46-57 |
| 29 | TC-SEAT-ENTITY-02b | `GetSeatTypePriceMultiplier()` — VIP | `SeatType=VIP` | `1.5` | ✅ PASS | VIP multiplier | `movie-service/internal/module/seat/entity/seat.go` | L.50-51 |
| 30 | TC-SEAT-ENTITY-02c | `GetSeatTypePriceMultiplier()` — COUPLE | `SeatType=COUPLE` | `2.5` | ✅ PASS | Couple multiplier | `movie-service/internal/module/seat/entity/seat.go` | L.52-53 |
| 31 | TC-SEAT-ENTITY-02d | `GetSeatTypePriceMultiplier()` — Unknown type | `SeatType="UNKNOWN"` | `1.0` | ✅ PASS | Defaults to REGULAR multiplier | `movie-service/internal/module/seat/entity/seat.go` | L.54-56 |
| 32 | TC-SEAT-ENTITY-03a | `CalculatePrice()` — REGULAR seat | `basePrice=100000`, `type=REGULAR` | `100000` | ✅ PASS | 100,000 × 1.0 | `movie-service/internal/module/seat/entity/seat.go` | L.59-61 |
| 33 | TC-SEAT-ENTITY-03b | `CalculatePrice()` — VIP seat | `basePrice=100000`, `type=VIP` | `150000` | ✅ PASS | 100,000 × 1.5 | `movie-service/internal/module/seat/entity/seat.go` | L.59-61 |
| 34 | TC-SEAT-ENTITY-03c | `CalculatePrice()` — COUPLE seat | `basePrice=100000`, `type=COUPLE` | `250000` | ✅ PASS | 100,000 × 2.5 | `movie-service/internal/module/seat/entity/seat.go` | L.59-61 |
| 35 | TC-SEAT-ENTITY-03d | `CalculatePrice()` — Zero base price | `basePrice=0`, `type=VIP` | `0` | ✅ PASS | Any multiplier × 0 = 0 | `movie-service/internal/module/seat/entity/seat.go` | L.59-61 |
| 36 | TC-SEAT-ENTITY-04a | `ToSeat()` — Default status = AVAILABLE | `RoomId="r1"`, `SeatType=VIP` | `seat.Status=AVAILABLE` | ✅ PASS | Default status on seat creation | `movie-service/internal/module/seat/entity/types.go` | L.85-93 |
| 37 | TC-SEAT-ENTITY-05a | `ToSeatResponse()` — Converts entity to DTO | `Seat{Id:"s-1", SeatType:COUPLE}` | `resp.Id="s-1"`, `resp.SeatType=COUPLE` | ✅ PASS | Accurate field mapping | `movie-service/internal/module/seat/entity/types.go` | L.45-66 |
| 38 | TC-SEAT-ENTITY-05b | `ToSeatResponse()` — nil input → nil output | `nil` | `nil` | ✅ PASS | Safe nil handling | `movie-service/internal/module/seat/entity/types.go` | L.46-48 |
| 39 | TC-SEAT-ENTITY-06a | `ToSeatsResponse()` — List mapped correctly | 2 seats | `len(resp.Data)=2`, `paging != nil` | ✅ PASS | List and paging metadata included | `movie-service/internal/module/seat/entity/types.go` | L.68-78 |

---

### 🕐 Module 4: Showtime Management

| No. | Test Case ID | Test Description | Input | Expected Output | Result | Notes | File | Line |
|-----|-------------|-----------------|-------|----------------|--------|-------|------|------|
| 40 | TC-SHOWTIME-ENTITY-01a | `TruncateToHalfHour()` — Minutes < 30 → rounds to :00 | `14:20:00` | `14:00:00` | ✅ PASS | Truncates down | `movie-service/internal/module/showtime/entity/showtime.go` | L.80-86 |
| 41 | TC-SHOWTIME-ENTITY-01b | `TruncateToHalfHour()` — Minutes = 29 → :00 | `14:29:00` | `14:00:00` | ✅ PASS | Boundary: 29 still rounds to :00 | `movie-service/internal/module/showtime/entity/showtime.go` | L.82-83 |
| 42 | TC-SHOWTIME-ENTITY-01c | `TruncateToHalfHour()` — Minutes = 30 → stays :30 | `14:30:00` | `14:30:00` | ✅ PASS | Boundary: 30 stays at :30 | `movie-service/internal/module/showtime/entity/showtime.go` | L.84-85 |
| 43 | TC-SHOWTIME-ENTITY-01d | `TruncateToHalfHour()` — Minutes = 55 → rounds to :30 | `14:55:00` | `14:30:00` | ✅ PASS | Minutes ≥ 30 → :30 | `movie-service/internal/module/showtime/entity/showtime.go` | L.84-85 |
| 44 | TC-SHOWTIME-ENTITY-01e | `TruncateToHalfHour()` — Clears seconds and nanoseconds | `10:15:45.999999` | `10:00:00.000000` | ✅ PASS | Seconds and nanoseconds zeroed | `movie-service/internal/module/showtime/entity/showtime.go` | L.80-86 |
| 45 | TC-SHOWTIME-ENTITY-02a | `IsValid()` — Valid showtime | All fields set; `EndTime > StartTime` | `true` | ✅ PASS | All conditions satisfied | `movie-service/internal/module/showtime/entity/showtime.go` | L.88-99 |
| 46 | TC-SHOWTIME-ENTITY-02b | `IsValid()` — Empty MovieId | `MovieId=""` | `false` | ✅ PASS | Missing required field | `movie-service/internal/module/showtime/entity/showtime.go` | L.89-91 |
| 47 | TC-SHOWTIME-ENTITY-02c | `IsValid()` — Empty RoomId | `RoomId=""` | `false` | ✅ PASS | Missing required field | `movie-service/internal/module/showtime/entity/showtime.go` | L.89-91 |
| 48 | TC-SHOWTIME-ENTITY-02d | `IsValid()` — Negative BasePrice | `BasePrice=-1` | `false` | ✅ PASS | Price cannot be negative | `movie-service/internal/module/showtime/entity/showtime.go` | L.92-94 |
| 49 | TC-SHOWTIME-ENTITY-02e | `IsValid()` — EndTime equals StartTime | `EndTime == StartTime` | `false` | ✅ PASS | Duration must be > 0 | `movie-service/internal/module/showtime/entity/showtime.go` | L.95-97 |
| 50 | TC-SHOWTIME-ENTITY-02f | `IsValid()` — EndTime before StartTime | `EndTime < StartTime` | `false` | ✅ PASS | Invalid time range | `movie-service/internal/module/showtime/entity/showtime.go` | L.95-97 |
| 51 | TC-SHOWTIME-ENTITY-03a | `IsActiveStatus()` — SCHEDULED | `Status=SCHEDULED` | `true` | ✅ PASS | SCHEDULED is an active status | `movie-service/internal/module/showtime/entity/showtime.go` | L.101-103 |
| 52 | TC-SHOWTIME-ENTITY-03b | `IsActiveStatus()` — ONGOING | `Status=ONGOING` | `true` | ✅ PASS | ONGOING is an active status | `movie-service/internal/module/showtime/entity/showtime.go` | L.102 |
| 53 | TC-SHOWTIME-ENTITY-03c | `IsActiveStatus()` — COMPLETED | `Status=COMPLETED` | `false` | ✅ PASS | Showtime has ended | `movie-service/internal/module/showtime/entity/showtime.go` | L.102 |
| 54 | TC-SHOWTIME-ENTITY-03d | `IsActiveStatus()` — CANCELED | `Status=CANCELED` | `false` | ✅ PASS | Showtime was canceled | `movie-service/internal/module/showtime/entity/showtime.go` | L.102 |
| 55 | TC-SHOWTIME-ENTITY-04a | `IsUpcoming()` — SCHEDULED with future StartTime | `Status=SCHEDULED`, `StartTime=now+1h` | `true` | ✅ PASS | Showtime has not started yet | `movie-service/internal/module/showtime/entity/showtime.go` | L.105-107 |
| 56 | TC-SHOWTIME-ENTITY-04b | `IsUpcoming()` — SCHEDULED with past StartTime | `StartTime=now-1h` | `false` | ✅ PASS | Start time already passed | `movie-service/internal/module/showtime/entity/showtime.go` | L.106 |
| 57 | TC-SHOWTIME-ENTITY-04c | `IsUpcoming()` — ONGOING status | `Status=ONGOING` | `false` | ✅ PASS | Currently running, not upcoming | `movie-service/internal/module/showtime/entity/showtime.go` | L.106 |
| 58 | TC-SHOWTIME-ENTITY-05a | `IsOngoing()` — ONGOING status | `Status=ONGOING` | `true` | ✅ PASS | Explicitly marked as ongoing | `movie-service/internal/module/showtime/entity/showtime.go` | L.109-113 |
| 59 | TC-SHOWTIME-ENTITY-05b | `IsOngoing()` — SCHEDULED within time window | `now` is between StartTime and EndTime | `true` | ✅ PASS | Effectively running right now | `movie-service/internal/module/showtime/entity/showtime.go` | L.111-112 |
| 60 | TC-SHOWTIME-ENTITY-05c | `IsOngoing()` — COMPLETED status | `Status=COMPLETED` | `false` | ✅ PASS | Showtime has finished | `movie-service/internal/module/showtime/entity/showtime.go` | L.110 |
| 61 | TC-SHOWTIME-ENTITY-06a | `CalculateDuration()` — Correct duration | `Start=14:00`, `End=16:30` | `150 minutes` | ✅ PASS | EndTime − StartTime | `movie-service/internal/module/showtime/entity/showtime.go` | L.115-117 |
| 62 | TC-SHOWTIME-ENTITY-07a | `CreateShowtimeRequest.IsValid()` — Valid request | All fields set, `EndTime > StartTime` | `true` | ✅ PASS | Request passes validation | `movie-service/internal/module/showtime/entity/types.go` | L.171-182 |
| 63 | TC-SHOWTIME-ENTITY-07b | `CreateShowtimeRequest.IsValid()` — Empty MovieId | `MovieId=""` | `false` | ✅ PASS | Input validation | `movie-service/internal/module/showtime/entity/types.go` | L.172-174 |
| 64 | TC-SHOWTIME-ENTITY-07c | `CreateShowtimeRequest.IsValid()` — Negative BasePrice | `BasePrice=-100` | `false` | ✅ PASS | Price cannot be negative | `movie-service/internal/module/showtime/entity/types.go` | L.175-177 |
| 65 | TC-SHOWTIME-ENTITY-07d | `CreateShowtimeRequest.IsValid()` — EndTime = StartTime | `EndTime == StartTime` | `false` | ✅ PASS | Duration must be > 0 | `movie-service/internal/module/showtime/entity/types.go` | L.178-180 |
| 66 | TC-SHOWTIME-ENTITY-08a | `ToShowtime()` — Time truncated & status = SCHEDULED | `Start=14:20`, `End=16:45` | `Start=14:00`, `End=16:30`, `Status=SCHEDULED` | ✅ PASS | Time normalized correctly | `movie-service/internal/module/showtime/entity/types.go` | L.152-169 |
| 67 | TC-SHOWTIME-ENTITY-08b | `ToShowtime()` — Auto-corrects EndTime if invalid after truncation | `Start=14:20→14:00`; `End=14:10→14:00` (equal) | `EndTime=16:00` (Start + 2h) | ✅ PASS | Prevents zero-duration showtime | `movie-service/internal/module/showtime/entity/types.go` | L.156-158 |

---

## 3. Summary

| Module | Test Cases | PASS | FAIL | Pass Rate |
|--------|-----------|------|------|----------|
| 🎬 Movie Entity | 14 | 14 | 0 | 100% |
| 🏠 Room Entity | 9 | 9 | 0 | 100% |
| 💺 Seat Entity | 16 | 16 | 0 | 100% |
| 🕐 Showtime Entity | 28 | 28 | 0 | 100% |
| **Total** | **67** | **67** | **0** | **100%** |

---

## 4. Test Files Created

| Test File | Path |
|-----------|------|
| `movie_test.go` | `movie-service/internal/module/movie/entity/movie_test.go` |
| `room_test.go` | `movie-service/internal/module/room/entity/room_test.go` |
| `seat_test.go` | `movie-service/internal/module/seat/entity/seat_test.go` |
| `showtime_test.go` | `movie-service/internal/module/showtime/entity/showtime_test.go` |

---

## 5. How to Run

```bash
cd movie-service
go test ./internal/module/movie/entity/... -v
go test ./internal/module/room/entity/... -v
go test ./internal/module/seat/entity/... -v
go test ./internal/module/showtime/entity/... -v
```

Or run **`run_entity_tests.bat`** from the project root (Windows).

---

## 6. Why Only Entity Layer Was Tested

| Layer | Reason for Exclusion |
|-------|---------------------|
| **Business Layer** | Requires mocking the Repository interface (DB) — needs additional mock libraries |
| **Repository Layer** | Requires a real PostgreSQL connection or a DB driver mock |
| **Transport (REST/gRPC)** | Business logic is already isolated in the Service layer; Transport only parses and formats |
| **Controllers/Routes** | Per `analysis_results.md` — excluded from unit test scope |
