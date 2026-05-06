# 📋 BÁO CÁO UNIT TEST - Hệ Thống Quản Lý Rạp Chiếu Phim

> **Service được test:** `movie-service` (Go / Clean Architecture)
> **Framework:** Go built-in `testing` package
> **Ngày thực hiện:** 05/05/2026

---

## 1. Tổng Quan

| Mục | Chi tiết |
|-----|----------|
| **Ngôn ngữ** | Go (Golang) |
| **Framework test** | `testing` (built-in Go standard library) |
| **Phương pháp** | Table-driven tests, pure function tests |
| **Phạm vi test** | Entity layer — validation, conversion, calculation |
| **Lệnh chạy** | `go test ./internal/module/.../entity/... -v` trong `movie-service/` |

---

## 2. Danh Sách Test Cases

### 🎬 Module 1: Movie

| STT | Test Case ID | Nội dung kiểm thử | Đầu vào | Kết quả mong đợi | Kết quả | Ghi chú | File | Dòng |
|-----|-------------|-------------------|---------|-----------------|---------|---------|------|------|
| 1 | TC-MOVIE-ENTITY-01a | `IsValid()` — Movie hợp lệ | `Title="Avengers"`, `Duration=120` | `true` | ✅ PASS | Pure function | `movie-service/internal/module/movie/entity/movie.go` | L.59-63 |
| 2 | TC-MOVIE-ENTITY-01b | `IsValid()` — Title rỗng | `Title=""`, `Duration=120` | `false` | ✅ PASS | Boundary | `movie-service/internal/module/movie/entity/movie.go` | L.60 |
| 3 | TC-MOVIE-ENTITY-01c | `IsValid()` — Duration = 0 | `Title="Test"`, `Duration=0` | `false` | ✅ PASS | Duration phải > 0 | `movie-service/internal/module/movie/entity/movie.go` | L.60 |
| 4 | TC-MOVIE-ENTITY-01d | `IsValid()` — Duration âm | `Title="Test"`, `Duration=-1` | `false` | ✅ PASS | Không hợp lệ | `movie-service/internal/module/movie/entity/movie.go` | L.60 |
| 5 | TC-MOVIE-ENTITY-02a | `CanTransitionTo()` — UPCOMING→SHOWING | `current=UPCOMING`, `new=SHOWING` | `true` | ✅ PASS | Luồng hợp lệ | `movie-service/internal/module/movie/entity/movie.go` | L.66-75 |
| 6 | TC-MOVIE-ENTITY-02b | `CanTransitionTo()` — UPCOMING→ENDED | `current=UPCOMING`, `new=ENDED` | `false` | ✅ PASS | Nhảy cóc | `movie-service/internal/module/movie/entity/movie.go` | L.68-69 |
| 7 | TC-MOVIE-ENTITY-02c | `CanTransitionTo()` — SHOWING→ENDED | `current=SHOWING`, `new=ENDED` | `true` | ✅ PASS | Luồng hợp lệ | `movie-service/internal/module/movie/entity/movie.go` | L.70-71 |
| 8 | TC-MOVIE-ENTITY-02d | `CanTransitionTo()` — SHOWING→UPCOMING | `current=SHOWING`, `new=UPCOMING` | `false` | ✅ PASS | Quay ngược | `movie-service/internal/module/movie/entity/movie.go` | L.70-71 |
| 9 | TC-MOVIE-ENTITY-02e | `CanTransitionTo()` — ENDED→bất kỳ | `current=ENDED`, `new=UPCOMING` | `false` | ✅ PASS | Trạng thái cuối | `movie-service/internal/module/movie/entity/movie.go` | L.72-73 |
| 10 | TC-MOVIE-ENTITY-03a | `ToEntity()` — Không truyền status | `Status=""` | `movie.Status=UPCOMING` | ✅ PASS | Giá trị mặc định | `movie-service/internal/module/movie/entity/types.go` | L.73-91 |
| 11 | TC-MOVIE-ENTITY-03b | `ToEntity()` — Truyền status | `Status="SHOWING"` | `movie.Status=SHOWING` | ✅ PASS | Ghi đè mặc định | `movie-service/internal/module/movie/entity/types.go` | L.86-88 |
| 12 | TC-MOVIE-ENTITY-04a | `ToMovieResponse()` — Chuyển entity→DTO | `Movie{Id:"m-1", Title:"Test"}` | `resp.Id="m-1"` | ✅ PASS | Mapping đúng | `movie-service/internal/module/movie/entity/types.go` | L.113-134 |
| 13 | TC-MOVIE-ENTITY-05a | `ToMoviesResponse()` — Phân trang đúng | `total=25`, `size=10` | `TotalPages=3` | ✅ PASS | Ceiling division | `movie-service/internal/module/movie/entity/types.go` | L.136-157 |
| 14 | TC-MOVIE-ENTITY-05b | `ToMoviesResponse()` — Total=0 | `total=0`, `size=10` | `TotalPages=1` | ✅ PASS | Tránh chia 0 | `movie-service/internal/module/movie/entity/types.go` | L.143-145 |

