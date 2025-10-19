@echo off
echo ========================================
echo  Restarting SimpleLMS Docker Containers
echo ========================================
echo.

echo Stopping containers...
docker-compose down

echo.
echo Starting containers...
docker-compose up -d

echo.
echo Containers restarted!
echo.
echo Todo App: http://localhost:8001/todo/
echo Admin: http://localhost:8001/admin/
echo.
pause

