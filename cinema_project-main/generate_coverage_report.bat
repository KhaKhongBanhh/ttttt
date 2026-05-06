@echo off
echo ============================================================
echo   GENERATE CODE COVERAGE REPORT - MOVIE SERVICE
echo ============================================================
echo.

cd /d "%~dp0movie-service"

echo [1/3] Running Unit Tests and calculating coverage...
go test ./internal/module/movie/entity/... ./internal/module/room/entity/... ./internal/module/seat/entity/... ./internal/module/showtime/entity/... -v -coverprofile=coverage.out
echo.

echo [2/3] Generating HTML report...
go tool cover -html=coverage.out -o coverage.html
echo.

echo [3/3] Opening browser... Please TAKE A SCREENSHOT for your report!
start coverage.html

echo.
echo ============================================================
echo   DONE!
echo ============================================================
pause
