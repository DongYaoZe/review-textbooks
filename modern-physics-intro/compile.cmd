@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo [1/2] Running XeLaTeX (Pass 1)...
xelatex -interaction=nonstopmode main.tex
if errorlevel 1 (
  echo XeLaTeX Pass 1 failed! Check main.log
  pause
  exit /b 1
)
echo [2/2] Running XeLaTeX (Pass 2 for TOC, cross-references & bookmarks)...
xelatex -interaction=nonstopmode main.tex
if errorlevel 1 (
  echo XeLaTeX Pass 2 failed! Check main.log
  pause
  exit /b 1
)
echo Done! Output: main.pdf
