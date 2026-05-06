@echo off
echo ===================================================
echo   DANG KHOI DONG DO AN CINEMA BOOKING SYSTEM...
echo ===================================================
echo.
echo Dang stop cac container cu (neu co)...
docker-compose down

echo.
echo Dang build va khoi dong cac service moi nhat...
docker-compose up -d --build

echo.
echo ===================================================
echo KHOI DONG THANH CONG!
echo.
echo Ban co the truy cap vao:
echo Frontend: http://localhost
echo API Gateway: http://localhost:8000
echo.
echo De dung do an, vui long chay lenh: docker-compose down
echo ===================================================
pause
