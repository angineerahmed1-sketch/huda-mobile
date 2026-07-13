@echo off
chcp 65001 > nul
title مركز الهدى للموبايل
echo.
echo  ╔══════════════════════════════════════╗
echo  ║    مركز الهدى للموبايل - جاري التشغيل   ║
echo  ╚══════════════════════════════════════╝
echo.
echo  [1/2] التحقق من المكتبات...
pip install customtkinter -q
echo  [2/2] تشغيل البرنامج...
echo.
python main.py
if %errorlevel% neq 0 (
    echo.
    echo  [خطأ] فشل تشغيل البرنامج. تأكد من تثبيت Python.
    pause
)
