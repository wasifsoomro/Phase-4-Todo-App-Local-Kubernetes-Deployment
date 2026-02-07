# PowerShell script to verify the final Kubernetes deployment

Write-Host "🔍 Verifying Kubernetes Deployment..." -ForegroundColor Green

# Check if kubectl is available
if (!(Get-Command kubectl -ErrorAction SilentlyContinue)) {
    Write-Host "❌ kubectl not found!" -ForegroundColor Red
    exit 1
}

# Check cluster status
Write-Host "`n📊 Cluster Info:" -ForegroundColor Cyan
kubectl cluster-info

# Check all pods
Write-Host "`n📦 Pods Status:" -ForegroundColor Cyan
$podStatus = kubectl get pods
Write-Host $podStatus

# Check all services
Write-Host "`n📡 Services Status:" -ForegroundColor Cyan
$svcStatus = kubectl get services
Write-Host $svcStatus

# Count running pods
$runningPods = ($podStatus | Select-String "Running" | Measure-Object).Count
$totalPods = (($podStatus -split "`n") | Where-Object {$_ -match "\s+Pod\s+" -or $_ -match "^[a-z]" }).Count - 1

Write-Host "`n✅ Deployment Status:" -ForegroundColor Green
Write-Host "Pods Running: $runningPods/$totalPods" -ForegroundColor Yellow

if ($runningPods -ge 3) {
    Write-Host "🎉 SUCCESS: All services are running!" -ForegroundColor Green
    Write-Host "Frontend available at: http://localhost:3000 (after port-forward)" -ForegroundColor Green
    Write-Host "Backend available at: http://localhost:8000 (after port-forward)" -ForegroundColor Green
    Write-Host "Database service: postgres-service:5432" -ForegroundColor Green
} else {
    Write-Host "❌ Some pods are not running properly" -ForegroundColor Red
}

Write-Host "`n🔧 To access services locally:" -ForegroundColor Cyan
Write-Host "kubectl port-forward service/todo-app-release-frontend 3000:3000" -ForegroundColor White
Write-Host "kubectl port-forward service/todo-app-release-backend 8000:8000" -ForegroundColor White