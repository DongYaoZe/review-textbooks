@echo off
chcp 65001 >nul
echo Compiling 最优化方法导论（零基础通俗精讲版）with XeLaTeX...
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
copy /Y main.pdf "最优化方法导论_零基础通俗精讲版_26秋.pdf" >nul
echo Done! Output: 最优化方法导论_零基础通俗精讲版_26秋.pdf
pause
