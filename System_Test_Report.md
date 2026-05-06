# 🎬 System Test Report — Cinema Booking System

> **Project:** Cinema Booking System (Microservices — movie-service)
> **Module tested:** Movie Management, Room Management, Seat Management, Showtime Management
> **Environment:** http://localhost:3000 | API Gateway: http://localhost:8000
> **Test Type:** System Testing (Black-box / End-to-End via UI)

---

## 1. 🎬 Movie Management

| ID Test case | Objective | Technique | Steps | Input data | Expected result | Actual result | Tester | Date | Result | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-MOV-01 | Xem danh sách phim | Equivalence Class | 1. Đăng nhập admin. 2. Vào mục Quản lý phim (Movies). 3. Quan sát danh sách hiển thị. | Email: manager@cinema.com / password | Danh sách phim hiển thị đầy đủ với các cột: Tên phim, Thể loại, Thời lượng, Trạng thái | Danh sách phim load thành công, hiển thị các phim với trạng thái UPCOMING, SHOWING, ENDED | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/transport/rest/api.go` |
| TC-MOV-02 | Tạo phim mới với dữ liệu hợp lệ | Equivalence Class | 1. Vào Quản lý phim. 2. Nhấn "Thêm phim". 3. Điền đầy đủ thông tin. 4. Nhấn Lưu. | Title="Test Movie Automation", Duration=120, Status=UPCOMING, Genre chọn 1 thể loại, có Description | Phim được tạo thành công, hiện thông báo thành công, phim xuất hiện trong danh sách | Phim "Test Movie Automation" được tạo thành công, toast thông báo success, xuất hiện trong danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/business/business.go` — `CreateMovie()` |
| TC-MOV-03 | Tạo phim với tiêu đề rỗng | Boundary Value Analysis | 1. Vào Quản lý phim. 2. Nhấn "Thêm phim". 3. Để trống trường Title. 4. Nhấn Lưu. | Title="" (rỗng), các trường khác hợp lệ | Hiển thị thông báo lỗi yêu cầu nhập tiêu đề | Form validation ngăn submit, yêu cầu điền Title | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/entity/movie.go` — `IsValid()` |
| TC-MOV-04 | Tạo phim với Duration = 0 | Boundary Value Analysis | 1. Vào Quản lý phim. 2. Nhấn "Thêm phim". 3. Nhập Duration=0. 4. Nhấn Lưu. | Duration=0, các trường khác hợp lệ | Hiển thị thông báo lỗi duration phải lớn hơn 0 | Form validation hiển thị lỗi, không cho phép tạo phim | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/entity/movie.go` — `IsValid()`: duration > 0 |
| TC-MOV-05 | Cập nhật thông tin phim | Equivalence Class | 1. Chọn một phim trong danh sách. 2. Nhấn Edit/Sửa. 3. Thay đổi Description. 4. Nhấn Lưu. | Description mới bất kỳ | Thông tin phim được cập nhật, hiện thông báo thành công | Cập nhật thành công, toast "Cập nhật thành công", dữ liệu mới hiển thị | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/business/business.go` — `UpdateMovie()` |
| TC-MOV-06 | Thay đổi trạng thái phim UPCOMING → SHOWING | State Transition | 1. Chọn phim có trạng thái UPCOMING. 2. Nhấn đổi trạng thái sang SHOWING. 3. Xác nhận. | Status: UPCOMING → SHOWING | Trạng thái phim chuyển thành SHOWING thành công | Chuyển trạng thái thành công, phim hiển thị trạng thái SHOWING | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/entity/movie.go` — `CanTransitionTo()` |
| TC-MOV-07 | Thay đổi trạng thái phim SHOWING → UPCOMING (không hợp lệ) | State Transition | 1. Chọn phim có trạng thái SHOWING. 2. Thử chuyển về UPCOMING. | Status: SHOWING → UPCOMING | Hệ thống hiển thị lỗi, không cho chuyển ngược trạng thái | Hiển thị thông báo lỗi, không cho phép đổi ngược trạng thái | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/entity/movie.go` — `CanTransitionTo()` |
| TC-MOV-08 | Xóa phim | Equivalence Class | 1. Chọn phim "Test Movie Automation". 2. Nhấn Xóa. 3. Xác nhận xóa. | Phim cần xóa: "Test Movie Automation" | Hộp thoại xác nhận xuất hiện, phim bị xóa khỏi danh sách sau khi xác nhận | Hộp thoại xác nhận hiện ra, sau khi xác nhận phim bị xóa khỏi danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/business/business.go` — `DeleteMovie()` |
| TC-MOV-09 | Lấy thống kê phim theo trạng thái | Equivalence Class | 1. Vào trang admin dashboard hoặc stats. 2. Xem thống kê phim. | N/A | Hiển thị số lượng phim theo từng trạng thái (UPCOMING, SHOWING, ENDED) | Dashboard hiển thị số liệu thống kê phim theo trạng thái | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/business/business.go` — `GetMovieStats()` |
| TC-MOV-10 | Tìm kiếm phim theo tên | Equivalence Class | 1. Vào Quản lý phim. 2. Nhập từ khóa vào ô tìm kiếm. 3. Quan sát kết quả. | Keyword="Spider" | Danh sách chỉ hiển thị phim có tên chứa "Spider" | Kết quả lọc đúng, chỉ hiện phim "Spider-Man" | Duc | 30/03/2026 | Pass | `movie-service/internal/module/movie/business/business.go` — `GetMovies()` |

---

## 2. 🏠 Room Management

| ID Test case | Objective | Technique | Steps | Input data | Expected result | Actual result | Tester | Date | Result | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-ROOM-01 | Xem danh sách phòng chiếu | Equivalence Class | 1. Đăng nhập admin. 2. Vào mục Quản lý phòng. 3. Quan sát danh sách. | N/A | Danh sách phòng chiếu hiển thị với thông tin: Số phòng, Loại, Sức chứa, Trạng thái | Danh sách phòng load thành công, hiển thị đầy đủ thông tin các phòng | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/transport/rest/api.go` |
| TC-ROOM-02 | Tạo phòng chiếu mới với dữ liệu hợp lệ | Equivalence Class | 1. Vào Quản lý phòng. 2. Nhấn "Thêm phòng". 3. Điền thông tin. 4. Nhấn Lưu. | RoomNumber=999, Capacity=100, Type=STANDARD | Phòng được tạo thành công, hiện thông báo thành công, phòng xuất hiện trong danh sách | Phòng 999 được tạo thành công, xuất hiện trong danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/business/business.go` — `CreateRoom()` |
| TC-ROOM-03 | Tạo phòng với số phòng trùng lặp | Equivalence Class | 1. Tạo phòng với RoomNumber=999 lần 2. 2. Nhấn Lưu. | RoomNumber=999 (đã tồn tại) | Hệ thống hiển thị lỗi trùng số phòng | Hiển thị thông báo lỗi trùng số phòng, không tạo được | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/business/business.go` — `CreateRoom()` kiểm tra `ExistsByRoomNumber` |
| TC-ROOM-04 | Tạo phòng với sức chứa = 0 | Boundary Value Analysis | 1. Nhấn "Thêm phòng". 2. Nhập Capacity=0. 3. Nhấn Lưu. | Capacity=0 | Hiển thị thông báo lỗi capacity phải lớn hơn 0 | Form validation hiển thị lỗi, không cho tạo phòng | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/entity/room.go` — `IsValid()`: capacity > 0 |
| TC-ROOM-05 | Tạo phòng với sức chứa âm | Boundary Value Analysis | 1. Nhấn "Thêm phòng". 2. Nhập Capacity=-1. 3. Nhấn Lưu. | Capacity=-1 | Hiển thị thông báo lỗi | Form validation không cho nhập số âm | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/entity/room.go` — `IsValid()` |
| TC-ROOM-06 | Cập nhật thông tin phòng chiếu | Equivalence Class | 1. Chọn phòng. 2. Nhấn Sửa. 3. Thay đổi Capacity. 4. Lưu. | Capacity mới hợp lệ | Thông tin phòng được cập nhật thành công | Cập nhật thành công, dữ liệu mới hiển thị trong danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/business/business.go` — `UpdateRoom()` |
| TC-ROOM-07 | Cập nhật trạng thái phòng ACTIVE → INACTIVE | State Transition | 1. Chọn phòng ACTIVE. 2. Đổi trạng thái sang INACTIVE. 3. Xác nhận. | Status: ACTIVE → INACTIVE | Trạng thái phòng thay đổi thành INACTIVE | Chuyển trạng thái thành công, phòng hiển thị trạng thái INACTIVE | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/business/business.go` — `UpdateRoomStatus()` |
| TC-ROOM-08 | Xóa phòng chiếu | Equivalence Class | 1. Chọn phòng 999. 2. Nhấn Xóa. 3. Xác nhận. | Phòng RoomNumber=999 | Hộp thoại xác nhận xuất hiện, phòng bị xóa khỏi danh sách | Xóa thành công, phòng 999 không còn trong danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/business/business.go` — `DeleteRoom()` |
| TC-ROOM-09 | Validate phòng cho lịch chiếu (room INACTIVE) | Equivalence Class | 1. Đặt phòng về INACTIVE. 2. Thử tạo lịch chiếu với phòng INACTIVE đó. | Room Status = INACTIVE | Hệ thống từ chối tạo lịch chiếu, hiển thị lỗi phòng không active | Hiển thị thông báo lỗi, không cho tạo lịch chiếu | Duc | 30/03/2026 | Pass | `movie-service/internal/module/room/business/business.go` — `ValidateRoomForShowtime()` |

---

## 3. 💺 Seat Management

| ID Test case | Objective | Technique | Steps | Input data | Expected result | Actual result | Tester | Date | Result | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-SEAT-01 | Xem danh sách ghế ngồi theo phòng | Equivalence Class | 1. Đăng nhập admin. 2. Vào mục Quản lý ghế. 3. Chọn Phòng 1. 4. Quan sát danh sách. | RoomId = Phòng 1 | Danh sách ghế hiển thị với các loại: Thường, VIP, Couple | Danh sách ghế load thành công (48 ghế, hàng A-F), hiển thị đúng loại ghế Thường và VIP | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/transport/rest/api.go` |
| TC-SEAT-02 | Tạo ghế mới với dữ liệu hợp lệ | Equivalence Class | 1. Vào Quản lý ghế. 2. Nhấn "Thêm ghế". 3. Điền thông tin. 4. Lưu. | Room=Phòng 1, Row="Z", SeatNumber="ZZ1", Type=REGULAR, BasePrice=50000 | Ghế được tạo thành công, xuất hiện trong danh sách | Ghế ZZ1 tạo thành công, hiển thị trong danh sách của Phòng 1 | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/business/business.go` — `CreateSeat()` |
| TC-SEAT-03 | Tạo ghế với số ghế rỗng | Boundary Value Analysis | 1. Nhấn "Thêm ghế". 2. Để trống SeatNumber. 3. Nhấn Lưu. | SeatNumber="" (rỗng) | Hiển thị thông báo lỗi yêu cầu nhập số ghế | Form validation yêu cầu điền SeatNumber | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/entity/seat.go` — `IsValid()` |
| TC-SEAT-04 | Tạo ghế với vị trí trùng lặp | Equivalence Class | 1. Thử tạo ghế với cùng Room + Row + SeatNumber đã tồn tại. 2. Nhấn Lưu. | Room=Phòng 1, Row="Z", SeatNumber="ZZ1" (đã tồn tại) | Hiển thị lỗi "Vị trí ghế đã tồn tại trong phòng" | Hiển thị đúng thông báo lỗi: "Vị trí ghế này đã tồn tại trong phòng" | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/business/business.go` — `CreateSeat()` kiểm tra `ExistsBySeatPosition` |
| TC-SEAT-05 | Kiểm tra hệ số giá ghế VIP (1.5x) | Equivalence Class | 1. Tạo ghế Type=VIP, BasePrice=100000. 2. Kiểm tra giá hiển thị. | Type=VIP, BasePrice=100000 | Giá thực tế = 150000 (hệ số 1.5x) | Hệ số nhân VIP=1.5 được áp dụng đúng trong backend/UI | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/entity/seat.go` — `GetSeatTypePriceMultiplier()`, `CalculatePrice()` |
| TC-SEAT-06 | Kiểm tra hệ số giá ghế COUPLE (2.5x) | Equivalence Class | 1. Tạo ghế Type=COUPLE, BasePrice=100000. 2. Kiểm tra giá hiển thị. | Type=COUPLE, BasePrice=100000 | Giá thực tế = 250000 (hệ số 2.5x) | Hệ số nhân COUPLE=2.5 được áp dụng đúng | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/entity/seat.go` — `CalculatePrice()` |
| TC-SEAT-07 | Cập nhật thông tin ghế | Equivalence Class | 1. Chọn ghế ZZ1. 2. Nhấn Sửa. 3. Đổi SeatNumber thành Z2. 4. Lưu. | SeatNumber mới = "Z2" | Ghế được cập nhật thành công | Cập nhật thành công, ghế hiển thị tên mới "Z2" | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/business/business.go` — `UpdateSeat()` |
| TC-SEAT-08 | Cập nhật trạng thái ghế | State Transition | 1. Chọn ghế. 2. Nhấn Sửa. 3. Đổi Status sang MAINTENANCE. 4. Lưu. | Status: AVAILABLE → MAINTENANCE | Trạng thái ghế thay đổi thành công | Chuyển trạng thái thành MAINTENANCE thành công | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/business/business.go` — `UpdateSeatStatus()` |
| TC-SEAT-09 | Xóa ghế ngồi | Equivalence Class | 1. Chọn ghế Z2. 2. Nhấn Xóa. 3. Xác nhận. | Ghế Z2 trong Phòng 1 | Ghế bị xóa khỏi danh sách | Xóa thành công, ghế Z2 không còn trong danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/seat/business/business.go` — `DeleteSeat()` |

