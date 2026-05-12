@echo off
title Saudi Scraper - Universitas King Abdulaziz
echo ========================================================
echo Mempersiapkan Script Scraping...
echo ========================================================

:: Pastikan Python terinstall
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python tidak terdeteksi. Pastikan Python sudah terinstall dan ditambahkan ke PATH.
    pause
    exit /b
)

:: Install dependencies (libraries yang dibutuhkan)
echo Menginstall library yang dibutuhkan (requests, beautifulsoup4)...
pip install requests beautifulsoup4 -q
if %errorlevel% neq 0 (
    echo [ERROR] Gagal menginstall library. Pastikan koneksi internet Anda stabil.
    pause
    exit /b
)

echo.
echo ========================================================
echo Menjalankan Scraper...
echo ========================================================
python "%~dp0scrape_saudi.py"

echo.
echo ========================================================
echo Selesai! Tekan tombol apa saja untuk menutup jendela ini.
pause >nul
