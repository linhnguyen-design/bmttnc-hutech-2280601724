@echo off
setlocal

echo Generating SSL certificate...

openssl req -x509 -nodes -days 365 ^
-newkey rsa:2048 ^
-keyout server-key.key ^
-out server-cert.crt ^
-config server-cert.cnf

if errorlevel 1 (
    echo.
    echo ERROR: Certificate generation failed!
    pause
    exit /b 1
)

echo.
echo Certificate generation completed successfully!

if exist server-cert.crt (
    echo Created: server-cert.crt
)

if exist server-key.key (
    echo Created: server-key.key
)

pause
