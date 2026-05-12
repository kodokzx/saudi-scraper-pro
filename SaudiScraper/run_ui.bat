@echo off
title Saudi Scraper UI Server
echo ========================================================
echo Menginisialisasi UI Web Scraper...
echo ========================================================

:: Pastikan Python terinstall
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python tidak terdeteksi. Pastikan Python sudah terinstall dan ditambahkan ke PATH.
    pause
    exit /b
)

:: Install dependencies
echo [1/3] Menginstall library (Flask, dll)...
pip install -r requirements.txt -q
if %errorlevel% neq 0 (
    echo [ERROR] Gagal menginstall library.
    pause
    exit /b
)

echo [2/3] Membuka Browser...
:: Delay sedikit lalu buka browser (start "" url)
start "" "http://127.0.0.1:5000"

echo [3/3] Menjalankan Server Lokal...
echo JANGAN TUTUP JENDELA INI SELAMA ANDA MENGGUNAKAN APLIKASI
echo ========================================================
python app.py

pause
