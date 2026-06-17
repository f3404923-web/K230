# K230 开发环境检查脚本
Write-Host "=== K230 开发环境检查 ===" -ForegroundColor Cyan
Write-Host ""
$gitVer = git --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] Git: $gitVer" -ForegroundColor Green
} else {
    Write-Host "[MISS] Git: 未安装。请从 https://git-scm.com/downloads 安装" -ForegroundColor Red
}
$pyVer = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] Python: $pyVer" -ForegroundColor Green
} else {
    Write-Host "[MISS] Python: 未安装。请安装 Python >=3.8" -ForegroundColor Red
}
$serial = Get-WmiObject Win32_SerialPort 2>&1
if ($serial) {
    Write-Host "[OK] 串口设备:" -ForegroundColor Green
    $serial | ForEach-Object { Write-Host "     $($_.DeviceID) - $($_.Description)" }
} else {
    Write-Host "[WARN] 未检测到串口设备。如果已连接开发板，请检查驱动" -ForegroundColor Yellow
}
$nncase = python -c "import nncase; print(nncase.__version__)" 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] NNCase: $nncase" -ForegroundColor Green
} else {
    Write-Host "[MISS] NNCase: 未安装。执行 pip install nncase nncase-toolkit" -ForegroundColor Yellow
}
$kflash = Get-Command kflash -ErrorAction SilentlyContinue
if ($kflash) {
    Write-Host "[OK] kflash: 已安装" -ForegroundColor Green
} else {
    Write-Host "[MISS] kflash: 未安装。烧录固件需要此工具" -ForegroundColor Yellow
}
Write-Host ""
Write-Host "=== 检查完成 ===" -ForegroundColor Cyan
