@echo off
echo ========================================
echo  SimpleLMS Todo App - Docker Setup
echo ========================================
echo.

echo [1/4] Building Docker containers...
docker-compose up --build -d

echo.
echo [2/4] Waiting for PostgreSQL to be ready...
timeout /t 10 /nobreak

echo.
echo [3/4] Running database migrations...
docker-compose exec django python manage.py migrate

echo.
echo [4/4] Setting up admin user...
docker-compose exec django python set_admin_password.py

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Todo App is running at: http://localhost:8001/todo/
echo Admin Panel: http://localhost:8001/admin/
echo.
echo Login with:
echo   Username: admin
echo   Password: admin123
echo.
echo Press any key to view logs (Ctrl+C to exit)...
pause >nul
docker-compose logs -f

