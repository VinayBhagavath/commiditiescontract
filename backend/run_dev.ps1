# ClauseGuard API — dev server
# If you see WinError 10013 on port 8000, use: .\run_dev.ps1 -Port 8080
# Then set frontend/.env.local: NEXT_PUBLIC_API_URL=http://127.0.0.1:8080

param(
    [string]$ListenHost = "127.0.0.1",
    [int]$Port = 8000
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path ".\venv\Scripts\python.exe")) {
    Write-Error "venv not found. Run: python -m venv venv && .\venv\Scripts\pip install -r requirements.txt"
}

$env:PYTHONPATH = "."
Write-Host "Starting API at http://${ListenHost}:${Port}  (Ctrl+C to stop)" -ForegroundColor Green
& .\venv\Scripts\python.exe -m uvicorn app.main:app --reload --host $ListenHost --port $Port
