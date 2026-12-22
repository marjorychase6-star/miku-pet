@echo off
setlocal
if not defined CODEX_HOME set "CODEX_HOME=%USERPROFILE%\.codex"
set "dest=%CODEX_HOME%\pets\miku"
if not exist "%~dp0pet.json" goto fail
if not exist "%~dp0spritesheet.png" goto fail
if exist "%dest%" goto check
mkdir "%dest%" || goto fail
copy /b "%~dp0pet.json" "%dest%\pet.json" >nul || goto fail
copy /b "%~dp0spritesheet.png" "%dest%\spritesheet.png" >nul || goto fail
:check
fc /b "%~dp0pet.json" "%dest%\pet.json" >nul || goto fail
fc /b "%~dp0spritesheet.png" "%dest%\spritesheet.png" >nul || goto fail
echo Miku installed. Restart Codex and select Miku in Pets.
if not "%~1"=="--test" pause
exit /b 0
:fail
echo Install stopped. Check files and permissions. Existing pets are never replaced.
if not "%~1"=="--test" pause
exit /b 1
