# Quick script to import products from DummyJSON
# Usage: .\import_products.ps1

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "ZeeFash - DummyJSON Product Import" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# Navigate to backend directory
Set-Location backend

Write-Host "Step 1: Running migrations..." -ForegroundColor Yellow
python manage.py migrate products

if ($LASTEXITCODE -ne 0) {
    Write-Host "Migration failed!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Step 2: Importing products from DummyJSON..." -ForegroundColor Yellow
Write-Host "This will fetch 100 products and enrich them with fashion data..." -ForegroundColor Gray
Write-Host ""

python manage.py import_dummyjson --limit=100

if ($LASTEXITCODE -ne 0) {
    Write-Host "Import failed!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Step 3: Verifying import..." -ForegroundColor Yellow

python manage.py shell -c "from products.models import Product; print(f'\nTotal Products: {Product.objects.count()}'); print(f'Women: {Product.objects.filter(category=\"women\").count()}'); print(f'Accessories: {Product.objects.filter(category=\"accessories\").count()}')"

Write-Host ""
Write-Host "==================================" -ForegroundColor Green
Write-Host "Import Complete! ✓" -ForegroundColor Green
Write-Host "==================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Start the server: python manage.py runserver" -ForegroundColor White
Write-Host "2. Test API: http://localhost:8000/api/products/" -ForegroundColor White
Write-Host "3. Check admin: http://localhost:8000/admin/" -ForegroundColor White
Write-Host ""
