# 📋 Phân Tích File & Thư Mục Cần Test - Chức năng Quản Lý Rạp Chiếu Phim

## Tổng quan kiến trúc

Dự án sử dụng kiến trúc **Microservices** viết bằng **Go (Golang)**, theo pattern **Clean Architecture** gồm 4 tầng:

```mermaid
graph TB
    A["Transport (REST API)"] --> B["Business Logic"]
    B --> C["Repository (Database)"]
    B --> D["Entity (Models)"]
```

> [!IMPORTANT]
> Tất cả 4 chức năng quản lý (Phim, Phòng chiếu, Ghế ngồi, Lịch chiếu) đều nằm trong **`movie-service`** — đây là service chính cần test.

---

## 🎯 Danh Sách Chi Tiết Các File Cần Test

### 1. 🎬 Quản Lý Phim (Movie Management)

| Tầng | Đường dẫn file | Vai trò | Số dòng |
|------|---------------|---------|---------|
| **Entity** | `movie-service/internal/module/movie/entity/movie.go` | Định nghĩa struct `Movie`, `Genre`, `MovieGenre`, hàm `IsValid()`, `CanTransitionTo()` | 76 |
| **Entity** | `movie-service/internal/module/movie/entity/types.go` | Request/Response DTOs, hàm chuyển đổi `ToEntity()`, `ToMovieResponse()` | 163 |
| **Business** | `movie-service/internal/module/movie/business/business.go` | Logic nghiệp vụ: CRUD Movie, validate status transition, cache invalidation | 297 |
| **Business** | `movie-service/internal/module/movie/business/const.go` | Cache key patterns & TTL constants | 45 |
| **Repository** | `movie-service/internal/module/movie/repository/postgres/repository.go` | Truy vấn DB: Create, Read, Update, Delete movie + genres | 244 |
| **Transport** | `movie-service/internal/module/movie/transport/rest/api.go` | REST API handlers: GET, POST, PUT, DELETE endpoints | 223 |
| **Transport** | `movie-service/internal/module/movie/transport/grpc/grpc.go` | gRPC service handler | - |

#### Các hàm/method cần test trong module Movie:

| Hàm | File | Mô tả |
|-----|------|-------|
| `Movie.IsValid()` | entity/movie.go | Validate: title != "" && duration > 0 |
| `Movie.CanTransitionTo()` | entity/movie.go | UPCOMING→SHOWING→ENDED |
| `CreateMovieRequest.ToEntity()` | entity/types.go | Chuyển DTO → Entity |
| `ToMovieResponse()` | entity/types.go | Chuyển Entity → Response DTO |
| `ToMoviesResponse()` | entity/types.go | Chuyển list + paging |
| `GetMovieById()` | business/business.go | Lấy phim theo ID, có cache |
| `GetMovies()` | business/business.go | Danh sách phim, phân trang, tìm kiếm |
| `CreateMovie()` | business/business.go | Tạo phim mới, validate, invalidate cache |
| `UpdateMovie()` | business/business.go | Cập nhật phim, check status transition |
| `DeleteMovie()` | business/business.go | Xóa phim, invalidate cache |
| `UpdateMovieStatus()` | business/business.go | Thay đổi trạng thái phim |
| `ValidateMovieForShowtime()` | business/business.go | Kiểm tra phim đang chiếu |
| `GetGenres()` | business/business.go | Lấy danh sách thể loại |
| `GetMovieStats()` | business/business.go | Thống kê phim theo trạng thái |

---

### 2. 🏠 Quản Lý Phòng Chiếu (Room Management)

| Tầng | Đường dẫn file | Vai trò | Số dòng |
|------|---------------|---------|---------|
| **Entity** | `movie-service/internal/module/room/entity/room.go` | Struct `Room`, enum `RoomStatus`/`RoomType`, hàm `IsValid()` | 43 |
| **Entity** | `movie-service/internal/module/room/entity/types.go` | Request/Response DTOs, hàm `ToRoom()`, `ToRoomResponse()` | 83 |
| **Business** | `movie-service/internal/module/room/business/business.go` | Logic nghiệp vụ: CRUD Room, check trùng số phòng, validate | 246 |
| **Business** | `movie-service/internal/module/room/business/const.go` | Cache key constants | - |
| **Repository** | `movie-service/internal/module/room/repository/postgres/repository.go` | Truy vấn DB: CRUD, check `ExistsByRoomNumber` | 183 |
| **Transport** | `movie-service/internal/module/room/transport/rest/api.go` | REST API handlers | 196 |

#### Các hàm/method cần test trong module Room:

