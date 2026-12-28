$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location -LiteralPath $Root
$Out = Join-Path $Root 'output'
New-Item -ItemType Directory -Force -Path $Out | Out-Null
& latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error "-outdir=$Out" "-jobname=prob_stats_textbook" "main.tex"
if ($LASTEXITCODE -ne 0) { throw "编译失败，退出码 $LASTEXITCODE" }
$RawPdf = Join-Path $Out 'prob_stats_textbook.pdf'
$FinalPdf = Join-Path $Out '概率论与数理统计期末精讲教材.pdf'
Copy-Item -LiteralPath $RawPdf -Destination $FinalPdf -Force
Write-Host "OK: $FinalPdf"
