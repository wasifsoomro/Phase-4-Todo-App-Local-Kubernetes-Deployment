@echo off
echo.
echo ========================================
echo Stopping Todo Chatbot Application
echo ========================================
echo.

docker-compose -f docker-compose-local.yml down

echo.
echo ========================================
echo Application stopped!
echo ========================================
echo.

pause