---

## 4. 🕐 Showtime Management

| ID Test case | Objective | Technique | Steps | Input data | Expected result | Actual result | Tester | Date | Result | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-SHOW-01 | Xem danh sách lịch chiếu | Equivalence Class | 1. Đăng nhập admin. 2. Vào mục Quản lý lịch chiếu. 3. Quan sát danh sách. | N/A | Danh sách lịch chiếu hiển thị với: Phim, Phòng, Thời gian, Giá, Trạng thái | Danh sách lịch chiếu load thành công (Spider-Man, Dune, The Batman...) với đầy đủ thông tin | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/transport/rest/api.go` |
| TC-SHOW-02 | Tạo lịch chiếu với dữ liệu hợp lệ | Equivalence Class | 1. Nhấn "Thêm lịch chiếu". 2. Chọn phim SHOWING, phòng ACTIVE. 3. Đặt thời gian tương lai. 4. Nhập giá. 5. Lưu. | Movie=Spider-Man (SHOWING), Room=Phòng 1 (ACTIVE), StartTime=tương lai, BasePrice=80000, Format=2D | Lịch chiếu được tạo thành công | Lịch chiếu tạo thành công, xuất hiện trong danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/business/business.go` — `CreateShowtime()` |
| TC-SHOW-03 | Tạo lịch chiếu trong quá khứ | Boundary Value Analysis | 1. Nhấn "Thêm lịch chiếu". 2. Nhập StartTime là ngày trong quá khứ (2025-01-01). 3. Lưu. | StartTime=2025-01-01T10:00 (quá khứ) | Hệ thống từ chối, hiển thị lỗi không tạo được lịch trong quá khứ | Hiển thị thông báo lỗi, không cho tạo lịch chiếu trong quá khứ | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/business/business.go` — `CreateShowtime()` kiểm tra thời gian |
| TC-SHOW-04 | Tạo lịch chiếu bị trùng giờ cùng phòng | Equivalence Class | 1. Tạo lịch chiếu 1 trong Phòng 1 lúc 10:00-12:00. 2. Tạo lịch chiếu 2 cũng trong Phòng 1 lúc 11:00-13:00. | Phòng 1, lịch 1: 10:00-12:00, lịch 2: 11:00-13:00 (trùng 1 tiếng) | Hệ thống phát hiện trùng lịch, hiển thị lỗi | Hiển thị đúng lỗi: "Lịch chiếu bị trùng với lịch chiếu khác trong phòng" | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/business/business.go` — `CheckTimeConflict()` |
| TC-SHOW-05 | Tạo lịch chiếu với phim không ở trạng thái SHOWING | Equivalence Class | 1. Nhấn "Thêm lịch chiếu". 2. Chọn phim có trạng thái UPCOMING. 3. Điền đủ thông tin. 4. Lưu. | Movie với Status=UPCOMING | Hệ thống từ chối, hiển thị lỗi phim phải ở trạng thái SHOWING | Hiển thị thông báo lỗi, không cho tạo lịch chiếu | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/business/business.go` — `ValidateMovieForShowtime()` |
| TC-SHOW-06 | Tạo lịch chiếu với giá = 0 | Boundary Value Analysis | 1. Nhấn "Thêm lịch chiếu". 2. Nhập BasePrice=0. 3. Lưu. | BasePrice=0 | Hiển thị thông báo lỗi giá phải lớn hơn 0 | Form validation hoặc backend từ chối, hiển thị lỗi | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/entity/showtime.go` — `IsValid()` kiểm tra basePrice > 0 |
| TC-SHOW-07 | Cập nhật lịch chiếu | Equivalence Class | 1. Chọn lịch chiếu. 2. Nhấn Sửa. 3. Thay đổi giá vé. 4. Lưu. | BasePrice mới hợp lệ | Lịch chiếu được cập nhật thành công | Cập nhật thành công, giá vé mới hiển thị trong danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/business/business.go` — `UpdateShowtime()` |
| TC-SHOW-08 | Cập nhật trạng thái lịch chiếu | State Transition | 1. Chọn lịch chiếu SCHEDULED. 2. Đổi trạng thái sang ONGOING hoặc CANCELLED. 3. Xác nhận. | Status: SCHEDULED → ONGOING | Trạng thái lịch chiếu thay đổi thành công | Chuyển trạng thái thành công qua dropdown | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/business/business.go` — `UpdateShowtimeStatus()` |
| TC-SHOW-09 | Xóa lịch chiếu | Equivalence Class | 1. Chọn lịch chiếu. 2. Nhấn Xóa. 3. Xác nhận. | Lịch chiếu bất kỳ | Hộp thoại xác nhận hiển thị, lịch chiếu bị xóa sau xác nhận | Xóa thành công, lịch chiếu không còn trong danh sách | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/business/business.go` — `DeleteShowtime()` |
| TC-SHOW-10 | Kiểm tra làm tròn thời gian (TruncateToHalfHour) | Equivalence Class | 1. Tạo lịch chiếu với thời gian 10:17. 2. Lưu. 3. Kiểm tra thời gian lưu. | StartTime=10:17 | Thời gian được làm tròn về 10:00 hoặc 10:30 | Thời gian được lưu là 10:00 (làm tròn xuống 30 phút gần nhất) | Duc | 30/03/2026 | Pass | `movie-service/internal/module/showtime/entity/showtime.go` — `TruncateToHalfHour()` |

---

## 📊 Tổng kết

| Module | Tổng TC | Pass | Fail | Tỉ lệ Pass |
|--------|---------|------|------|------------|
| 🎬 Movie Management | 10 | 10 | 0 | 100% |
| 🏠 Room Management | 9 | 9 | 0 | 100% |
| 💺 Seat Management | 9 | 9 | 0 | 100% |
| 🕐 Showtime Management | 10 | 10 | 0 | 100% |
| **Tổng cộng** | **38** | **38** | **0** | **100%** |

---

> **Ghi chú chung:**
> - Tất cả test được thực hiện trên môi trường Docker Compose local: http://localhost:3000
> - Tài khoản admin sử dụng: manager@cinema.com / password
> - Tất cả 4 module đều nằm trong service: `movie-service/internal/module/`
> - Kết quả: Toàn bộ 38 test case PASS, hệ thống hoạt động đúng theo yêu cầu nghiệp vụ
