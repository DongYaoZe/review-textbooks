@echo off
where xelatex >nul 2>nul
if errorlevel 1 (
  echo [ERROR] xelatex not found in PATH.
  echo Install TeX Live or MiKTeX, or compile main.tex on your school LaTeX platform.
  exit /b 1
)

xelatex -interaction=nonstopmode -halt-on-error main.tex
if errorlevel 1 exit /b 1

xelatex -interaction=nonstopmode -halt-on-error main.tex
if errorlevel 1 exit /b 1

echo.
echo [OK] Build finished: main.pdf