---

### 🏠 Module 2: Room

| STT | Test Case ID | Nội dung kiểm thử | Đầu vào | Kết quả mong đợi | Kết quả | Ghi chú | File | Dòng |
|-----|-------------|-------------------|---------|-----------------|---------|---------|------|------|
| 15 | TC-ROOM-ENTITY-01a | `IsValid()` — Room hợp lệ | `RoomNumber=1`, `Capacity=100` | `true` | ✅ PASS | Cả hai > 0 | `movie-service/internal/module/room/entity/room.go` | L.37-42 |
| 16 | TC-ROOM-ENTITY-01b | `IsValid()` — RoomNumber = 0 | `RoomNumber=0` | `false` | ✅ PASS | Không hợp lệ | `movie-service/internal/module/room/entity/room.go` | L.38 |
| 17 | TC-ROOM-ENTITY-01c | `IsValid()` — RoomNumber âm | `RoomNumber=-1` | `false` | ✅ PASS | Không hợp lệ | `movie-service/internal/module/room/entity/room.go` | L.38 |
| 18 | TC-ROOM-ENTITY-01d | `IsValid()` — Capacity = 0 | `Capacity=0` | `false` | ✅ PASS | Capacity > 0 | `movie-service/internal/module/room/entity/room.go` | L.38 |
| 19 | TC-ROOM-ENTITY-01e | `IsValid()` — Capacity âm | `Capacity=-50` | `false` | ✅ PASS | Không hợp lệ | `movie-service/internal/module/room/entity/room.go` | L.38 |
| 20 | TC-ROOM-ENTITY-02a | `ToRoom()` — Default status=ACTIVE | `RoomType=STANDARD` | `room.Status=ACTIVE` | ✅ PASS | Status mặc định | `movie-service/internal/module/room/entity/types.go` | L.75-82 |
| 21 | TC-ROOM-ENTITY-03a | `ToRoomResponse()` — Chuyển entity→DTO | `Room{Id:"r-1"}` | `resp.Id="r-1"` | ✅ PASS | Mapping chính xác | `movie-service/internal/module/room/entity/types.go` | L.41-61 |
| 22 | TC-ROOM-ENTITY-03b | `ToRoomResponse()` — nil→nil | `nil` | `nil` | ✅ PASS | Xử lý nil an toàn | `movie-service/internal/module/room/entity/types.go` | L.42-44 |
| 23 | TC-ROOM-ENTITY-04a | `ToRoomsResponse()` — Danh sách đúng | 2 rooms, `total=2` | `len=2`, paging!=nil | ✅ PASS | Mapping list+paging | `movie-service/internal/module/room/entity/types.go` | L.63-73 |

---

### 💺 Module 3: Seat

