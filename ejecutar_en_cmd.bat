@echo off
chcp 65001 >nul
title Actividad 1 - Aramis Demaria - E.E.S.T N° 1 - Prof. Yamil Ganduglia - Grupo A
cd /d "C:\Users\july2\Desktop\Actividad-1"
set "PATH=C:\tools\winlibs\mingw64\bin;%PATH%"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
mode con: cols=110 lines=40 >nul 2>&1
color 0F
cls

echo  ACTIVIDAD 1 - CALCULADORA DE EDAD - Aramis Demaria
echo  E.E.S.T N° 1 - Prof. Yamil Ganduglia - Grupo A
echo [1] COMPILACION C++
echo ^> g++ proyecto_cpp\calculadoraEdad.cpp -o proyecto_cpp\calculadoraEdad.exe
g++ proyecto_cpp\calculadoraEdad.cpp -o proyecto_cpp\calculadoraEdad.exe
if errorlevel 1 (
    echo [ERROR] No se pudo compilar el programa C++.
    echo Presione una tecla para cerrar.
    pause >nul
    exit /b 1
)
echo Compilacion exitosa.
echo [2] EJECUCION C++
echo ^> proyecto_cpp\calculadoraEdad.exe
echo Entrada: 15 3 2008
echo 15 3 2008| proyecto_cpp\calculadoraEdad.exe
echo [3] EJECUCION PYTHON
echo ^> python proyecto_python\calculadoraEdad.py
echo Entrada: 15 / 3 / 2008
(echo 15& echo 3& echo 2008) | python proyecto_python\calculadoraEdad.py
echo  Captura completa. Presiona una tecla para cerrar la ventana.
pause >nul
