# Hướng Dẫn Chạy Đồ Án Cinema Booking System

File này hướng dẫn chi tiết cách để khởi động, dừng và quản lý đồ án bằng Docker.

## 1. Khởi động đồ án (Chạy bình thường)
Mở **PowerShell** hoặc **Command Prompt (CMD)**, di chuyển đến thư mục chứa đồ án và chạy lệnh sau:

```powershell
docker-compose up -d
```
*Lưu ý: Lệnh này sẽ chạy các service ngầm (detached mode). Bạn có thể tắt terminal mà đồ án vẫn chạy.*

## 2. Khởi động lại và Build lại code (Rất Quan Trọng)
Nếu bạn có **thay đổi code** hoặc **thay đổi file `.env`**, bạn **BẮT BUỘC** phải thêm cờ `--build` để Docker cập nhật code mới nhất:

```powershell
docker-compose up -d --build
```

## 3. Xem đồ án ở đâu?
Sau khi lệnh chạy xong (chờ khoảng 1-2 phút để các service khởi động hoàn tất), bạn mở trình duyệt và truy cập:
- **Giao diện người dùng (Frontend):** http://localhost
- **API Gateway:** http://localhost:8000

## 4. Cách xem Log (khi bị lỗi 500, 404, v.v...)
Nếu có tính năng nào không hoạt động, bạn có thể xem log của service đó để biết lỗi chi tiết:

```powershell
# Cú pháp: docker logs <tên-service>
docker logs auth-service
docker logs user-service
docker logs movie-service
docker logs fe
```

## 5. Dừng và Tắt đồ án
Khi không dùng nữa, bạn nên tắt đi để giải phóng RAM cho máy tính:

```powershell
docker-compose down
```

## 6. Xóa toàn bộ dữ liệu (Database & Cache) để làm lại từ đầu
Nếu database bị lỗi hoặc bạn muốn reset sạch sẽ hệ thống:

```powershell
# 1. Tắt và xóa luôn dữ liệu (volumes)
docker-compose down -v

# 2. Khởi động lại đồ án
docker-compose up -d --build

# 3. Chạy lại file seed database (nếu có) trong thư mục migrate
cd migrate
go run main.go reset
```
