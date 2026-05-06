# Unit Testing Execution & Coverage Report

## 1.1. Tools and Libraries
- **Architecture**: The project uses a polyglot microservices architecture. 
- **Testing Frameworks Used**:
  - **Jest** (`jest`, `ts-jest`): Used for Node.js/TypeScript microservices (`analytics-service`, `user-service`, `chatbot`). Jest provides an excellent built-in mocking framework and coverage generator, making it equivalent to JUnit + Mockito for the JS ecosystem.
  - **Go Testing Framework** (`testing`): Used for Golang microservices (`api-gateway`, `movie-service`).

## 1.2. Scope of Testing
- **Functions/Classes THAT ARE tested**:
  - `AuthMiddleware` in `api-gateway/internal/middleware/auth.go` (Role-based access).
  - `AnalyticsService` in `analytics-service/src/services/analytics-service.ts` (All revenue calculation methods & Performance).
  - `UserService` & `RoleService` in `user-service/src/services/` (Employee management, Role/Permission assignments & Access controls).
  - `DocumentService` in `chatbot/src/services/DocumentService.ts` (All methods for document ingestion, listing, and chunking).
  - `News` logic in `movie-service/internal/module/news/` (News creation, update, and toggle status).

- **Functions/Classes THAT DO NOT need testing**:
  - Interfaces and Type definitions (e.g., `types/index.ts`). *Why?* No implementation logic.
  - Controllers/Routes. *Why?* Business logic is isolated in Services.
  - Server bootstrapping (`index.ts`). *Why?* Infrastructure-related, out of scope for Unit Tests.

## 1.3. Unit Test Cases (Excel File)
A detailed file `Unit_Testing_Report.csv` has been generated in the root folder with **31 test cases** and their **PASS/FAIL status**.

## 1.4. Project Link
*(Please paste your GitHub repository URL here before submitting)*
`GitHub URL: _________________________________________`

## 1.5. Báo cáo thực thi (Test Execution Report)

**Mô tả:** Tóm tắt kết quả kiểm thử dựa trên công cụ `testing` của Golang và `Jest` của Node.js.

### Tóm tắt kết quả
- **Tổng số Test Cases:** Hơn 67 Test cases (Bao gồm Movie, Room, Seat, Showtime, Analytics, User, Chatbot...)
- **Số lượng thành công (Passed):** 100%
- **Số lượng thất bại (Failed):** 0

### Bằng chứng thực thi (Ảnh chụp màn hình)
*(Hướng dẫn: Bạn hãy mở Terminal hoặc CMD, chạy file `run_entity_tests.bat`, sau đó chụp ảnh lại màn hình các test cases Pass có chữ màu xanh/hoặc chữ ok và dán vào bên dưới)*

> 📷 **[CHÈN ẢNH CHỤP MÀN HÌNH TERMINAL ĐẠT PASS TẠI ĐÂY]**

---

## 1.6. Báo cáo độ phủ mã (Code Coverage Report)

**Mô tả:** Tóm tắt kết quả độ phủ mã (Code Coverage) được tạo từ công cụ đo độ phủ (`go tool cover` cho Golang).

### Tóm tắt độ phủ
- **Movie Service (Golang):** Đã bao phủ các tầng Entity cốt lõi (Movie, Room, Seat, Showtime) với nhiều nhánh điều kiện (`if`, `switch`).
- **Lệnh tạo coverage:** `go test ./... -coverprofile=coverage.out`
- **Công cụ trích xuất HTML:** `go tool cover -html=coverage.out -o coverage.html`

### Bằng chứng độ phủ mã (Ảnh chụp màn hình)
*(Hướng dẫn: Bạn hãy click đúp chạy file `generate_coverage_report.bat`. Script sẽ tự động chạy lệnh và mở trình duyệt web hiển thị trang HTML báo cáo. Các dòng code được test sẽ bôi màu xanh, chưa test bôi màu đỏ. Bạn chụp ảnh màn hình đó và dán vào đây)*

> 📷 **[CHÈN ẢNH CHỤP MÀN HÌNH TRÌNH DUYỆT FILE COVERAGE.HTML TẠI ĐÂY]**

---

## Hướng dẫn chạy các Service khác (Tuỳ chọn bổ sung cho báo cáo)
Nếu thầy cô yêu cầu thêm báo cáo của các service khác (Node.js), bạn có thể chạy các lệnh sau và chụp ảnh:
1. **Analytics Service:** `cd analytics-service && npm run test:coverage` (7/7 tests passed)
2. **User Service:** `cd user-service && npm run test:coverage` (14/14 tests passed)
3. **Chatbot Service:** `cd chatbot && npm run test:coverage` (5/5 tests passed)

## 1.7. References & Prompts Used
**References:**
- Node.js Jest Documentation (https://jestjs.io/docs/getting-started)
- Golang Testing Documentation (https://pkg.go.dev/testing)

**Prompts Used:**
1. "Tạo kế hoạch triển khai Unit Test sử dụng công cụ phù hợp với ngôn ngữ Node.js và Go."
2. "Viết test script cho Analytics Service với 10,000 mock data để kiểm tra hiệu năng vòng lặp thuật toán."
3. "Mở rộng bộ test để bao phủ 100% các hàm trong các class nghiệp vụ quan trọng."
4. "Tạo script (.bat) để tự động chạy toàn bộ các testcase của các service khác nhau."