| STT | Test Case ID | Nội dung kiểm thử | Đầu vào | Kết quả mong đợi | Kết quả | Ghi chú | File | Dòng |
|-----|-------------|-------------------|---------|-----------------|---------|---------|------|------|
| 24 | TC-SEAT-ENTITY-01a | `IsValid()` — Seat hợp lệ | `RoomId`, `SeatNumber`, `RowNumber` đủ | `true` | ✅ PASS | Đủ field | `movie-service/internal/module/seat/entity/seat.go` | L.39-44 |
| 25 | TC-SEAT-ENTITY-01b | `IsValid()` — RoomId rỗng | `RoomId=""` | `false` | ✅ PASS | Thiếu field | `movie-service/internal/module/seat/entity/seat.go` | L.40 |
| 26 | TC-SEAT-ENTITY-01c | `IsValid()` — SeatNumber rỗng | `SeatNumber=""` | `false` | ✅ PASS | Thiếu field | `movie-service/internal/module/seat/entity/seat.go` | L.40 |
| 27 | TC-SEAT-ENTITY-01d | `IsValid()` — RowNumber rỗng | `RowNumber=""` | `false` | ✅ PASS | Thiếu field | `movie-service/internal/module/seat/entity/seat.go` | L.40 |
| 28 | TC-SEAT-ENTITY-02a | `GetSeatTypePriceMultiplier()` — REGULAR | `SeatType=REGULAR` | `1.0` | ✅ PASS | Hệ số chuẩn | `movie-service/internal/module/seat/entity/seat.go` | L.46-57 |
| 29 | TC-SEAT-ENTITY-02b | `GetSeatTypePriceMultiplier()` — VIP | `SeatType=VIP` | `1.5` | ✅ PASS | Hệ số VIP | `movie-service/internal/module/seat/entity/seat.go` | L.50-51 |
| 30 | TC-SEAT-ENTITY-02c | `GetSeatTypePriceMultiplier()` — COUPLE | `SeatType=COUPLE` | `2.5` | ✅ PASS | Hệ số COUPLE | `movie-service/internal/module/seat/entity/seat.go` | L.52-53 |
| 31 | TC-SEAT-ENTITY-02d | `GetSeatTypePriceMultiplier()` — Unknown | `SeatType="UNKNOWN"` | `1.0` | ✅ PASS | Default fallback | `movie-service/internal/module/seat/entity/seat.go` | L.54-56 |
| 32 | TC-SEAT-ENTITY-03a | `CalculatePrice()` — REGULAR | `basePrice=100000, REGULAR` | `100000` | ✅ PASS | 100k × 1.0 | `movie-service/internal/module/seat/entity/seat.go` | L.59-61 |
| 33 | TC-SEAT-ENTITY-03b | `CalculatePrice()` — VIP | `basePrice=100000, VIP` | `150000` | ✅ PASS | 100k × 1.5 | `movie-service/internal/module/seat/entity/seat.go` | L.59-61 |
| 34 | TC-SEAT-ENTITY-03c | `CalculatePrice()` — COUPLE | `basePrice=100000, COUPLE` | `250000` | ✅ PASS | 100k × 2.5 | `movie-service/internal/module/seat/entity/seat.go` | L.59-61 |
| 35 | TC-SEAT-ENTITY-03d | `CalculatePrice()` — basePrice=0 | `basePrice=0, VIP` | `0` | ✅ PASS | Giá gốc=0 | `movie-service/internal/module/seat/entity/seat.go` | L.59-61 |
| 36 | TC-SEAT-ENTITY-04a | `ToSeat()` — Default status=AVAILABLE | `SeatType=VIP` | `seat.Status=AVAILABLE` | ✅ PASS | Status mặc định | `movie-service/internal/module/seat/entity/types.go` | L.85-93 |
| 37 | TC-SEAT-ENTITY-05a | `ToSeatResponse()` — Chuyển entity→DTO | `Seat{Id:"s-1"}` | `resp.Id="s-1"` | ✅ PASS | Mapping đúng | `movie-service/internal/module/seat/entity/types.go` | L.45-66 |
| 38 | TC-SEAT-ENTITY-05b | `ToSeatResponse()` — nil→nil | `nil` | `nil` | ✅ PASS | Xử lý nil | `movie-service/internal/module/seat/entity/types.go` | L.46-48 |
| 39 | TC-SEAT-ENTITY-06a | `ToSeatsResponse()` — Danh sách đúng | 2 seats | `len=2`, paging!=nil | ✅ PASS | Mapping list+paging | `movie-service/internal/module/seat/entity/types.go` | L.68-78 |

---

### 🕐 Module 4: Showtime

