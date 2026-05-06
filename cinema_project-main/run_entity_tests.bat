@echo off
echo ============================================================
echo   UNIT TEST RUNNER - Cinema Management System (movie-service)
echo ============================================================
echo.

cd /d "%~dp0movie-service"

echo [1/4] Testing: Movie Entity (entity/movie.go ^& entity/types.go)
go test ./internal/module/movie/entity/... -v -count=1
echo.

echo [2/4] Testing: Room Entity (entity/room.go ^& entity/types.go)
go test ./internal/module/room/entity/... -v -count=1
echo.

echo [3/4] Testing: Seat Entity (entity/seat.go ^& entity/types.go)
go test ./internal/module/seat/entity/... -v -count=1
echo.

echo [4/4] Testing: Showtime Entity (entity/showtime.go ^& entity/types.go)
go test ./internal/module/showtime/entity/... -v -count=1
echo.

echo ============================================================
echo   ALL ENTITY TESTS COMPLETE
echo ============================================================
pause
