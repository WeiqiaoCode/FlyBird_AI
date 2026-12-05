@echo off
node "%~dp0start.cjs" %*
if errorlevel 1 pause