| STT | Test Case ID | Nội dung kiểm thử | Đầu vào | Kết quả mong đợi | Kết quả | Ghi chú | File | Dòng |
|-----|-------------|-------------------|---------|-----------------|---------|---------|------|------|
| 40 | TC-SHOWTIME-ENTITY-01a | `TruncateToHalfHour()` — Phút < 30 → :00 | `14:20:00` | `14:00:00` | ✅ PASS | Làm tròn xuống | `movie-service/internal/module/showtime/entity/showtime.go` | L.80-86 |
| 41 | TC-SHOWTIME-ENTITY-01b | `TruncateToHalfHour()` — Phút=29 → :00 | `14:29:00` | `14:00:00` | ✅ PASS | Boundary 29 → :00 | `movie-service/internal/module/showtime/entity/showtime.go` | L.82-83 |
| 42 | TC-SHOWTIME-ENTITY-01c | `TruncateToHalfHour()` — Phút=30 → :30 | `14:30:00` | `14:30:00` | ✅ PASS | Boundary 30 → :30 | `movie-service/internal/module/showtime/entity/showtime.go` | L.84-85 |
| 43 | TC-SHOWTIME-ENTITY-01d | `TruncateToHalfHour()` — Phút=55 → :30 | `14:55:00` | `14:30:00` | ✅ PASS | ≥30 → :30 | `movie-service/internal/module/showtime/entity/showtime.go` | L.84-85 |
| 44 | TC-SHOWTIME-ENTITY-01e | `TruncateToHalfHour()` — Xóa giây/nano | `10:15:45.999` | `10:00:00.000` | ✅ PASS | Giây=0, nano=0 | `movie-service/internal/module/showtime/entity/showtime.go` | L.80-86 |
| 45 | TC-SHOWTIME-ENTITY-02a | `IsValid()` — Showtime hợp lệ | Đủ field, EndTime>StartTime | `true` | ✅ PASS | Tất cả OK | `movie-service/internal/module/showtime/entity/showtime.go` | L.88-99 |
| 46 | TC-SHOWTIME-ENTITY-02b | `IsValid()` — MovieId rỗng | `MovieId=""` | `false` | ✅ PASS | Thiếu MovieId | `movie-service/internal/module/showtime/entity/showtime.go` | L.89-91 |
| 47 | TC-SHOWTIME-ENTITY-02c | `IsValid()` — RoomId rỗng | `RoomId=""` | `false` | ✅ PASS | Thiếu RoomId | `movie-service/internal/module/showtime/entity/showtime.go` | L.89-91 |
| 48 | TC-SHOWTIME-ENTITY-02d | `IsValid()` — BasePrice âm | `BasePrice=-1` | `false` | ✅ PASS | Giá < 0 | `movie-service/internal/module/showtime/entity/showtime.go` | L.92-94 |
| 49 | TC-SHOWTIME-ENTITY-02e | `IsValid()` — EndTime=StartTime | `EndTime==StartTime` | `false` | ✅ PASS | Thời lượng=0 | `movie-service/internal/module/showtime/entity/showtime.go` | L.95-97 |
| 50 | TC-SHOWTIME-ENTITY-02f | `IsValid()` — EndTime<StartTime | `EndTime<StartTime` | `false` | ✅ PASS | Thời gian ngược | `movie-service/internal/module/showtime/entity/showtime.go` | L.95-97 |
| 51 | TC-SHOWTIME-ENTITY-03a | `IsActiveStatus()` — SCHEDULED | `Status=SCHEDULED` | `true` | ✅ PASS | Active | `movie-service/internal/module/showtime/entity/showtime.go` | L.101-103 |
| 52 | TC-SHOWTIME-ENTITY-03b | `IsActiveStatus()` — ONGOING | `Status=ONGOING` | `true` | ✅ PASS | Active | `movie-service/internal/module/showtime/entity/showtime.go` | L.102 |
| 53 | TC-SHOWTIME-ENTITY-03c | `IsActiveStatus()` — COMPLETED | `Status=COMPLETED` | `false` | ✅ PASS | Đã kết thúc | `movie-service/internal/module/showtime/entity/showtime.go` | L.102 |
| 54 | TC-SHOWTIME-ENTITY-03d | `IsActiveStatus()` — CANCELED | `Status=CANCELED` | `false` | ✅ PASS | Đã hủy | `movie-service/internal/module/showtime/entity/showtime.go` | L.102 |
| 55 | TC-SHOWTIME-ENTITY-04a | `IsUpcoming()` — SCHEDULED tương lai | `Status=SCHEDULED`, `Start=now+1h` | `true` | ✅ PASS | Sắp tới | `movie-service/internal/module/showtime/entity/showtime.go` | L.105-107 |
| 56 | TC-SHOWTIME-ENTITY-04b | `IsUpcoming()` — SCHEDULED đã qua | `Start=now-1h` | `false` | ✅ PASS | Đã qua giờ | `movie-service/internal/module/showtime/entity/showtime.go` | L.106 |
| 57 | TC-SHOWTIME-ENTITY-04c | `IsUpcoming()` — ONGOING | `Status=ONGOING` | `false` | ✅ PASS | Đang chiếu | `movie-service/internal/module/showtime/entity/showtime.go` | L.106 |
| 58 | TC-SHOWTIME-ENTITY-05a | `IsOngoing()` — Status ONGOING | `Status=ONGOING` | `true` | ✅ PASS | Đang chiếu | `movie-service/internal/module/showtime/entity/showtime.go` | L.109-113 |
| 59 | TC-SHOWTIME-ENTITY-05b | `IsOngoing()` — SCHEDULED trong khung giờ | now nằm giữa Start-End | `true` | ✅ PASS | Thực tế đang chiếu | `movie-service/internal/module/showtime/entity/showtime.go` | L.111-112 |
| 60 | TC-SHOWTIME-ENTITY-05c | `IsOngoing()` — COMPLETED | `Status=COMPLETED` | `false` | ✅ PASS | Đã kết thúc | `movie-service/internal/module/showtime/entity/showtime.go` | L.110 |
| 61 | TC-SHOWTIME-ENTITY-06a | `CalculateDuration()` — Đúng thời lượng | `Start=14:00`, `End=16:30` | `150 minutes` | ✅ PASS | EndTime-StartTime | `movie-service/internal/module/showtime/entity/showtime.go` | L.115-117 |
| 62 | TC-SHOWTIME-ENTITY-07a | `CreateShowtimeRequest.IsValid()` — Hợp lệ | Đủ field, EndTime>StartTime | `true` | ✅ PASS | Request OK | `movie-service/internal/module/showtime/entity/types.go` | L.171-182 |
| 63 | TC-SHOWTIME-ENTITY-07b | `CreateShowtimeRequest.IsValid()` — MovieId="" | `MovieId=""` | `false` | ✅ PASS | Validate đầu vào | `movie-service/internal/module/showtime/entity/types.go` | L.172-174 |
| 64 | TC-SHOWTIME-ENTITY-07c | `CreateShowtimeRequest.IsValid()` — BasePrice âm | `BasePrice=-100` | `false` | ✅ PASS | Giá < 0 | `movie-service/internal/module/showtime/entity/types.go` | L.175-177 |
| 65 | TC-SHOWTIME-ENTITY-07d | `CreateShowtimeRequest.IsValid()` — EndTime=StartTime | `EndTime==StartTime` | `false` | ✅ PASS | Thời lượng=0 | `movie-service/internal/module/showtime/entity/types.go` | L.178-180 |
| 66 | TC-SHOWTIME-ENTITY-08a | `ToShowtime()` — Truncate giờ & status=SCHEDULED | `Start=14:20`, `End=16:45` | `Start=14:00`, `End=16:30`, `Status=SCHEDULED` | ✅ PASS | Chuẩn hóa thời gian | `movie-service/internal/module/showtime/entity/types.go` | L.152-169 |
| 67 | TC-SHOWTIME-ENTITY-08b | `ToShowtime()` — Auto-sửa EndTime nếu không hợp lệ | `Start=14:20→14:00`, `End=14:10→14:00` (equal) | `EndTime=16:00` (+2h) | ✅ PASS | Auto-correct | `movie-service/internal/module/showtime/entity/types.go` | L.156-158 |

