# Quick Test Script for ZeeFash

Write-Host "🧪 ZeeFash Quick Test Script" -ForegroundColor Cyan
Write-Host "================================`n" -ForegroundColor Cyan

# Test Backend
Write-Host "Testing Backend..." -ForegroundColor Yellow
$backendRunning = $false
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/api/products/" -Method GET -TimeoutSec 5 -UseBasicParsing
    if ($response.StatusCode -eq 200) {
        Write-Host "✅ Backend is running and responding" -ForegroundColor Green
        $backendRunning = $true
    }
} catch {
    Write-Host "❌ Backend is not running or not responding" -ForegroundColor Red
    Write-Host "   Please start backend: cd backend\backend; python manage.py runserver" -ForegroundColor Yellow
}

# Test Frontend
Write-Host "`nTesting Frontend..." -ForegroundColor Yellow
$frontendRunning = $false
try {
    $response = Invoke-WebRequest -Uri "http://localhost:5173" -Method GET -TimeoutSec 5 -UseBasicParsing
    if ($response.StatusCode -eq 200) {
        Write-Host "✅ Frontend is running and responding" -ForegroundColor Green
        $frontendRunning = $true
    }
} catch {
    Write-Host "❌ Frontend is not running or not responding" -ForegroundColor Red
    Write-Host "   Please start frontend: cd frontend; npm run dev" -ForegroundColor Yellow
}

# Test Database
Write-Host "`nTesting Database..." -ForegroundColor Yellow
if ($backendRunning) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8000/api/products/" -Method GET -UseBasicParsing
        $products = $response.Content | ConvertFrom-Json
        if ($products.results.Count -gt 0 -or $products.Count -gt 0) {
            Write-Host "✅ Database has products" -ForegroundColor Green
            $productCount = if ($products.results) { $products.results.Count } else { $products.Count }
            Write-Host "   Found $productCount products" -ForegroundColor Gray
        } else {
            Write-Host "⚠️  Database is empty" -ForegroundColor Yellow
            Write-Host "   Run: cd backend\backend; python manage.py seed_products" -ForegroundColor Yellow
        }
    } catch {
        Write-Host "❌ Could not fetch products" -ForegroundColor Red
    }
}

# Summary
Write-Host "`n================================" -ForegroundColor Cyan
Write-Host "Test Summary:" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

if ($backendRunning -and $frontendRunning) {
    Write-Host "✅ All systems operational!" -ForegroundColor Green
    Write-Host "`nYou can access:" -ForegroundColor White
    Write-Host "  Frontend: http://localhost:5173" -ForegroundColor Cyan
    Write-Host "  Backend:  http://localhost:8000" -ForegroundColor Cyan
    Write-Host "  API Docs: http://localhost:8000/api/docs/" -ForegroundColor Cyan
    Write-Host "  Admin:    http://localhost:8000/admin/" -ForegroundColor Cyan
} else {
    Write-Host "⚠️  Some services are not running" -ForegroundColor Yellow
    Write-Host "`nTo start all services, run:" -ForegroundColor White
    Write-Host "  .\start-dev.ps1" -ForegroundColor Cyan
}

Write-Host ""
