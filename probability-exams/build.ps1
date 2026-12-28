param(
    [Parameter(Mandatory=$true)]
    [ValidatePattern('^[a-zA-Z0-9_-]+$')]
    [string]$Paper,
    [switch]$Solutions
)
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location -LiteralPath $Root
$Source = Join-Path $Root ("papers\" + $Paper + '.tex')
if (-not (Test-Path -LiteralPath $Source)) { throw "找不到: $Source" }
$Out = Join-Path $Root 'output'
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$Job = $Paper
$InputName = "papers/$Paper.tex"
if ($Solutions) {
    $Job = $Paper + '_solutions'
    $Driver = Join-Path $Out ($Job + '_driver.tex')
    $Body = '\def\SHOWSOLUTIONS{1}' + [Environment]::NewLine + '\input{' + $InputName + '}' + [Environment]::NewLine
    [System.IO.File]::WriteAllText($Driver, $Body, [System.Text.UTF8Encoding]::new($false))
    $InputName = $Driver
}
& latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error "-outdir=$Out" "-jobname=$Job" "$InputName"
if ($LASTEXITCODE -ne 0) { throw "编译失败，退出码 $LASTEXITCODE" }
$Pdf = Join-Path $Out ($Job + '.pdf')
if (-not (Test-Path -LiteralPath $Pdf)) { throw "PDF 未生成: $Pdf" }
Write-Host "OK: $Pdf"