---

## 3. Tổng Kết

| Module | Số Test Case | PASS | FAIL | Tỷ lệ |
|--------|-------------|------|------|-------|
| 🎬 Movie Entity | 14 | 14 | 0 | 100% |
| 🏠 Room Entity | 9 | 9 | 0 | 100% |
| 💺 Seat Entity | 16 | 16 | 0 | 100% |
| 🕐 Showtime Entity | 28 | 28 | 0 | 100% |
| **Tổng** | **67** | **67** | **0** | **100%** |

---

## 4. File Test Đã Tạo

| File test | Đường dẫn |
|-----------|-----------|
| `movie_test.go` | `movie-service/internal/module/movie/entity/movie_test.go` |
| `room_test.go` | `movie-service/internal/module/room/entity/room_test.go` |
| `seat_test.go` | `movie-service/internal/module/seat/entity/seat_test.go` |
| `showtime_test.go` | `movie-service/internal/module/showtime/entity/showtime_test.go` |

## 5. Lệnh Chạy

```bash
cd movie-service
go test ./internal/module/movie/entity/... -v
go test ./internal/module/room/entity/... -v
go test ./internal/module/seat/entity/... -v
go test ./internal/module/showtime/entity/... -v
```

Hoặc dùng script: **chạy `run_entity_tests.bat`** tại thư mục gốc dự án.