| Hàm | File | Mô tả |
|-----|------|-------|
| `Room.IsValid()` | entity/room.go | Validate: roomNumber > 0 && capacity > 0 |
| `CreateRoomRequest.ToRoom()` | entity/types.go | Chuyển DTO → Entity, default status = ACTIVE |
| `ToRoomResponse()` / `ToRoomsResponse()` | entity/types.go | Chuyển Entity → Response |
| `GetRoomById()` | business/business.go | Lấy phòng theo ID |
| `GetRooms()` | business/business.go | Danh sách phòng, filter theo type/status |
| `CreateRoom()` | business/business.go | Tạo phòng, check trùng số phòng |
| `UpdateRoom()` | business/business.go | Cập nhật phòng (partial update) |
| `DeleteRoom()` | business/business.go | Xóa phòng |
| `UpdateRoomStatus()` | business/business.go | Thay đổi trạng thái phòng |
| `ValidateRoomForShowtime()` | business/business.go | Kiểm tra phòng ACTIVE |

---

### 3. 💺 Quản Lý Ghế Ngồi (Seat Management)

| Tầng | Đường dẫn file | Vai trò | Số dòng |
|------|---------------|---------|---------|
| **Entity** | `movie-service/internal/module/seat/entity/seat.go` | Struct `Seat`, enum `SeatType`/`SeatStatus`, `IsValid()`, `CalculatePrice()`, `GetSeatTypePriceMultiplier()` | 62 |
| **Entity** | `movie-service/internal/module/seat/entity/types.go` | Request/Response DTOs, `ToSeat()`, `ToSeatResponse()` | 94 |
| **Business** | `movie-service/internal/module/seat/business/business.go` | Logic nghiệp vụ: CRUD Seat, check trùng vị trí, locked seats | 325 |
| **Business** | `movie-service/internal/module/seat/business/const.go` | Cache key constants | - |
| **Repository** | `movie-service/internal/module/seat/repository/postgres/repository.go` | Truy vấn DB: CRUD, `ExistsBySeatPosition`, `GetByIDs` | 216 |
| **Transport** | `movie-service/internal/module/seat/transport/rest/api.go` | REST API handlers | 212 |

#### Các hàm/method cần test trong module Seat:

| Hàm | File | Mô tả |
|-----|------|-------|
| `Seat.IsValid()` | entity/seat.go | Validate: roomId, seatNumber, rowNumber != "" |
| `GetSeatTypePriceMultiplier()` | entity/seat.go | REGULAR=1.0, VIP=1.5, COUPLE=2.5 |
| `Seat.CalculatePrice()` | entity/seat.go | basePrice * multiplier |
| `CreateSeatRequest.ToSeat()` | entity/types.go | Chuyển DTO → Entity |
| `ToSeatResponse()` / `ToSeatsResponse()` | entity/types.go | Chuyển Entity → Response |
| `GetSeatById()` | business/business.go | Lấy ghế theo ID |
| `GetSeatsByIds()` | business/business.go | Lấy nhiều ghế theo IDs |
| `GetSeats()` | business/business.go | Danh sách ghế, filter nhiều điều kiện |
| `GetLockedSeatsByShowtime()` | business/business.go | Ghế đang bị lock cho suất chiếu |
| `CreateSeat()` | business/business.go | Tạo ghế, check trùng vị trí |
| `UpdateSeat()` | business/business.go | Cập nhật ghế (partial update) |
| `DeleteSeat()` | business/business.go | Xóa ghế |
| `UpdateSeatStatus()` | business/business.go | Thay đổi trạng thái ghế |

---

### 4. 🕐 Quản Lý Lịch Chiếu (Showtime Management)

| Tầng | Đường dẫn file | Vai trò | Số dòng |
|------|---------------|---------|---------|
| **Entity** | `movie-service/internal/module/showtime/entity/showtime.go` | Struct `Showtime`, enum Status/Format, `IsValid()`, `TruncateToHalfHour()`, `IsUpcoming()`, `IsOngoing()`, `CalculateDuration()` | 118 |
| **Entity** | `movie-service/internal/module/showtime/entity/types.go` | Request/Response DTOs, `ToShowtime()`, `ToShowtimeResponse()`, `CreateShowtimeRequest.IsValid()` | 183 |
| **Business** | `movie-service/internal/module/showtime/business/business.go` | Logic nghiệp vụ: CRUD Showtime, validate movie/room, check time conflict | 359 |
| **Business** | `movie-service/internal/module/showtime/business/const.go` | Cache key constants | - |
| **Repository** | `movie-service/internal/module/showtime/repository/postgres/repository.go` | Truy vấn DB: CRUD, `CheckConflict`, `GetUpcoming`, `GetByMovie` | 303 |
| **Transport** | `movie-service/internal/module/showtime/transport/rest/api.go` | REST API handlers | 253 |

#### Các hàm/method cần test trong module Showtime:

