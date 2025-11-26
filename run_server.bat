@echo off
cd /d "d:\Downloads\2\Claude-haiku-4.5\v-lkan_25_11_26_Case8"
set DATABASE_URL=sqlite:///project_manager.db
".venv\Scripts\python.exe" app.py
pause
