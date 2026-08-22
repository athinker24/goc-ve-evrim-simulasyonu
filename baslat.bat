@echo off
title Goc ve Evrim Simulasyonu
cd /d "%~dp0"
start "" http://localhost:8777/
python -m http.server 8777
