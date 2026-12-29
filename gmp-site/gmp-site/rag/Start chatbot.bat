@echo off
title GMP chatbot
cd /d "%~dp0.."
"rag\.venv\Scripts\python.exe" rag\web.py
pause
