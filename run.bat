@echo off
title MediPredict AI - Symptom-Driven Disease & Drug Prediction Web System
echo ======================================================================
echo Launching MediPredict AI Clinical Web Application...
echo Web Address : http://127.0.0.1:5000
echo Demo Login  : doctor@hospital.com ^| Password: doctor123
echo ======================================================================
start "" http://127.0.0.1:5000
python app.py
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Web application stopped with error code: %ERRORLEVEL%
    pause
)