| Hàm | File | Mô tả |
|-----|------|-------|
| `Showtime.IsValid()` | entity/showtime.go | Validate movieId, roomId, basePrice, time range |
| `TruncateToHalfHour()` | entity/showtime.go | Làm tròn thời gian đến 00 hoặc 30 phút |
| `Showtime.IsActiveStatus()` | entity/showtime.go | SCHEDULED hoặc ONGOING |
| `Showtime.IsUpcoming()` | entity/showtime.go | SCHEDULED && chưa đến giờ chiếu |
| `Showtime.IsOngoing()` | entity/showtime.go | Đang trong thời gian chiếu |
| `Showtime.CalculateDuration()` | entity/showtime.go | Tính thời lượng |
| `CreateShowtimeRequest.IsValid()` | entity/types.go | Validate request tạo lịch chiếu |
| `CreateShowtimeRequest.ToShowtime()` | entity/types.go | Chuyển DTO → Entity, truncate time |
| `ToShowtimeResponse()` / `ToShowtimeBookingResponse()` | entity/types.go | Chuyển Entity → Response |
| `GetShowtimeById()` | business/business.go | Lấy lịch chiếu theo ID |
| `GetShowtimes()` | business/business.go | Danh sách lịch chiếu, filter đa dạng |
| `GetUpcomingShowtimes()` | business/business.go | Lịch chiếu sắp tới |
| `CreateShowtime()` | business/business.go | Tạo lịch chiếu: validate movie SHOWING, room ACTIVE, check conflict thời gian, không tạo trong quá khứ |
| `UpdateShowtime()` | business/business.go | Cập nhật lịch chiếu (partial update) |
| `DeleteShowtime()` | business/business.go | Xóa lịch chiếu |
| `UpdateShowtimeStatus()` | business/business.go | Thay đổi trạng thái lịch chiếu |
| `CheckTimeConflict()` | business/business.go | Kiểm tra trùng lịch cùng phòng |

---

## 📁 Tóm Tắt: Tổng Số File Cần Test

| Module | Entity | Business | Repository | Transport | **Tổng** |
|--------|--------|----------|------------|-----------|----------|
| 🎬 Movie | 2 files | 2 files | 1 file | 2 files (REST + gRPC) | **7** |
| 🏠 Room | 2 files | 2 files | 1 file | 1 file | **6** |
| 💺 Seat | 2 files | 2 files | 1 file | 1 file | **6** |
| 🕐 Showtime | 2 files | 2 files | 1 file | 1 file | **6** |
| **Tổng cộng** | **8** | **8** | **4** | **5** | **25 files** |

---

## 🗂️ Thư Mục Chính Cần Test

```
movie-service/internal/module/
├── movie/          ← Quản lý phim
│   ├── entity/     ← 2 files (movie.go, types.go)
│   ├── business/   ← 2 files (business.go, const.go)
│   ├── repository/postgres/ ← 1 file (repository.go)
│   └── transport/
│       ├── rest/   ← 1 file (api.go)
│       └── grpc/   ← 1 file (grpc.go)
├── room/           ← Quản lý phòng chiếu
│   ├── entity/     ← 2 files (room.go, types.go)
│   ├── business/   ← 2 files (business.go, const.go)
│   ├── repository/postgres/ ← 1 file (repository.go)
│   └── transport/rest/ ← 1 file (api.go)
├── seat/           ← Quản lý ghế ngồi
│   ├── entity/     ← 2 files (seat.go, types.go)
│   ├── business/   ← 2 files (business.go, const.go)
│   ├── repository/postgres/ ← 1 file (repository.go)
│   └── transport/rest/ ← 1 file (api.go)
└── showtime/       ← Quản lý lịch chiếu
    ├── entity/     ← 2 files (showtime.go, types.go)
    ├── business/   ← 2 files (business.go, const.go)
    ├── repository/postgres/ ← 1 file (repository.go)
    └── transport/rest/ ← 1 file (api.go)
```

---

## ⚡ Khuyến Nghị Ưu Tiên Test

> [!TIP]
> **Ưu tiên test theo thứ tự sau:**

1. **Entity layer (validation)** — Test các hàm `IsValid()`, `CanTransitionTo()`, `CalculatePrice()`, `TruncateToHalfHour()` vì chúng là pure functions, dễ test nhất
2. **Business layer (logic nghiệp vụ)** — Test CRUD operations, error handling, validation logic, cache invalidation. Cần mock Repository interface
3. **Transport layer (API handlers)** — Test request parsing, response formatting, error mapping
4. **Repository layer** — Test truy vấn DB (cần test database hoặc mock DB)

> [!WARNING]
> Module **Showtime** có logic phức tạp nhất (phụ thuộc cả Movie và Room business), nên cần test kỹ nhất, đặc biệt:
> - Validate phim phải ở trạng thái `SHOWING`
> - Validate phòng phải ở trạng thái `ACTIVE`
> - Check conflict thời gian trong cùng phòng
> - Không cho tạo lịch chiếu trong quá khứ
